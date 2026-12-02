# How we work

How Leedly runs on Claude Code as of December 2026. It's a working draft. Parts will be wrong by spring.

## The stack: four parts

Out of the box, Claude Code is a smart agent with no memory, no connections and no repeatable way of working. Everything useful comes from what you build around it.

| Part | What it is | Ours |
|---|---|---|
| 1. The terminal | Where you talk to the agent | Claude Code on the desktop, opened inside one shared project folder. The team can also tag Claude in team chat for quick asks |
| 2. Memory | What the agent knows when a session starts | Three layers: briefing files read every session, one shared memory database every agent reads and writes, and a run log of open work |
| 3. Connectivity | What the agent can reach | Connectors into search and analytics data, the CRM, the task board, team chat and site hosting. Claude works inside the accounts instead of us copying data out |
| 4. Skills | Repeatable jobs | Written procedures with steps, data, checks and output, in one shared library under version control |

**Memory is where most setups fail.** Before we fixed it, our context was split across five places. Two people's agents could make the same decision twice and neither would know. We picked one shared memory store and made every agent sign what it saves. A laptop's local memory is a cache. If both of us need it, it goes in the shared store.

## The daily loop

Every session runs the same six steps. The first and last are automatic.

1. **Sync.** Pull the latest shared project.
2. **Brief.** A startup brief appears on its own: unfinished work, items waiting on a person, anything gone stale.
3. **Name the goal.** One sentence on what done looks like.
4. **Work.** Every real run logs a start and a finish. A tool saying "success" doesn't count; check the live result.
5. **Gate.** Anything with a number passes a number check. Anything for a client reads that client's file first.
6. **Wrap up.** One command finishes the runs, closes what got resolved, saves lessons to shared memory and commits the work. If you forget, a hook asks.

Each session is a teammate on one job. Run several at once when the jobs don't touch the same files.

## The run order

Skills form a chain. Order matters.

1. **Context.** Who the client is, what they sell, what they can prove, who buys, how they talk.
2. **Audit.** Read the site, the numbers and the competitors before touching anything.
3. **Execute.** Posts, pages, reports, campaigns.
4. **Report.** What happened, every number traced, so the next audit starts from a known position.

The rule that makes it work: content and campaign skills refuse to run until the client's context file exists, and every claim in it has a source.

## How we build a skill

Do the job by hand in a session first. Get it to a standard you'd send to a client. Then say "turn everything we just did into a skill". A skill written before the job is done well does the job badly.

When a session repeats work with no skill, wrapup adds it to a backlog. We pick the next ones every Monday.

## Guardrails

- **A human sees every email** before it goes out. Agents draft; people send.
- **Nothing goes live on a yes we didn't get.** Posts load as drafts until the approver says yes.
- **One owner per account.** Others watch and advise.
- **No number without a source.**
- **No client names in public content.**
- **Done means verified live.**

## Credit

The four-part stack and the run order come from Webprofits Academy's *Claude Code for Marketers*. Read it; it goes deeper on the stack than we do here.
