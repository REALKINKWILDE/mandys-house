---
title: "Test One Change at a Time: Track Your Numbers"
level: advanced
order: 4
subtitle: "Run disciplined tests so growth repeats instead of relying on luck."
description: "Work out what an hour earns, group viewers by their first week, and test one change at a time with a written log, so a gain repeats."
reading_time: 9
related:
  - analytics-experimentation
  - retention-engineering
  - business-model-strategy
  - advanced-pricing
date: 2026-12-17
reviewed: 2026-12-29
next_review: 2027-06-29
---
One strong night is not evidence. A change that repeats across 3 similar nights is.

At scale, intuition stops being enough. You need a measurement system and the discipline to separate a real gain from a good week. Both cost less than a new camera.

## What an hour earns

Revenue per hour = tokens × USD 0.05 ÷ hours live. Stripchat states that 1 token is worth USD 0.05 for a model. The result is a gross platform figure, not take-home income.

Stripchat's payout article describes an average above 55% of user spending paid out to models. The same article says the model token value stays at USD 0.05. Treat the percentage as context, not as a number to multiply. Your own token count is the number you can act on.

Example: 6,000 tokens over a 4-hour stream gives 6,000 × USD 0.05 = USD 300, or USD 75 an hour.

Track these numbers beside revenue per hour:

- **Average transaction value:** tokens ÷ paying viewers.
- **Conversion rates by stage:** how many viewers move to the next stage ([viewer stages]({{ '/guides/advanced/lifecycle-conversion/' | relative_url }})).
- **Retention and churn:** [returning viewers and renewals]({{ '/guides/advanced/retention-engineering/' | relative_url }}).
- **Effective hourly profit:** net profit ÷ all hours, including preparation and admin.

If a proposed change cannot plausibly move one of these numbers, it is not an experiment.

Example: you work 9 hours in a week, with 5 hours live and 4 hours of editing, messages and admin. The week nets USD 180 after fees. The effective hourly profit is USD 20, which is lower than the live hours suggested. The extra hours are real work, and the number should include them.

## What the platform dashboard already shows

Your earnings statistics page has 4 panels. "My Rating" shows StripScore and a progress bar. "Followers" counts the users who keep you in Favorites. "Private Show Rating" shows the 1 to 5 score and the number of votes. "My Performance" shows your average hourly income from the last 30 hours of broadcasts.

Read the panels as short windows, not as a verdict. "My Performance" covers 30 hours, so one generous private show moves it. The page also has a Tokens History tab by transaction and a Paying Users tab by viewer. All of the tips are in the Paying Users tab, split by source. The sources include public tips, Spy mode and private shows, next to the date of the last tip. Stats update every 24 hours, and filters cover the current month, the previous 4 months, or your whole history.

Copy the monthly figures into your own file on the same day each month. A platform panel answers what happened. Your own file answers whether your change worked.

## If you have no dashboard yet: use public signals

The earnings statistics page and your own file are the best sources for a test once you have a month of figures to compare. Use them when they are available.

Before then, test one change with public signals. Choose the change and the signal before you start. Signals you can see in the room include returning chat names, viewers who tip, viewers who request a private show, and the start times and themes that bring people back. Write the hypothesis in the experiment log, run it on similar streams, and note what you see on each row.

Mark revenue per hour as unmeasured on those rows, because you have no earnings data yet. Do not fill the gap with a guess. A test on public signals still tells you whether a change brought people back or moved them one stage. Switch to revenue per hour when dashboard data exists, and keep the earlier rows in the log so the reason for each decision stays readable. The [analytics guide]({{ '/guides/intermediate/analytics-experimentation/' | relative_url }}) shows the same method with a single table.

## Cohorts, not snapshots

A snapshot tells you what happened on Tuesday. A cohort tells you whether the viewers who arrived in March are still present in June.

- Group viewers by first-engagement week.
- Track the returning rate over the following weeks.
- A flat curve is a loyal core. A steep drop points at a retention problem.

