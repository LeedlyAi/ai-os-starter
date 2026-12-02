# Working as an agent here

Any AI agent (Claude Code, Claude in chat, another vendor's agent, a scheduled job) that works in this folder follows this file. People follow it too.

## Before you start

1. `git pull --rebase` so you have the latest procedures and open work.
2. Read [CLAUDE.md](CLAUDE.md), then [HARD-RULES.md](HARD-RULES.md), then the `clients/<name>/CLAUDE.md` for the work at hand. Read only what the task needs.
3. Read the startup brief (`python3 .claude/skills/startup/startup.py`). Runtimes without hooks run it by hand.
4. Search shared memory for the client or topic before deciding anything that might already be decided.

## While you work

- **Log real work.** Anything that changes a file, a live system or a client deliverable gets a run:
  `python3 .claude/skills/wrapup/wrapup.py log start <run_id> "<what you're doing>"`
  Use a run id like `<agent>-<task>-<yyyymmdd>`.
- **Keep a handoff** in `_ops/sessions/<run_id>.md`: the goal, what's done, what's next. If you stop halfway, someone else can pick it up from there.
- **Check the live result.** A tool response isn't proof. Read back what you changed.

## When you finish

1. Finish the run, naming who does what next:
   `python3 .claude/skills/wrapup/wrapup.py log finish <run_id> "<result>" --next "<who> <does what> <by when>" [--waiting <person>]`
2. Save durable lessons to shared memory (see "Where memory lives" in CLAUDE.md).
3. Commit only your files with a clear message, then push.
4. Tell the human what's still open and who owns it.

## Who owns what

| Area | Human owner | Agents that help |
|---|---|---|
| {{AREA}} | {{NAME}} | {{AGENT OR SKILL}} |

One owner per account or system. Others watch and advise. Two people changing the same thing at once is how mistakes happen.

## Commit messages

Say what changed in the first line. Then add who and why:

```
Add March report for {{client}}

Agent: <agent name or "human">
Human: <who owns the outcome>
Impact: <one line on why it matters>
```
