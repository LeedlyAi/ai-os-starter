# Infrastructure: GitHub, Supabase, Cloudflare

The starter kit gives you the folder, the rules and the session loop. This page is the layer under it: where your code lives, where your data lives, and where your sites and dashboards run. We added it because these three accounts are what turned our setup from "one person's notes" into a system a team and its agents can share.

Point your AI at this page and say: "Read docs/infrastructure.md and walk me through it one step at a time. Ask before you create any account, invite anyone, or paste any key."

## The three jobs

| Account | Its one job | What goes there |
|---|---|---|
| **GitHub** | The source of truth for text and code | Your AI OS folder, skills, SOPs, client folders, every website and dashboard |
| **Supabase** | The source of truth for data | Leads, tasks for agents, run history, anything a dashboard or agent reads and writes |
| **Cloudflare** | Where things go live | Domains and DNS, websites, client dashboards, logins in front of private pages, small serverless jobs |

All three have free tiers that will carry a new agency a long way.

## Rule zero: your accounts, never the client's

Every site, repo, database and domain you build lives in **your** GitHub, **your** Supabase and **your** Cloudflare. You are the owner and admin. When the build is done, you invite the client in.

Don't log into a client's hosting account, use their passwords, or chase them for login codes. If they own the domain, they approve a transfer into your account or point it at you. This one rule saves you from lockouts, lost work when a client's staff changes, and the awkward "who owns this?" conversation at the end of a contract.

Set up a business identity for these accounts (an agency email, not a personal Gmail), and turn on two-factor authentication on all three before anything else.

## 1. GitHub (day one)

1. Create a GitHub account on your business email. Then create an **organization** for the agency (free). Repos live in the org, so a contractor can leave without taking anything with them.
2. Install the GitHub CLI (`gh`) and sign in with `gh auth login`. Claude Code uses it to create repos, open pull requests and read CI results.
3. Create one **private** repo for your operating system and push the starter template into it (`SETUP.md` does this step with you). Confirm it is private before the first push.
4. Habit: pull at the start of every session, commit and push at the end. The startup and wrapup skills do both. Every change gets a name and a reason, and anything can be undone.
5. One repo per website or client dashboard after that. Keep client work in the org, never in a personal account.
6. Skills you install from the [free Leedly skills library](https://leedly.com/skills/?utm_source=ai-os-starter&utm_medium=referral&utm_campaign=skills) go in your OS repo under `.claude/skills/`, so every teammate and agent gets the same version.

**Never commit secrets.** API keys, passwords and tokens stay out of git. The template's `.gitignore` and `.claude/settings.json` deny rules already block `.env`, key and credential files. Keep them.

## 2. Supabase (when you have data that more than one thing reads)

Start this the first time you catch yourself keeping leads, tasks or results in a spreadsheet that an agent also needs.

1. Create a Supabase account (sign in with GitHub) and one project for the agency. Pick the region closest to you. Write the database password into your password manager, nowhere else.
2. Open the SQL editor and run [`team/supabase-starter.sql`](../team/supabase-starter.sql). That gives you the starter tables. When agents start handing work to each other, run [`team/agent-bus.sql`](../team/agent-bus.sql) after it.
3. Connect Claude to it with the Supabase connector (`/mcp` in Claude Code, or the connector settings in the Claude app). Claude can then read tables, run queries and apply changes, and it asks before anything that writes.
4. **Row Level Security on every table.** Supabase gives every project a public key meant for browsers. Without RLS turned on, that key can read your tables. Turn RLS on for every table you create and add a policy for who may read and write. Ask Claude to check with Supabase's security advisor after every schema change.
5. **Keys live in Supabase Vault or your password manager.** Never paste a key into a chat or a file. The safest pattern: copy the key, and let your AI move it from your clipboard straight into Vault without ever printing it.
6. Invite teammates by role. Give agents their own scoped keys, never your admin login.

What we run on it: one `leads` table every tool writes to (website forms, ad leads, outbound replies), an agent job table where every task has an owner, a status and an approval gate, and the data behind each client dashboard.

## 3. Cloudflare (when something needs to go live)

1. Create a Cloudflare account on your business email.
2. **Domains:** add your agency domain to Cloudflare (or buy new domains there; they sell at cost). Cloudflare becomes your DNS. Email records (MX, SPF, DKIM, DMARC) live here too, so check them after any move.
3. **Sites on Cloudflare Pages:** connect a GitHub repo and Cloudflare builds and publishes it on every push. Each branch gets its own preview link, so you and the client review before anything goes to the real address. We build sites in Astro; any static site works.
4. **Client dashboards behind a login:** put Cloudflare Access (Zero Trust, free for small teams) in front of the dashboard's address and allow only the client's email addresses. They get a one-time code by email. No passwords to manage, and you can remove someone in one click.
5. **Workers** for small jobs: a form handler that writes to Supabase, a webhook, a scheduled check. Install the `wrangler` CLI and sign in with `wrangler login`. Store each Worker's keys with `wrangler secret put`, never in the code.
6. Pattern we use for every client: `CLIENTNAME.youragency.com` is that client's dashboard, built from a repo in your GitHub, deployed on your Cloudflare, data from your Supabase, client invited through Access.

## How they fit together

```
You and your team ──> Claude Code ──> GitHub (rules, skills, code)
                                  │
                                  ├──> Supabase (leads, tasks, results)
                                  │
                                  └──> Cloudflare (sites, dashboards, logins)
                                             │
                                  Clients see dashboards here
```

A typical change: you ask Claude to add a chart to a client's dashboard. It edits the repo, pushes to GitHub, Cloudflare builds a preview, you check it, it goes live, and the chart reads its numbers from Supabase.

## Order to set it up

| When | Do this |
|---|---|
| Day 1 | GitHub org, private OS repo, `gh` signed in, two-factor on |
| Week 1 | Cloudflare account, your domain moved in, email records checked |
| First client site or dashboard | Repo in your org, Cloudflare Pages, Access in front of anything private |
| First shared data | Supabase project, starter SQL, RLS on, connector linked |
| Agents passing work | `agent-bus.sql`, a roster of agents, the approval gate on anything that sends, spends or publishes |

## Guardrails we kept

- **Your accounts, client invited at the end.** Always.
- **No secrets in git, chat or plain files.** Vault, `wrangler secret`, or a password manager.
- **RLS on every Supabase table** before it holds anything real.
- **Preview before production.** Every site change goes to a preview link first.
- **Done means checked live.** Open the real page or run the real query. A tool saying "success" isn't proof.
