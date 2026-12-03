---
title: "Measuring churn properly"
date: 2027-01-28
category: "Retention"
category_slug: retention
day: 149
description: "Most models who say \"my churn is bad\" are not measuring churn. They are noticing that someone stopped coming, which is an anecdote. Actual churn is a rate, and a rate requires a denominator."
reading_time: 3
layout: post
---
Most models who say "my churn is bad" are not measuring churn. They are noticing that someone
stopped coming, which is an anecdote. Actual churn is a rate, and a rate requires a denominator.

## Define the behaviour first

"Churn" is meaningless until you say what is churning:

**Visitor churn** — people who watched and stopped watching.
**Payer churn** — people who tipped and stopped tipping.
**Subscriber churn** — Fan Club members who did not renew.
**Regular churn** — people who came weekly and stopped.

Each has a different fix. Mixing them produces a general anxiety, which is not actionable.

For most models, **payer churn** is the one worth measuring, because it is the one attached to
income.

## The formula, plainly

> **Churn rate = people who did not return ÷ people who were active last period**

Simple version, monthly:

- **Last month's payers:** 20.
- **Of those, how many tipped again this month?** 8.
- **Churn rate:** 12 ÷ 20 = 60%.

That is high, and for most accounts in their first year it is normal. The number matters for
the **trend**, not the absolute value.

## Where the data is

Stripchat's earnings page gives you what you need:

- **Paying Users** — each person, broken down by source, with the date of their last tip and
  their total.

- **Tokens History** — every transaction.
- Period filters for the current month, any of the previous four, or lifetime.

Sort Paying Users by last-tip date and you have a crude but honest cohort list.

## The three mistakes

**1. Counting visitors as churn.** A room with 200 passers-by and 6 tippers is not 97% churn;
it is a normal funnel. Measure payers.

**2. Forgetting the denominator.** "I lost five regulars" means nothing without knowing you had
seven or fifty.

**3. Comparing across seasons.** January and December are not comparable. Compare this month
with the same month's trend, not with a holiday spike.

## Cohorts, lightly

You do not need a spreadsheet. A simple version:

| Month | Payers | Returned next month | Rate |
|---|---|---|---|
| Nov | 18 | 9 | 50% |
| Dec | 22 | 11 | 50% |
| Jan | 16 | 6 | 37% |

Three rows, and you can see whether the pattern is stable. A stable 50% is a functioning room; a
falling rate is a signal.

## What counts as "returned"

Decide, then be consistent:

- **Tipped at all** in the following month? (Generous.)
- **Tipped at least 50% of the previous amount?** (Stricter.)
- **Visited at all?** (Loosest — but you cannot measure it reliably.)

Pick one and stick with it. Changing the definition mid-year makes the trend meaningless.

## The recovery rate

The metric most people miss: **of the people who lapsed last month, how many came back this
month?**

That number tells you whether your room has gravity. A high churn rate with a high recovery rate
is a revolving door that works. A low churn rate with no recovery is a room that is slowly
ageing out.

## What churn actually tells you

| Pattern | Meaning |
|---|---|
| High churn, high recovery | Healthy flow, normal turnover |
| Low churn, low recovery | Stable core, slow decline |
| High churn, low recovery | Something structural is wrong |
| Falling churn over months | Retention is improving |

Only the third row is an emergency.

## The honest expectation

In the first year, most accounts lose more than half of their payers each month. That is not
failure; it is a small audience with a long tail of one-time buyers.

What you are looking for is not a low number. It is a number that is **getting better**, and a
recovery rate that proves people can come back.

## Checklist

- [ ] Churn type defined (payer, subscriber, visitor).
- [ ] Formula applied with a denominator.
- [ ] Three months of data collated.
- [ ] "Returned" definition fixed.
- [ ] Recovery rate calculated.
- [ ] Pattern identified from the table.
- [ ] No comparison across seasons.
- [ ] Trend reviewed quarterly, not nightly.

## Sources

- Stripchat Help Centre — [Earning statistics page](https://support.stripchat.com/hc/en-us/articles/4410734346257-Earning-statistics-page) (checked 3 December 2026).
- Stripchat Help Centre — [How to create your Fan Club](https://support.stripchat.com/hc/en-us/articles/4410727892625-How-to-create-your-Fan-Club) (checked 3 December 2026).
- Stripchat Help Centre — [How much is a Stripchat token: price, value and cost for models](https://support.stripchat.com/hc/en-us/articles/4410734353553-How-much-is-a-Stripchat-token-price-value-and-cost-for-models) (checked 3 December 2026).
