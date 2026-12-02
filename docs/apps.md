# The apps, and how Claude uses each one

The question we get most: how does Claude talk to Notion, Slack, the drive, the meeting notes and everything else? This is the map. Each app has one job, one way in, and one rule that keeps it safe.

## How Claude connects to an app

Three ways, in this order:

1. **A built-in connector.** Claude's own connector settings (in the Claude app, or `/mcp` in Claude Code) cover Notion, Slack, GitHub, Google Drive, Gmail, Calendar, Linear, Granola and more. You sign in once as yourself.
2. **Composio** for any app that has no connector of its own, or whose connector is broken. It handles sign-in for the whole list, and Claude finds the right action by searching for it.
3. **The app's own command-line tool** where one exists, such as `gh` for GitHub.

Rules for all three:

- **You sign in yourself.** Never paste a password, API key or token into the chat.
- **Connect one app at a time,** and only when a real job needs it.
- **Read-only first.** Give write access when a skill needs it, not before.
- **Block the send buttons.** In `.claude/settings.json`, add the send, reply and forward tools of your email and chat connectors to the `deny` list. Then a send can't happen even by mistake. Claude drafts; a person sends.

## The map

| App | Its one job | How Claude uses it | The rule |
|---|---|---|---|
| **Claude Code** | The front door | Every session opens in the shared repo folder and runs the startup and wrapup loop | One folder per business. Every agent follows `AGENTS.md` |
| **GitHub** | Procedures, skills, briefing files, run log | Pulls at the start of a session, commits and pushes at the end | Private repo. Every change has a name and a reason on it |
| **Notion** | Tasks for people, and shared memory | Reads the task board, files tasks with an owner, searches and saves memories | A task closes when someone checked the live result. Agents sign what they save |
| **Shared drive** (we use Google Drive) | Files, media, client assets | Reads and files documents into one shared drive with numbered folders (Inbox, Clients, Prospects, Projects, Internal) | Shared files never live in one person's own drive. The repo links to files; it doesn't copy them |
| **Granola** | Every call and huddle, recorded and transcribed | After a call, a skill pulls the transcript and turns it into tasks with owners, notes on the client's page, and a recap email draft. Huddles between teammates count too: decisions spoken out loud get written down | Owners come from the transcript, never from the AI summary. Every message it produces is a draft |
| **Slack** | Talk between people | The team tags Claude in a channel or DM for quick asks. Agents post drafts and automated alerts about something broken | People send the real messages. Ask about someone's inbox only in a private DM with Claude |
| **Gmail / Outlook** | Email | Reads threads and writes drafts in the person's own mailbox | Drafts only. A person reads the exact message and recipients, then says "send" |
| **Calendar** | Who's meeting whom, when | Prepares a brief before each meeting from past notes, tasks and the client's file | Creating an invite counts as sending. A person approves it |
| **Linear** | A board for handing jobs to agents | One card per agent job, with fixed "done" criteria and a signed receipt when it closes | It's for agent work. Client tasks stay on the people board |
| **Composio** | Everything else | Searches for the right action ("create a Zoom meeting"), checks its inputs, runs it. Covers apps without their own connector | Same rules as the app it reaches: drafts for messages, a person's yes for anything public or paid |

## How it fits together after a client call

1. The call is recorded in **Granola**.
2. The call follow-up skill pulls the transcript and checks who promised what.
3. Tasks go to **Notion**, each with an owner and a due date, deduplicated against what's already there.
4. The transcript and notes go on the client's page, and the run is logged in the **GitHub** repo.
5. A recap email waits as a **Gmail** draft, and a summary for the teammate waits as a **Slack** draft.
6. A person reads both and sends them.

Nothing in that chain sends on its own, and nothing is lost between the call and the work.

## Adding an app

Before you connect a new app, write its row in this table: its one job, how Claude uses it, the rule. If you can't name its one job, you probably don't need it. If two apps share a job, pick one, or the second copy goes stale.
