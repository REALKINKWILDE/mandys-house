---
title: "Cam Analytics: A 20-Minute Weekly Review"
level: intermediate
order: 7
subtitle: "Replace guesswork with a measurement habit you will keep."
description: "Read your earning statistics, notice when two numbers disagree, and keep a 20-minute weekly review, a one-screen dashboard and a quiet-week table."
reading_time: 7
related:
  - understanding-stripscore
  - data-experimentation-scale
  - retention-engineering
  - retention-community
date: 2026-12-17
reviewed: 2026-12-18
next_review: 2027-06-17
---
You can run 20 streams and still not know which change worked, and a small spreadsheet fixes that. This guide builds 1 table, a few numbers and a weekly review that takes about 20 minutes.

## Choose the numbers in this order

1. Revenue per hour. Stripchat describes revenue as roughly 50 to 80% of StripScore, and [the StripScore guide]({{ '/guides/starter/understanding-stripscore/' | relative_url }}) explains that weighting.
2. Average payment: USD earned divided by the number of payments.
3. Conversion: viewer to first tipper, tipper to private show, viewer to Fan Club member.
4. Retention: returning viewers, and members who renew.

## Viewer count is a lagging metric

Because the number in the corner follows your hours, hosting, follows and placement, it moves last, so track the inputs you control instead.

| Input | How to record it | What it tells you |
|---|---|---|
| Hours streamed | Total live time for the week | Whether the week was long enough to judge |
| First 15 minutes | Did you greet each arrival, and how many stayed? | Whether your opening works |
| Follows | New follows per stream | Whether the visit was worth remembering |
| Tips per hour | Tokens divided by hours | Whether the offer converts |

Rough counts are fine, because a weekly number beats a perfect one you record once.

## Read the earning statistics page

Open the page from the token balance button, then Earnings, to see 4 panels at the top.

| Panel | What it shows | What it cannot tell you |
|---|---|---|
| My Rating | StripScore and a progress bar | Which input moved it |
| Followers | Users who keep you in Favorites | Who spent |
| Private Show Rating | A 1 to 5 score and the votes | Why a viewer voted low |
| My Performance | Average hourly income from your last 30 hours | Your week or your month |

"My Performance" covers 30 hours, so one long private show moves it. Tokens History lists each transaction, and Paying Users groups tips by viewer, source and last tip date. Stripchat updates the page every 24 hours, and the filters cover this month, the previous 4 months or your whole history. The [revenue per hour calculator]({{ '/tools/revenue-per-hour/' | relative_url }}) turns your own hours and tokens into a monthly range with every assumption visible.

## A diagnostic table for a quiet week

Use this table before you change your schedule, prices or menu, and make 1 change then wait a week.

| What you see | Likely cause | Next step |
|---|---|---|
| Few arrivals all week | Short hours, irregular times, broad tags | Hold a regular slot, raise hours gradually, tighten your Topic |
| Arrivals who leave within 2 minutes | The room is not readable, or nobody hosts | Greet, say what the room is, check the grid preview |
| Arrivals, no chat | Microphone off, or the host is on a phone | Run the quiet-room routine in the chat guide |
| Chat, no tips | The offer or Tip Menu is unclear | Check the ladder and a low entry goal |
| Tips, few returns | No reason to return | Post your schedule, use names, keep a weekly format |

No row is a diagnosis of you.

A menu fix has 2 parts. Make the item clear, and check that you would happily perform it on a low-energy day. Stripchat requires a paid Tip Menu item to be performed. The [offer ladder guide]({{ '/guides/intermediate/offer-architecture/' | relative_url }}) sets out that rule and the refund route.

## Compare only to your own last 4 weeks

The only fair comparison is your own last 4 weeks, because 1 big night can mislead you.

- Compare this week with your rolling 4-week average, since you cannot see a model who is having a slow month.
- Do not compare with the top room or a model who started last month, because you cannot see their hours, regulars or luck.
- For larger samples and controlled tests, the [advanced data guide]({{ '/guides/advanced/data-experimentation-scale/' | relative_url }}) takes the same method further.

## When two numbers disagree

Your sheet and the platform will disagree sometimes, and the cause is usually a window rather than a mistake.

| What disagrees | Likely cause |
|---|---|
| My Performance is higher than your sheet | The panel averages your last 30 hours |
| Your total differs from a studio's | The reports may use different date ranges or time zones |
| Today's total looks too low | Stripchat updates the page every 24 hours |
| A payout week holds less than you expect | The payout week runs Monday to Sunday, in UTC |

Pick the longer period, write down which number you used, and compare results per hour or per viewer. When 2 totals still disagree, note both and say which one you trust.

## Find the largest drop-off

Find the step where you lose the largest share of viewers, then fix that step ([converting viewers guide]({{ '/guides/starter/converting-viewers/' | relative_url }})).

