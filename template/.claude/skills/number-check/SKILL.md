---
name: number-check
description: >
  The last step before any deliverable leaves the team: list every number in it
  (dollars, percents, dates, counts, rankings, durations, "3x"), trace each one to
  a source read in this session, and fix or remove any number that can't be traced.
  Use on reports, proposals, quotes, case studies, dashboards, ad copy, blog posts
  with stats and email drafts. Use when the user says "check the numbers", "fact
  check this", "verify the stats", "before it goes to the client", or when another
  skill hands over a finished deliverable.
---

# Number check

AI writes fast and will state a number with total confidence that came from nowhere. One wrong number in front of a client costs more trust than the whole deliverable earns. This check runs last, every time.

## Steps

1. **List every number** in the deliverable, in order. Include dates, counts and phrases like "double" or "most". Quote the sentence it sits in.
2. **Trace each one** to a source you read in this session: a file path and line, a report export, a query result, a page URL. Memory and earlier conversations don't count. Re-read the source.
3. **Mark each one:**
   - `PASS`: the source says exactly this, for this time period and this client.
   - `FIX`: the source says something different. Replace it with the source's figure.
   - `CUT`: no source found. Remove the number or the sentence. Don't soften it to "about" to get it through.
4. **Check the math** on anything calculated (percent change, totals, averages). Show the calculation.
5. **Write the ledger** next to the deliverable, e.g. `deliverable-name.numbers.md`:

   | # | Number | Sentence | Source | Status |
   |---|---|---|---|---|

6. **Verdict:** the deliverable ships only when every row is PASS (after fixes). Say "PASS" or "BLOCKED: n numbers without a source" in one line.

## Rules

- A number from the client's own claim ("we've served 5,000 customers") needs the client's written source, not your memory of a call.
- Dates count. "Last quarter" needs a date range.
- Never invent a placeholder number "to be confirmed". Leave a visible gap instead: `[NUMBER NEEDED: monthly leads, source GA4]`.
