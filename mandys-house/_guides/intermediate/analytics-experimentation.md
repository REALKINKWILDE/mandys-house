---
title: "Analytics & Experimentation"
level: intermediate
order: 7
subtitle: "Replace guesswork with a measurement habit you'll actually keep."
description: "Most models never learn what works, because they never write anything down. This guide sets up a deliberately small analytics system — one spreadsheet, a few metrics, twenty minutes a week…"
reading_time: 3
related:
  - getting-discovered
  - data-experimentation-scale
  - financial-management
---
Most models never learn what works, because they never write anything down. This guide
sets up a deliberately small analytics system — one spreadsheet, a few metrics, twenty
minutes a week — and shows how to run experiments that produce answers instead of hunches.

## The metric hierarchy

Start with the outcome and work backwards to the things you control:

1. **Revenue per hour** — the headline. Stripchat's published description of StripScore
   gives revenue the largest share, which is why it's the number to watch.

2. **Average transaction value** — how much each spender spends.
3. **Conversion rates:**
   - viewer → first tipper
   - tipper → private
   - viewer → Fan Club member
4. **Retention:** returning viewers, member churn.
5. **Inputs:** hours live, concurrent viewers, watch time, follows.

If you track nothing else, track 1, 3, and 4.

## The spreadsheet

One row per stream. Columns:

| Date | Hours | Tokens | USD | Rev/hr | Avg viewers | Follows | Privates | New members | Notes |
|---|---|---|---|---|---|---|---|---|---|

Two derived columns do the work: `USD ÷ hours`, and conversion rates from the platform's
own figures. The notes column matters more than it looks — it's where "the wheel sold
well" and "audio was terrible" get remembered.

## Normalise before comparing

Always express results **per hour** or **per viewer**. A one-hour stream and a five-hour
stream are not comparable on totals, and a busy Monday tells you nothing about a quiet
Thursday without the denominator.

Rates, not totals.

## Funnel analysis

Find the biggest drop-off, and fix that — not the part that looks best in a graph.

- **Viewers, few tips** → offer clarity or room energy (I2, I5).
- **Tips, few privates** → private pricing or description (I3).
- **Privates, no memberships** → perks or promotion (I8).
- **Good first visits, poor returns** → retention (guide 11 in the starter series).

## Running an experiment

1. **Hypothesis.** "Raising the wheel from 30 to 40 tokens will keep its usage roughly
   flat and lift revenue per hour."

2. **One variable.** Change only that.
3. **Comparable runs.** Same days, similar hours, similar promotion.
4. **Measure.** Revenue per hour and the specific conversion you expected to move.
5. **Decide.** Keep, revert, or iterate.

Two honest caveats: **small samples lie**, and camming is seasonal and audience-dependent.
Don't declare a winner after one good night. Run it long enough to see a pattern, then
move on.

## Retention, briefly

- **Returning-viewer rate** — is the same cast coming back?
- **Cohorts** — do viewers who first arrived during a promotion return a week later?
- **Churn** — how many members lapse each month?

These are the numbers that decide whether growth is real or just turnover.

## The twenty-minute weekly review

{:.steps}

1. **Update the spreadsheet.**
2. **Compute revenue per hour** and the key conversions.
3. **Write down one win and one problem.**
4. **Choose one change** for next week.

That ritual alone puts you ahead of most of the platform — not because the numbers are
magic, but because most people never look.

## Common mistakes

- Tracking likes and follower counts instead of revenue and conversion.
- Comparing raw totals across different session lengths.
- Changing five things, then attributing the result to a favourite.
- Declaring an experiment won on a tiny sample.
- Building a dashboard so elaborate you stop updating it.

## Checklist

- [ ] Spreadsheet created, one row per stream.
- [ ] Revenue per hour calculated weekly.
- [ ] Three conversion rates tracked.
- [ ] Funnel drop-off identified.
- [ ] One experiment running, with a written hypothesis.
- [ ] Twenty-minute weekly review scheduled.

## Sources

- Stripchat Help Centre — [What's StripScore and how to boost it](https://support.stripchat.com/hc/en-us/articles/5789747683857-What-s-StripScore-and-how-to-boost-it) (checked 3 December 2026).
- Stripchat Help Centre — [Ways to earn](https://support.stripchat.com/hc/en-us/articles/4410734356753-How-to-make-money-on-Stripchat-ways-to-earn) (checked 3 December 2026).
