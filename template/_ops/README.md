# _ops

The operating record. Agents write here; people read it when they need to pick something up.

- `runlog/YYYY-MM.jsonl`: one line per start or finish of real work. Append only.
- `runlog/closed.jsonl`: waiting items a person marked resolved.
- `sessions/<run_id>.md`: the handoff for one run: goal, done so far, next.

Log through `python3 .claude/skills/wrapup/wrapup.py log ...` instead of editing by hand.