Compare the cohort before a change with the cohort after it. One good stream says little about retention. Give a new cohort 4 weeks before you judge it, and compare like with like. For the weekly numbers behind a cohort, read [how to track retention week by week]({{ '/guides/advanced/retention-engineering/' | relative_url }}). For the platform score, the [StripScore guide]({{ '/guides/starter/understanding-stripscore/' | relative_url }}) explains how StripScore moves over weeks.

## Run one test at a time

Write the test before you change anything. A test designed after the result is a story about the result.

{:.steps}

1. **Write a hypothesis you can prove wrong.** Example: "raising the wheel price to 40 tokens keeps wheel use steady and lifts revenue per hour".
2. **Choose the metric** before you start, such as revenue per hour or wheel use per hour.
3. **Change one variable.** Leave every other setting as it is.
4. **Hold the conditions comparable:** same days of the week, similar hours, similar promotion.
5. **Repeat the test** across several similar streams, not one.
6. **Decide** to keep the change, revert it or repeat the test.

Small samples lie. One big night looks like a breakthrough, and one dead night looks like failure. Both happen without any change at all. For price changes, the [pricing guide]({{ '/guides/intermediate/advanced-pricing/' | relative_url }}) shows how to test one price at a time.

A price test changes the price, not the obligation. Do not test a higher price on an item you would resent performing, because Stripchat requires a paid Tip Menu item to be performed. Test price on work you are happy to deliver ([the Tip Menu rule]({{ '/guides/intermediate/offer-architecture/' | relative_url }})).

Choose the sample before you start. Three similar streams is a minimum for a first read, and 6 is better for a small change. If the gap between your best and worst night is wider than the gap the change produced, you cannot separate a gain from noise.

## Keep an experiment log

| Date | Hypothesis | Change | Metric | Result | Keep? |
|---|---|---|---|---|---|
| 12 March 2026 | A 40-token spin keeps wheel use steady | Wheel price 30 to 40 tokens | Spins per hour, revenue per hour | 3.1 spins, USD 21 an hour | No, revert |

The log stops you testing the same idea every 3 months. For a solo business, the log is the closest thing to a memory. Add the reason for each decision, because a result without a reason is hard to read later. If you are in month 1, you can [log your launch plan tests]({{ '/guides/starter/30-day-launch-plan/' | relative_url }}) in the same file.

## A worked comparison

Example: September earns 1,100 tokens an hour across 40 hours. In October you raise the Goal from 500 to 800 tokens and leave every other setting alone. October earns 1,150 tokens an hour across the same 40 hours, and 3 of the 4 weeks beat the September average. The change is worth keeping for another month.

Example: October also adds a new late-night stream, so the month has 2 changes and a different audience. The comparison cannot separate the 2 causes. Revert one change, keep the log, and test again in November.

## One dashboard you will still update

- One spreadsheet, one row per stream.
- Columns: date, start time, hours live, tokens, private minutes, new followers, returning viewers, notes.
- A monthly summary tab: revenue, fees, profit, retention, churn.
- Optionally, one chart of revenue per hour over time.

Write the notes column by hand, and keep it short: "new collaborator", "contest hour", "holiday week". Later, the notes column explains a strange month better than the numbers do.

You do not need business-intelligence software. You need a file you will still open in week 40. If the file becomes too heavy to update, delete a column before you delete the habit.

The [financial management guide]({{ '/guides/intermediate/financial-management/' | relative_url }}) shows how to turn the same rows into monthly profit.

## The 15-minute weekly review

Give the weekly review 15 minutes, and end with 1 decision. Use only the numbers you already log.

{:.steps}

1. **Copy the week's rows** into the dashboard, with hours live, tokens and followers.
2. **Calculate 3 numbers**: revenue per hour, average transaction value and returning viewers.
3. **Compare each number with your own 4-week average**, not with another model.
4. **Read the open test row** and check the sample against the plan you wrote.
5. **Name 1 bottleneck** and choose 1 change for next week.
6. **Write the decision** in the log, with the reason, and close the file.

