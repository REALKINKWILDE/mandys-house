---
title: "A/B testing your profile for rank"
date: 2027-05-18
updated: 2027-05-18
category: "StripScore & Discovery"
category_slug: stripscore-and-discovery
day: 259
description: "You cannot test a ranking you cannot see, but you can test the elements that feed it. How to change 1 element at a time, even with a small audience."
reading_time: 4
layout: post
---
You cannot A/B test a ranking you cannot see. You can test the elements that feed the
ranking: the first panel, the avatar, the Topic, 1 price, 1 album, 1 time slot. With
a small audience, 1 variable at a time is the only method that produces an answer you
can trust.

## What you can test

| Element | What changes | What you measure |
|---|---|---|
| First panel | Wording and order | Profile views that lead to room entries |
| Avatar | The image | Clicks from Feed or social links |
| Topic | Wording | Time to the first chat message |
| Tip Menu | One price | Requests for that item |
| Album | Price or description | Sales |
| Schedule | One time slot | Tokens per hour |

Start with the first panel, because that panel is the text a viewer reads before
deciding whether to enter your room.

## The method

1. Record a baseline for 2 weeks with the current version.
2. Change 1 thing: 1 panel, 1 sentence, 1 image.
3. Hold everything else still for 2 more weeks.
4. Compare the same measure with the same denominator.
5. Keep the change or revert the change, and write down which 1 you chose.

1 month and 1 finding is a realistic pace. The [guide to testing one change at a time](/guides/advanced/data-experimentation-scale/) covers writing a log and reading the result.

## Why 1 variable

If you change the panel, the avatar and a price in the same fortnight and the numbers
rise, you have learned nothing you can repeat. You may also keep 2 changes that did
nothing and credit the wrong change. 1 variable is slower, and 1 variable is the only
version that produces knowledge.

## What ruins a test

- Hours, because streaming more during the test fortnight means you measured hours.
- Seasonality, because a holiday week is not a normal week.
- Promotion, because a campaign during a test changes the traffic.
- A sudden rush of traffic, because a clip or a contest brings a crowd, so note the event and extend the test.
- Your own mood, because a flat fortnight produces flat numbers whatever you changed.

## Use a rate, not a count

With a small audience, counts move too easily, so convert each result to a rate.

Example: a baseline of 40 profile views and 8 room entries is 20%. A test with 60
views and 15 entries is 25%, which is a result you can act on. A test with 12 entries
and no view count is not a result you can act on.

## The profile as a funnel

A profile has stages, and testing the wrong stage wastes the month.

1. Seen: the thumbnail and the title.
2. Clicked: the first panel does this job.
3. Entered: the room does this job.
4. Stayed: your greeting and your Topic do this job.
5. Paid: the Tip Menu does this job.

Test the stage that is losing people. If people click and do not enter, the first
panel is not the problem. Look at what a viewer sees in the first seconds after
entering the room.

## What not to test

- Your boundaries, because boundaries are not a variable.
- Your floor price, because a price below your limit is not an experiment.
- Your personality, because testing a persona is a way to sound like nobody.
- The ranking itself, because you cannot see the ranking and you cannot randomise the ranking.

## Keep a log

Write 1 line for each test:

```text
Date | Changed | Predicted | Actual | Kept?
```

The prediction column is what makes this record a test rather than a series of edits.
If you cannot say what you expect, you do not have a hypothesis, and next month you
will change 5 things again.

Keep the log in the same place as your weekly numbers. A test that lives in a notebook
you open once a month is a test you will repeat by accident.

## Start with a small test

If a fortnight feels long, start with the smallest change you can measure. Rewrite 1
sentence in your first panel and keep the same hours. Then count profile views that
turn into room entries for 2 weeks before and 2 weeks after. 4 weeks of that work is
enough to show a direction.

The first test is always slower than the second. Once the log exists, each new test
costs 1 line and 1 decision.

## After a year

At a fortnight per test, you finish the year with about 12 findings about your own
audience. No guide can supply those findings, because the findings depend on your
room, your hours and your regulars.

## Common mistakes

- Changing 3 elements and calling the change 1 test.
- Judging a test after 3 days.
- Comparing a test week with a record week.
- Measuring entries without counting profile views.
- Running a test through a holiday promotion.

## Checklist

- [ ] One element chosen for this test.
- [ ] Baseline fortnight logged.
- [ ] One variable changed, and nothing else.
- [ ] Hours held constant through the test.
- [ ] Rate-based measure used.
- [ ] Prediction written down before the change.
- [ ] Result logged in the same place as your weekly numbers.
- [ ] Keep or revert decided.

## Sources

- Stripchat Help Centre — [How can I set up my profile?](https://support.stripchat.com/hc/en-us/articles/4410734579729-How-can-I-set-up-my-profile) (checked 17 December 2026).
- Stripchat Help Centre — [Earning statistics page](https://support.stripchat.com/hc/en-us/articles/4410734346257-Earning-statistics-page) (checked 17 December 2026).
- Stripchat Help Centre — [What are Goal and Topic and how to set them up?](https://support.stripchat.com/hc/en-us/articles/4410734367889-What-are-Goal-and-Topic-and-how-to-set-them-up) (checked 17 December 2026).
