---
name: make-a-skill
description: >
  Turn a job that was just done well in this session into a repeatable skill
  (a SKILL.md folder in .claude/skills/) that any teammate or agent can run the
  same way. Use when the user says "turn this into a skill", "make a skill",
  "save this as a process", "we do this every week", or when wrapup finds work
  done twice by hand. Also use to update or tidy an existing skill.
---

# Make a skill

Do the job by hand first, in a session, until the output is good enough to send to a client or a boss. Then turn it into a skill. A skill written before the job was done well does the job badly, forever.

## Steps

1. **Confirm the job was done well.** Ask the user: "Would you send what we just made as-is?" If not, finish the job first.
2. **Name it** in lowercase with hyphens, after the job: `monthly-client-report`, `proposal-draft`, `weekly-site-check`.
3. **Write `.claude/skills/<name>/SKILL.md`:**

   ```markdown
   ---
   name: <name>
   description: >
     What it produces, for whom, in one sentence. Then: Use when the user says
     "<the words people actually say>", "<another phrase>". Not for <the
     neighboring job that has its own skill>.
   ---

   # <Name>

   Why this exists, in two sentences (the problem it fixed).

   ## Inputs
   What it needs and where each comes from (file paths, connected tools).

   ## Steps
   Numbered. Each step says what to read, what to do, and what to check.

   ## Output
   Exact file name and location, format, who it goes to.

   ## Rules
   The mistakes from the session this came out of, stated as rules.

   ## Done
   How to tell it worked. "Verified live" beats "file written".
   ```

4. **Keep it short.** Under 150 lines. Long reference material goes in a sibling file the skill points to.
5. **Steal from the session:** every correction the user made while doing the job becomes a rule. Every file you read becomes an input.
6. **End with checks:** if it produces numbers for an outsider, its last step is the `number-check` skill. If it sends anything, its last step is a draft for a human to send.
7. **Test it** in a fresh session on a second real case. Fix what breaks. Only then call it done.
8. **Commit it** and remove its row from `sops/SKILL-BACKLOG.md` if it had one.

## Rules

- Description first: the trigger phrases decide whether Claude ever uses the skill. Use the words your team says out loud.
- One skill, one job. Two jobs means two skills.
- No secrets, passwords or personal email addresses in a skill.
