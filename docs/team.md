# Running it as a team

How two or more people, each with their own AI agents, share one operating system without stepping on each other.

Setting it up for the first time? Start with [team/](../team/README.md): the Notion databases, Supabase starter tables and the order to set them up in.

## One job per tool

| Job | Home | Rule |
|---|---|---|
| Procedures, skills, briefing files, run log | Private git repo | Pull before you start, push when you finish. The repo is the single version of "how we do things" |
| Tasks for people | Task board | A task closes when someone checked the live result |
| Shared memory | One database every agent can read and write | Search before deciding. Sign what you save |
| Files and media | Shared drive | Big files and client assets. Link to them from the repo; don't commit them |
| Conversation | Team chat | Agents draft messages. People send them |

If a fact lives in two places, one of them goes stale. Pick one home for each kind of thing and write it in `CLAUDE.md`.

## What git gives a non-technical team

Think of git as a shared folder where every change has a name and a reason on it, and any change can be undone.

- **Same version for everyone.** When one person improves a skill, everyone's agent runs the improved version after the next pull.
- **A record.** Commit messages say who changed what and why. "Who decided we stop doing X?" has an answer.
- **Safety.** A bad change is one command from reverted.

You don't need to learn git commands. The startup brief pulls, and wrapup commits and pushes. Your agent runs the commands; you read the summary.

## Ownership

- **One human owns each area** (a client, an ad account, the website). Their agents act there. Others watch and advise.
- **Agents carry their human's name.** Every run log entry and commit says which person owns the outcome.
- **Hand off in writing.** If you stop halfway, the handoff file in `_ops/sessions/` says what's done and what's next, so anyone (or any agent) can pick it up.

## Shared memory etiquette

- Search before you save. Update an existing entry instead of adding a twin.
- Save lessons and decisions, not activity. "We stopped asking customers for reviews in posts (Oct 2026)" is a memory. "Drafted 4 posts today" isn't.
- Sign it: first line `Saved by: <agent or person>`.
- Never save passwords, keys, or personal phone numbers and emails.

## Weekly rhythm that works for us

- **Monday:** the owner and the operator review what's waiting on whom, and pick the next skill from the backlog.
- **Daily:** each person runs sessions with the loop (brief, goal, work, wrapup).
- **End of day:** the operator's agent drafts a short report of what shipped and what's blocked. The owner's agent checks it against the run log.

## Several runtimes

People use different AI tools. That's fine if every runtime follows `AGENTS.md`: pull, read the briefing files, log runs, write handoffs, push. Runtimes without hooks run the startup and wrapup scripts by hand. Until a runtime shows a logged run that followed the rules, treat it as not adopted.
