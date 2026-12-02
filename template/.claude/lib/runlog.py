#!/usr/bin/env python3
"""Shared helpers for the startup and wrapup skills. Standard library only.

The run log is a set of append-only JSON Lines files:
  _ops/runlog/YYYY-MM.jsonl   start and finish events
  _ops/runlog/closed.jsonl    waiting items a person marked resolved
Rows are never rewritten. Git keeps the history.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import subprocess
from pathlib import Path

NOW = dt.datetime.now(dt.timezone.utc)


def repo_root() -> Path:
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env:
        return Path(env)
    return Path(__file__).resolve().parents[2]


def git(repo: Path, *args: str, timeout: int = 15) -> str:
    try:
        out = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, timeout=timeout)
        return out.stdout.rstrip() if out.returncode == 0 else ""
    except Exception:
        return ""


def runlog_dir(repo: Path) -> Path:
    return repo / "_ops" / "runlog"


def read_events(repo: Path, days: int = 30) -> list[dict]:
    events: list[dict] = []
    folder = runlog_dir(repo)
    if not folder.exists():
        return events
    cutoff = NOW - dt.timedelta(days=days)
    for path in sorted(folder.glob("[0-9][0-9][0-9][0-9]-[0-9][0-9].jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                row = json.loads(line)
                ts = dt.datetime.fromisoformat(row["ts"].replace("Z", "+00:00"))
            except Exception:
                continue
            if ts >= cutoff:
                row["_ts"] = ts
                events.append(row)
    return events


def closed_ids(repo: Path) -> set[str]:
    path = runlog_dir(repo) / "closed.jsonl"
    ids: set[str] = set()
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                ids.add(json.loads(line)["run_id"])
            except Exception:
                pass
    return ids


def runs(repo: Path, days: int = 30) -> dict[str, dict]:
    """Collapse events into one record per run_id, latest event wins."""
    out: dict[str, dict] = {}
    for ev in sorted(read_events(repo, days), key=lambda e: e["_ts"]):
        r = out.setdefault(ev["run_id"], {"run_id": ev["run_id"]})
        r.update({k: v for k, v in ev.items() if v not in (None, "")})
        r["last_event"] = ev.get("event")
        r["last"] = ev["_ts"]
    return out


def unfinished(repo: Path, days: int = 30) -> list[dict]:
    return [r for r in runs(repo, days).values() if r.get("last_event") != "finish"]


def waiting(repo: Path, days: int = 30) -> list[dict]:
    done = closed_ids(repo)
    return [r for r in runs(repo, days).values()
            if r.get("last_event") == "finish" and r.get("waiting") and r["run_id"] not in done]


def append(repo: Path, name: str, row: dict) -> Path:
    folder = runlog_dir(repo)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / name
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    return path


def age(ts: dt.datetime) -> str:
    hours = (NOW - ts).total_seconds() / 3600
    return f"{int(hours)}h ago" if hours < 48 else f"{int(hours // 24)}d ago"


def short(text: str, n: int = 100) -> str:
    text = " ".join(str(text).split())
    return text if len(text) <= n else text[: n - 1] + "…"
