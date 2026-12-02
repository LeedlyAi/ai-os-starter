---
name: wrapup
description: >
  Close a work session so nothing is lost: finish every run with a named next
  step, close loops this session resolved, save durable lessons to shared memory,
  commit and push, and tell the human what's still open. A Stop hook asks for it
  once when a session changed files without wrapping up. Use when the user says
  "wrapup", "wrap up", "close out", "save what we learned", "remember this",
  "we're done", or before ending any session that changed files or a live system.
  The opening half is startup.
---

# Wrapup

The next session, whoever runs it, should start knowing what this one did, decided and left open. Corrections that never reach shared memory get made again.

## Run it

```sh
python3 .claude/skills/wrapup/wrapup.py check
```

Then do the five steps it prints. Skip any that don't apply and say which.

1. **Runs.** Finish every run you started this session. The next step names a person, an action and a date: "Sam sends the proposal Tuesday", never "follow up".
   `wrapup.py log finish <run_id> "result" --next "Sam sends the proposal Tue" --waiting Sam`
2. **Close loops** you resolved and verified: `wrapup.py close <run_id> --note "what resolved it"`. A drafted email isn't a sent one.
3. **Shared memory.** Save each durable lesson: a correction from a person, a decision, a trap that cost time, a fact about a client or tool that will matter later. Search first and update the existing entry instead of adding a twin. Title it as the fact. Body: the fact, **Why**, **How to apply**, source. Never save credentials, and don't save a diary of what you did (that's the run log).
   **Repeat-work check:** did this session do something the team has now done twice or more by hand? Add it to `sops/SKILL-BACKLOG.md` so it becomes a skill.
4. **Commit and push** only your files. Confirm the remote has the commit.
5. **Tell the human** in a short list: what's open, who owns it, by when.

## The Stop hook

`wrapup.py --hook` runs when a session tries to stop. If the repo has uncommitted or unpushed work and no `check` has run since, it blocks the stop once and asks for a wrapup. It never blocks twice for the same state. If nothing needs saving, say so in one line and stop.

## Done

`wrapup.py check` shows nothing of yours open, lessons are in shared memory, and the push is confirmed.