- Many viewers, few tips: the Tip Menu needs clearer items, or the room needs more conversation (see the [offer ladder guide]({{ '/guides/intermediate/offer-architecture/' | relative_url }}) and the [chat moderation guide]({{ '/guides/intermediate/chat-moderation/' | relative_url }})).
- Private shows, no Fan Club members: check the perks and how you promote them ([Fan Club guide]({{ '/guides/intermediate/fanclub-recurring-revenue/' | relative_url }})).
- Good first visits, few returns: work on retention ([retention and community guide]({{ '/guides/starter/retention-community/' | relative_url }})).

## Build one spreadsheet

Use 1 row per stream, with these columns for the numbers above.

| Date | Hours | Tokens | USD | Revenue/hr | Follows | Notes |
|---|---|---|---|---|---|---|

The notes column matters more than it looks, because "Wheel sold well" and "audio was bad" are details you forget.

## One experiment, written down

Write the test before you change 1 thing, then keep the record beside the weekly numbers.

{:.steps}

1. **Write a hypothesis** you could prove wrong before you change a setting.
2. **Run it on similar streams**, with the same days, length and promotion.
3. **Decide** to keep, revert or repeat, and write the reason in the log.

| Date | Hypothesis | Change | Metric | Result | Decision |
|---|---|---|---|---|---|
| 3 March 2026 | Greeting by name lifts tips | Greet each arrival | First tippers | 4, up from 2 | Keep |
| 17 March 2026 | A 60-token goal lifts first payments | Low goal 40 to 60 | First tippers | 3, down from 4 | Revert |

A single good night is not a result, so check the sample size in run one test at a time.

## A one-screen dashboard

Put these numbers at the top of the sheet, so you read them before any detail, and leave extra columns below.

- Revenue per hour this week against your 4-week average, and first tippers per stream against last week.
- Returning viewers, counted by name.
- Hours live, so you know how much the week can prove.

## Track retention and churn

Retention answers whether the same people come back, and churn is the share of members who cancel each month. The starter guide shows how to [measure returning viewers]({{ '/guides/starter/retention-community/' | relative_url }}), and [advanced retention engineering]({{ '/guides/advanced/retention-engineering/' | relative_url }}) keeps the 5 numbers that show whether growth is real.

## The 20-minute weekly review

{:.steps}

1. **Update the spreadsheet** with this week's streams, hours and tokens.
2. **Add the inputs:** greetings, follows and tips per hour.
3. **Calculate revenue per hour** and the main conversion rates.
4. **Compare with your own last 4 weeks**, never with anyone else.
5. **Write 1 win and 1 problem** in the notes column.
6. **Choose 1 change** for next week and add it to the log.

Book the same 20 minutes each week, ideally before your next stream, and take 1 change from the review. If the week was quiet, the table above gives you a place to look. In month 1, you can also [run the weekly review in the launch plan]({{ '/guides/starter/30-day-launch-plan/' | relative_url }}).

## Common mistakes

- Tracking likes and follower counts instead of revenue and conversion.
- Comparing your week with someone else's highlight reel.
- Reading a 30-hour panel as if it were your week.
- Changing 5 things, then crediting the result to a favourite.
- Declaring a test won on a tiny sample.
- Building a dashboard so detailed that you stop updating it.

## Checklist

- [ ] Spreadsheet created, 1 row per stream.
- [ ] Revenue per hour and 3 conversion rates calculated each week.
- [ ] Inputs recorded: hours, first 15 minutes, follows, tips per hour.
- [ ] Earning statistics page read, panels and tabs understood.
- [ ] Any gap between 2 totals traced to a cause.
- [ ] Largest drop-off identified.
- [ ] Week compared with my own last 4 weeks, and 1 test running with a written hypothesis.
- [ ] Dashboard numbers at the top of the sheet, and a 20-minute review booked.

## Sources

- Stripchat Help Centre — [What's StripScore and how to boost it](https://support.stripchat.com/hc/en-us/articles/5789747683857-What-s-StripScore-and-how-to-boost-it) (checked 17 December 2026).
- Stripchat Help Centre — [What is the Tip Menu?](https://support.stripchat.com/hc/en-us/articles/4410727800977-What-is-the-Tip-Menu) (paid items must be performed; checked 17 December 2026).
- Stripchat Help Centre — [Ways to earn](https://support.stripchat.com/hc/en-us/articles/4410734356753-How-to-make-money-on-Stripchat-ways-to-earn) (checked 17 December 2026).
- Stripchat Help Centre — [Earning statistics page](https://support.stripchat.com/hc/en-us/articles/4410734346257-Earning-statistics-page) (checked 17 December 2026).
- Stripchat Help Centre — [Earning statistics page for studios](https://support.stripchat.com/hc/en-us/articles/4410734389777-Earning-statistics-page-for-studios) (checked 17 December 2026).
- Stripchat Help Centre — [Common payout and withdrawal issues](https://support.stripchat.com/hc/en-us/articles/40676988167313-Common-payout-withdrawal-issues) (checked 17 December 2026).
