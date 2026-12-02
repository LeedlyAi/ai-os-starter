#!/usr/bin/env python3
"""Session wrapup: log runs, close loops, and make sure nothing is left behind.

Usage:
  wrapup.py log start  RUN_ID "task"
  wrapup.py log finish RUN_ID "result" [--next "who does what by when"] [--waiting PERSON]
  wrapup.py check                              what is still open
  wrapup.py close RUN_ID [RUN_ID ...] --note "how it was resolved" [--by NAME]
  wrapup.py --hook                             Stop hook: asks once for a wrapup

Writes only to _ops/runlog/ and .claude/state/. Never sends, posts or deletes.
Standard library only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
import runlog as rl  # noqa: E402

AGENT = os.environ.get("AGENT_NAME", "claude")


def fingerprint(repo: Path) -> str:
    parts = [rl.git(repo, "rev-parse", "HEAD"), rl.git(repo, "status", "--porcelain"),
             rl.git(repo, "rev-list", "--count", "@{u}..HEAD")]
    return hashlib.sha256("\n".join(parts).encode()).hexdigest()[:16]


def state_file(repo: Path) -> Path:
    folder = repo / ".claude" / "state"
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "wrapup.json"


def save_state(repo: Path, **kw) -> None:
    path = state_file(repo)
    data = json.loads(path.read_text()) if path.exists() else {}
    data.update(kw)
    path.write_text(json.dumps(data))


def load_state(repo: Path) -> dict:
    path = state_file(repo)
    try:
        return json.loads(path.read_text())
    except Exception:
        return {}


def cmd_log(repo: Path, a) -> int:
    row = {"ts": rl.NOW.isoformat(timespec="seconds"), "run_id": a.run_id, "event": a.event,
           "agent": AGENT}
    if a.event == "start":
        row["task"] = a.text
        handoff = repo / "_ops" / "sessions" / f"{a.run_id}.md"
        if not handoff.exists():
            handoff.parent.mkdir(parents=True, exist_ok=True)
            handoff.write_text(f"# {a.run_id}\n\nGoal: {a.text}\n\n## Done so far\n\n## Next\n", encoding="utf-8")
    else:
        row.update({"result": a.text, "next": a.next or "none", "waiting": a.waiting or ""})
    path = rl.append(repo, f"{rl.NOW:%Y-%m}.jsonl", row)
    print(f"logged {a.event} for {a.run_id} -> {path.relative_to(repo)}")
    return 0


def cmd_check(repo: Path) -> int:
    dirty = [l for l in rl.git(repo, "status", "--porcelain").splitlines() if l.strip()]
    ahead = rl.git(repo, "rev-list", "--count", "@{u}..HEAD") or "no upstream"
    L = ["## Wrapup check", f"- {len(dirty)} uncommitted file(s), unpushed: {ahead}"]
    L += [f"  {l.strip()}" for l in dirty[:12]]
    recent = [r for r in rl.unfinished(repo) if (rl.NOW - r["last"]).days < 2]
    L.append(f"- Runs from the last 48h with no finish: {len(recent)}")
    L += [f"  {r['run_id']}: {rl.short(r.get('task', ''))}" for r in recent]
    waits = rl.waiting(repo, days=7)
    L.append(f"- Finished runs waiting on a person (7 days): {len(waits)}")
    L += [f"  {r['run_id']} -> {r['waiting']}: {rl.short(r.get('next', ''))}" for r in waits]
    L += [
        "",
        "Now, skipping any that don't apply (say which):",
        "1. Finish every run you started: `wrapup.py log finish <run_id> \"result\" --next \"who, what, when\"`.",
        "2. Close waiting items you resolved and verified: `wrapup.py close <run_id> --note \"how\"`.",
        "3. Save durable lessons to shared memory: corrections, decisions, traps. Not a diary of what you did.",
        "4. Commit only your files and push. Confirm the remote has it.",
        "5. Tell the human what's open, who owns it, and by when.",
    ]
    print("\n".join(L))
    save_state(repo, checked=fingerprint(repo))
    return 0


def cmd_close(repo: Path, a) -> int:
    for run_id in a.run_ids:
        rl.append(repo, "closed.jsonl", {"ts": rl.NOW.isoformat(timespec="seconds"), "run_id": run_id,
                                         "note": a.note, "by": a.by or AGENT})
        print(f"closed {run_id}")
    return 0


def cmd_hook(repo: Path) -> int:
    try:
        payload = json.loads(sys.stdin.read() or "{}")
    except Exception:
        payload = {}
    if payload.get("stop_hook_active"):
        return 0
    fp = fingerprint(repo)
    st = load_state(repo)
    clean = not rl.git(repo, "status", "--porcelain").strip() and \
        (rl.git(repo, "rev-list", "--count", "@{u}..HEAD") in ("0", ""))
    if clean or fp in (st.get("checked"), st.get("asked")):
        return 0
    save_state(repo, asked=fp)
    print(json.dumps({"decision": "block", "reason":
        "This session changed files and hasn't wrapped up. Run `python3 .claude/skills/wrapup/wrapup.py check` "
        "and do its steps, or say in one line why nothing needs saving."}))
    return 0


def main() -> int:
    repo = rl.repo_root()
    if "--hook" in sys.argv:
        try:
            return cmd_hook(repo)
        except Exception:
            return 0  # a broken hook must never trap a session
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    lg = sub.add_parser("log")
    lg.add_argument("event", choices=["start", "finish"])
    lg.add_argument("run_id")
    lg.add_argument("text")
    lg.add_argument("--next")
    lg.add_argument("--waiting")
    sub.add_parser("check")
    cl = sub.add_parser("close")
    cl.add_argument("run_ids", nargs="+")
    cl.add_argument("--note", required=True)
    cl.add_argument("--by")
    a = p.parse_args()
    if a.cmd == "log":
        return cmd_log(repo, a)
    if a.cmd == "check":
        return cmd_check(repo)
    return cmd_close(repo, a)


if __name__ == "__main__":
    sys.exit(main())
