# Shared memory

The one place every person and agent reads before deciding and writes after learning.

## Pick a home

| Situation | Home |
|---|---|
| One person, one machine | The `memory/` folder in the repo. One markdown file per fact |
| A team, or several AI tools | A shared database every tool can reach. We use Notion |

Don't run both for the same facts. Two memories drift apart.

## The Notion database we use

Create a database called **Memories** with these properties:

| Property | Type | Values |
|---|---|---|
| Name | Title | The fact, stated as a sentence: "Monthly reports open on the strongest wins" |
| Type | Select | Work, Preference, People, Notes |
| Area | Select or text | The client, project or system it's about |
| Saved by | Text | The agent or person who saved it |
| Source | URL or text | Commit, file, meeting or date |

Page body:

```
<the fact>

**Why:** <what happened that taught us this>
**How to apply:** <what an agent should do differently>
```

Connect Notion to Claude through Claude's own connector settings, signed in as yourself. Put the database link in `CLAUDE.md` under "Where things live".

## What goes in

- Corrections a person made ("stop doing X")
- Decisions and the reason for them
- Traps that cost time ("tool Y's export silently caps at 1,000 rows")
- Facts about clients, people or tools that will matter next month

## What stays out

- Activity logs (that's the run log)
- Anything already written in a skill or `CLAUDE.md` (link to it instead)
- Passwords, API keys, personal emails and phone numbers

## The habit

- **Startup:** search memory for the client or topic before deciding.
- **Wrapup:** save what this session learned. Search first, update the existing entry if there is one.