Example: the week earned USD 62 an hour, and your own 4-week average is USD 55. The open test raised the wheel price across 3 similar streams, so the sample matches the plan. Close the test, then start the next one.

Keep 1 row per week beside the experiment log:

| Week | Hours live | Revenue per hour | Own 4-week average | Open test | Decision |
|---|---|---|---|---|---|
| Example week | 7 | USD 62 | USD 55 | Wheel price 30 to 40 tokens | Keep |

The table is a record of decisions, not a scorecard. No benchmark from another model belongs in it.

## Season, contests and other changes

In practice, several things change at once: season, holidays, platform updates, a collaborator, your own energy.

Contests change the room too. Stripchat's 3-Hour Contest ranks models by unique paying users and tokens earned in a 3-hour window. Offline tips and tokens from content sales do not count toward it. Boost Time doubles StripPoints in that window. A test that runs through a contest window may measure the contest, not your change.

When the numbers move, ask what else changed before you credit your last change. Sometimes the honest answer is that the cause is not known yet. Run the test again.

## Review rhythm

- **Weekly:** inputs (hours, revenue per hour, conversions) plus one change, in [the 15-minute review](#the-15-minute-weekly-review).
- **Monthly:** trajectory (profit, retention, churn) plus one strategic adjustment.
- **Quarterly:** [review the business model each quarter]({{ '/guides/advanced/business-model-strategy/' | relative_url }}) and run the larger tests.

Start with the [weekly review in the analytics guide]({{ '/guides/intermediate/analytics-experimentation/' | relative_url }}) and add the monthly and quarterly steps later. If you miss a week, return at the next slot rather than doubling the work.

Each review fits on one page. Write the 3 numbers, the change you made, and the one decision for next month. A review you can read in 2 minutes is a review you will keep doing.

## Common mistakes

- Testing several variables at once.
- Declaring a winner on a tiny sample.
- Tracking follower counts instead of revenue and retention, once the dashboard can show them.
- No log, so the same lesson is learned again every year.
- Ignoring season, holidays and other causes outside your control.
- A dashboard with 20 columns that you stop updating in month 2.
- A weekly review that grows into a long report with no decision at the end.

## Checklist

- [ ] Revenue per hour formula written down.
- [ ] Cohort tracking in place.
- [ ] Platform panels copied into your own file monthly.
- [ ] Hypothesis template ready.
- [ ] Experiment log started.
- [ ] One dashboard, maintained.
- [ ] Weekly, monthly and quarterly reviews scheduled, with the weekly review kept to 15 minutes.

## Sources

- Stripchat Help Centre — [Token value for models](https://support.stripchat.com/hc/en-us/articles/4410734353553-How-much-is-a-Stripchat-token-price-value-and-cost-for-models) (checked 17 December 2026).
- Stripchat Help Centre — [What is the Tip Menu?](https://support.stripchat.com/hc/en-us/articles/4410727800977-What-is-the-Tip-Menu) (paid items must be performed; checked 17 December 2026).
- Stripchat Help Centre — [Payout percentage explained](https://support.stripchat.com/hc/en-us/articles/4410727786769-How-much-does-Stripchat-pay-payout-percentage-explained) (checked 17 December 2026).
- Stripchat Help Centre — [StripScore and how to boost it](https://support.stripchat.com/hc/en-us/articles/5789747683857-What-s-StripScore-and-how-to-boost-it) (checked 17 December 2026).
- Stripchat Help Centre — [Earning statistics page](https://support.stripchat.com/hc/en-us/articles/4410734346257-Earning-statistics-page) (checked 17 December 2026).
- Stripchat Help Centre — [Model Contests](https://support.stripchat.com/hc/en-us/articles/4410727853585-Model-Contests) (checked 17 December 2026).
