# Team source of truth

Set this up before your team shares one AI bot. Guide with the why: [leedly.com/how-to-ai/team-source-of-truth/](https://leedly.com/how-to-ai/team-source-of-truth/?utm_source=ai-os-starter&utm_medium=referral&utm_campaign=team-sot)

Point your AI at this folder and say: "Read team/README.md and walk me through it. Ask before you create any account, invite anyone, or move any file."

## Order

Account setup for GitHub, Supabase and Cloudflare, step by step: [docs/infrastructure.md](../docs/infrastructure.md).

1. **Notion.** Create the two databases in [notion-databases.md](notion-databases.md) and a Team page listing who owns what. Invite the team.
2. **Private GitHub repo.** Use [`template/`](../template) as the skeleton. One person sets it up, everyone clones it.
3. **Supabase.** One project, team invited by role. Run [supabase-starter.sql](supabase-starter.sql) in the SQL editor. Keys go in Supabase Vault or a password manager, never in the repo or chat.
4. **Then the bot.** Connect each teammate's AI to all three. Every AI now reads the same rules, memory and data.

## Moving your existing AI folder

Ask your AI to read the folder and propose three piles. Move nothing until you say yes.

| Pile | Examples | Goes to |
|---|---|---|
| Shared | Brand voice, SOPs, offers, templates | Repo (text) or shared drive (files) |
| Team only | Pricing logic, playbooks, internal notes | Private repo |
| Personal | Health, family, finances, private deals | Stays on your machine |

## Bus-ready from day one

These three choices let an agent bus drop in later with no migration:

- The Tasks **Owner** field takes a person or an agent.
- One status list everywhere: `queued`, `running`, `done`, `blocked`.
- A **roster** of every agent: its job, its human owner, what it may touch. Notion page or the `agents` table in the SQL file.

## Next: the agent bus

When agents start handing work to each other, run [agent-bus.sql](agent-bus.sql) after the starter tables. It adds one job table with claiming, handoffs, a bulletin, shared lessons, a morning view, and an approval gate: anything that sends, publishes, spends or changes something live waits for a person's yes. It adds one status, `needs_approval`. Guide: [leedly.com/how-to-ai/agent-bus/](https://leedly.com/how-to-ai/agent-bus/?utm_source=ai-os-starter&utm_medium=referral&utm_campaign=agent-bus)
