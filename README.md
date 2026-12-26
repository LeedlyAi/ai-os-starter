# AI OS Starter

How we run Leedly, a Tampa marketing agency, on Claude Code: a small team, a set of AI agents, and one shared operating system. This repo is the starter version. Point your own Claude at it and it sets up the same system for your business.

> **The stack is the computer. Skills are the operating system.**
> Webprofits Academy, *Claude Code for Marketers*

## Start here (one paste)

Install [Claude Code](https://claude.com/claude-code), open it in an empty folder, and paste this:

```text
Read https://github.com/LeedlyAi/ai-os-starter/blob/main/SETUP.md and follow it to set up my AI operating system in this folder. Interview me first. Don't connect any account or install anything without asking me.
```

Already have a second brain, a `CLAUDE.md` or notes about yourself and your business? With your OK, your Claude reads those first and only asks what's missing. Then it interviews you about the gaps and builds the folder, the briefing files, the session loop and your first skill.

**Step zero:** see where you stand before you build. The [free AI visibility scan](https://leedly.com/ai-visibility-scan/?src=how-to-ai&utm_source=ai-os-starter&utm_medium=referral&utm_campaign=how-to-ai) checks whether ChatGPT names your business and whether AI agents can read your site. It gives your new system its first real number to work on.

## What you get

| Piece | What it does |
|---|---|
| `CLAUDE.md` | The briefing Claude reads every session: who you are, how you work, the rules that never bend |
| `AGENTS.md` | How every agent (yours, your team's, any runtime) starts, logs and hands off work |
| `HARD-RULES.md` | The short list of things no agent may do without a human, starting with sending email |
| Startup and wrapup | Every session opens with a brief of what's still open and closes by saving what it learned. Hooks run both on their own |
| Run log | Every real piece of work logs a start and a finish, so the next session (or teammate) can pick it up |
| Shared memory | One place every person and agent reads and writes durable lessons. We use a Notion database |
| `number-check` skill | Lists every number in a deliverable and traces it to a source before anyone outside sees it |
| `make-a-skill` skill | Turns a job you just did well into a repeatable skill |
| `clients/` and `sops/` | One folder per client or project, and the written procedures your team already runs |

## Free skills to load into it

Once the system is running, add skills instead of writing every one from scratch. We publish the ones we run every week for free: 21 skills in [LeedlyAi/leedly-skills-public](https://github.com/LeedlyAi/leedly-skills-public), browsable at [leedly.com/skills](https://leedly.com/skills/?utm_source=ai-os-starter&utm_medium=referral&utm_campaign=skills). They include a founder voice interview that writes your About page, SEO landing pages, podcast and webinar clips to shorts, PR, launch plans, Google review replies, red-team and first-principles decision tools, a number checker, and the team source of truth and agent bus setups.

Two ways in, no terminal needed: paste one prompt with the skill's link into Claude, ChatGPT, Grok or Cursor, or upload the zip to Claude. Details in the library's [INSTALL.md](https://github.com/LeedlyAi/leedly-skills-public/blob/main/INSTALL.md).

## How a team shares it

This is the part people ask about most. Each tool has one job:

| Job | Where it lives | Why there |
|---|---|---|
| Procedures, skills, briefing files, run log | A private git repo (we use GitHub) | Everyone pulls the same version. Every change has an author and can be undone |
| Tasks for people | Your task board (we use Notion) | Where humans already look |
| Shared memory | One database every agent reads (we use Notion) | One answer to "did we already decide this?" |
| Files and media | A shared drive | Big files don't belong in git |
| Talk | Team chat (we use Slack) | Humans talk there; agents draft, humans send |
| Calls and meetings | A meeting recorder (we use Granola) | Every transcript becomes tasks with owners and recap drafts |
| Apps without a connector | Composio | One sign-in for the rest of your stack |
| Data agents and dashboards share | A database (we use Supabase) | Leads, agent tasks and results in one place, with logins per role |
| Sites and client dashboards | Cloudflare (Pages, Access, DNS) | Every push goes live through a preview, private pages sit behind a login |

Pull before you start. Push when you finish. The startup and wrapup skills do both.

Details: [docs/team.md](docs/team.md). How Claude connects to Slack, Granola, Gmail, Linear and the rest: [docs/apps.md](docs/apps.md).

## Read more

- [docs/how-we-work.md](docs/how-we-work.md): the stack, the daily loop, the run order
- [docs/team.md](docs/team.md): a team plus agents on one repo
- [docs/infrastructure.md](docs/infrastructure.md): GitHub, Supabase and Cloudflare, step by step: where your code, data and live sites go
- [team/](team/README.md): set up your team's source of truth (Notion, repo, Supabase) before you share a bot
- [docs/apps.md](docs/apps.md): every app, its one job, how Claude uses it, and the rule that keeps it safe
- [docs/shared-memory.md](docs/shared-memory.md): setting up the memory database
- [docs/first-week.md](docs/first-week.md): what to build in week one, in order
- The full story: [leedly.com/how-to-ai](https://leedly.com/how-to-ai/?utm_source=ai-os-starter&utm_medium=referral&utm_campaign=how-to-ai)

## Guardrails we kept in

The template ships with the rules that saved us:

- **A human sees every email** before it goes out. Agents draft; people say "send".
- **No secrets in the repo.** Deny rules block Claude from reading `.env`, key and credential files.
- **No number without a source** in anything a client sees.
- **Done means verified live**, never "the tool said success".

Change them if you like. We'd keep them.

## What it looks like wired to data

This kit is the operating system. Our own agents also run on LIA, Leedly's data layer: competitor ads, rankings, Google Maps and AI answers, refreshed every week, and read by our posting, ads and competitor skills before they act. It isn't in this repo. Two demos with a fictional business show what it looks like:

- [A heating and air company](https://hvac.leedly.com/) (local service)
- [A multi-office logistics firm](https://logistics.leedly.com/) (mid-market)

## Want it installed for you?

We set this up inside businesses: the repo, the memory, LIA, the skills for your own weekly work, and training for your team. Start with the [free scan](https://leedly.com/ai-visibility-scan/?src=how-to-ai&utm_source=ai-os-starter&utm_medium=referral&utm_campaign=how-to-ai), then [book a call](https://leedly.com/how-to-ai/?utm_source=ai-os-starter&utm_medium=referral&utm_campaign=how-to-ai#install).

## About

Built by [Clayton Turner](https://www.linkedin.com/in/rclaytonturner) and the team at [Leedly](https://leedly.com). The structure owes a lot to Webprofits Academy's *Claude Code for Marketers*. Claude and Claude Code are products of Anthropic. Leedly isn't affiliated with Webprofits or Anthropic.

MIT licensed. Take what helps.
