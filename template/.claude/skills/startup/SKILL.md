---
name: startup
description: >
  Open a work session already knowing what's open: unfinished runs, items waiting
  on a person, stale work, and the repo's git state. Runs on its own as a
  SessionStart hook; run it by hand when the brief is missing. Use when the user
  says "startup", "brief me", "what's open", "where did we leave off", "what's
  waiting on me", or at the start of any session. The closing half is wrapup.
---

# Startup

Every session should start knowing what the last one left open. Without this, agents redo decided work and loops like "send the draft Monday" hang until someone notices.

## Run it

```sh
python3 .claude/skills/startup/startup.py
```

The hook in `.claude/settings.json` runs it on every session start. It reads git and `_ops/runlog/`. It can't reach your shared memory database; that part is yours.

## What to do with the brief

- **Behind the remote or leftover uncommitted files:** pull first. Read leftovers and commit or discard them on purpose before new work.
- **Unfinished runs:** resume yours or the one the user names. Leave others and mention them.
- **Stale runs:** finish each with `wrapup.py log finish`, or tell the user it looks abandoned. Don't ignore them silently.
- **Waiting on a person:** tell the user which items are theirs, in one short list. If one is already done, close it with `wrapup.py close`.
- **Shared memory:** once you know the client or topic, search memory before deciding anything.
- **Name the goal:** one sentence on what done looks like. Wrapup checks against it.

## Done

The user knows what's open and what's theirs, stale items are closed or flagged, and the goal is stated.
