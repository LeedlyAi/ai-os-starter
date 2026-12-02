#!/usr/bin/env python3
"""Session startup brief: what is open, what is waiting on a person, what is stale.

Usage:
  python3 .claude/skills/startup/startup.py          print the brief
  python3 .claude/skills/startup/startup.py --hook   same, for the SessionStart hook
                                                     (never fails the session)
Read-only. Standard library only.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
import runlog as rl  # noqa: E402

STALE_DAYS = 3


def brief(repo: Path) -> str:
    L = [f"## Session brief ({rl.NOW:%Y-%m-%d %H:%M} UTC)"]

    head = rl.git(repo, "log", "-1", "--format=%h %s")
    if head:
        rl.git(repo, "fetch", "--quiet", timeout=10)
        ahead = rl.git(repo, "rev-list", "--count", "@{u}..HEAD") or "?"
        behind = rl.git(repo, "rev-list", "--count", "HEAD..@{u}") or "?"
        dirty = [l for l in rl.git(repo, "status", "--porcelain").splitlines() if l.strip()]
        L.append(f"- Repo at {head} | {ahead} ahead, {behind} behind | {len(dirty)} uncommitted")
        if behind not in ("0", "?"):
            L.append("  Pull first: `git pull --rebase`.")
        for line in dirty[:8]:
            L.append(f"  uncommitted: {line.strip()}")
        if dirty:
            L.append("  Leftovers from an earlier session? Read them and commit or discard on purpose before new work.")
    else:
        L.append("- Not a git repo yet. Run `git init` and make a first commit.")

    open_runs = rl.unfinished(repo)
    fresh = [r for r in open_runs if (rl.NOW - r["last"]).days < STALE_DAYS]
    stale = [r for r in open_runs if (rl.NOW - r["last"]).days >= STALE_DAYS]
    L.append(f"\n### Unfinished runs: {len(fresh)} recent, {len(stale)} stale")
    for r in sorted(fresh, key=lambda r: r["last"], reverse=True)[:8]:
        L.append(f"- {r['run_id']} ({rl.age(r['last'])}): {rl.short(r.get('task', ''))}")
    if stale:
        L.append("- STALE: " + ", ".join(r["run_id"] for r in stale[:10])
                 + ". Finish each one or tell the human it looks abandoned.")

    waits = rl.waiting(repo)
    L.append(f"\n### Waiting on a person: {len(waits)}")
    for r in sorted(waits, key=lambda r: r["last"], reverse=True)[:10]:
        L.append(f"- {r['waiting']}: {rl.short(r.get('next', ''), 110)} ({r['run_id']}, {rl.age(r['last'])})")
    if waits:
        L.append("  Resolved one? `python3 .claude/skills/wrapup/wrapup.py close <run_id> --note \"how\"`")

    L += [
        "\n### Before you act",
        "- Name the goal: one sentence on what done looks like.",
        "- Search shared memory for the client or topic first (see CLAUDE.md, \"Where things live\").",
        "- End with \"wrapup\".",
    ]
    return "\n".join(L)


def main() -> int:
    hook = "--hook" in sys.argv
    try:
        print(brief(rl.repo_root()))
    except Exception as exc:  # a broken brief must never block a session
        if not hook:
            raise
        print(f"(startup brief failed: {exc})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
