---
title: "Pricing Tests: Tokens, Tip Menu, Private Shows"
description: "Set prices from tokens and cash values, test one change at a time, and check private shows, Goals and Fan Club tiers against clear numbers."
related:
  - tokens-pricing-tip-menu
  - offer-architecture
  - financial-management
  - analytics-experimentation
date: 2026-12-17
reviewed: 2026-12-29
next_review: 2027-03-29
---
# I3. Pricing Tests: Tokens, Tip Menu, Private Shows

*Level 2 · Set prices from the numbers, then let testing adjust them.*

Stripchat describes revenue as roughly 50 to 80% of StripScore ([how StripScore works]({{ '/guides/starter/understanding-stripscore/' | relative_url }})). Pricing is the decision you repeat most often, and it deserves more than one guess. This guide converts tokens into cash, sets price bands, and tests 1 change at a time. The starter guide covers [how to build the menu these prices sit on]({{ '/guides/starter/tokens-pricing-tip-menu/' | relative_url }}).

## Start from unit economics

Convert tokens to dollars before you judge any price, because Stripchat states that 1 token is USD 0.05 for the model. The [token calculator]({{ '/tools/token-calculator/' | relative_url }}) does the conversion for any figure.

| Tokens | USD value | Example use |
|---|---:|---|
| 20 | USD 1.00 | small tip |
| 100 | USD 5.00 | menu item |
| 500 | USD 25.00 | album |
| 2,400 | USD 120.00 | 1 hour at 40 tokens a minute |

Those figures are gross, before tax, and they are still the right numbers for a decision. Stripchat's payout article says the model always receives USD 0.05 per token, whatever package the viewer bought. A viewer who buys a large package pays less per token, and that discount does not change your rate. Price the token figure, convert it, and ask whether the cash amount is worth the time.

Example: a private show at 40 tokens a minute returns USD 2.00 a minute. A 15-minute show returns 600 × USD 0.05 = USD 30.00 before tax. Compare USD 30.00 with the hour of preparation behind the show.

## Find price bands inside the official limits

Stripchat publishes outer limits for most offers. Your bands must stay inside those limits, and the gaps between bands do more work than the exact figures.

| Offer | Official range |
|---|---|
| Private or exclusive private show | 8 to 150 tokens per minute |
| Spy mode | 4 to 60 tokens per minute |
| Ticket show | 8 to 1,000 tokens for the whole show |
| Epic Goal | from 2,000 tokens |

The Tip Menu article sets no price range, so the menu is where your own judgement shows. We recommend bands that double at each step, so a viewer sees a decision rather than a rounding error.

| Band | Examples | Tokens |
|---|---|---|
| Impulse | hello, wink, pick the music | 5 to 25 |
| Mid | a request, a dance, toy control | 30 to 100 |
| Anchor | extended request, custom set | 120 to 300 |
| Premium | long private show, bundle | 400 to 1,000 |

If nothing sits between 100 and 1,000 tokens, that gap is where an interested viewer has no step to take. The offer ladder guide places these bands in order, from free chat to recurring income. The [pricing and money topic hub]({{ '/topics/pricing-money/' | relative_url }}) gathers this guide with the other money guides.

A price band does not change the Tip Menu rule. Stripchat requires you to perform an item once a viewer pays for it. An anchor or premium band must hold an activity you are happy to perform, not one you would only accept for the money. The [offer ladder guide]({{ '/guides/intermediate/offer-architecture/' | relative_url }}) sets out the rule and the refund route.

## Test one price at a time

No formula gives the right price in advance, because the audience, the hour and the month all move. You find it by changing 1 thing and watching what happens.

- Start modest, not cheap. Underpricing is a common first-month error, and a low price is harder to raise than a high price is to lower.
- Raise a price by 10 to 20% at a time, then keep everything else the same for at least 6 streams.
- Watch 2 numbers: the number of purchases and the revenue per hour. Stop when purchases fall faster than the price rises.
- Test again as the audience grows, because a price that worked at 200 followers can be wrong at 2,000.

Record each test in 1 line: date, item, old price, new price, streams, purchases, revenue per hour. The [analytics guide covers how to run that test over a full week]({{ '/guides/intermediate/analytics-experimentation/' | relative_url }}). With more data, [run larger tests with an experiment log]({{ '/guides/advanced/data-experimentation-scale/' | relative_url }}).

## Test a whole-menu rebalance over 2 weeks

Testing 1 row at a time is slow when a menu holds 12 to 18 rows. If you want to compare 2
versions of the whole menu, run a 2-week comparison. This is our suggestion, not a
Stripchat method.

1. **Write the baseline menu and 1 variant.** A useful variant changes the shape, not every
   row. You can raise every price by 20%, or rebalance the menu with a cheaper entry row
   and a higher anchor. The [tag-aligned menu]({{ '/resources/tip-menu-templates/' | relative_url }})
   is 1 example with an entry row and an anchor in the same list.
2. **Freeze everything else.** Keep private show rates, Goals, Topic, schedule, lighting,
   outfit themes and stream length the same, so the menu is the only change.
3. **Alternate the menus week by week.** Week 1 runs the baseline, week 2 the variant. If
   you can, run a second 2-week cycle with the order swapped, because traffic differs from
   one week to the next.
4. **Compare 2 numbers per stream.** Menu purchases per hour is the number of paid menu
   items divided by broadcast hours. Tokens per hour is total tokens divided by broadcast
   hours.
5. **Judge after several streams on each menu, not 1.** Aim for a similar number of streams
   at similar times on both versions.
6. **Then test 1 price at a time.** When you know which version your room prefers, use the
   single-price test above on the rows that matter most.

Stripchat's Earnings page averages your hourly income over your last 30 hours of
broadcasts. A 2-week test at 15 hours a week is 30 hours of broadcasts, which is the window
that average covers, and the average moves slowly. A returning regular, a strong hour or a
holiday can move revenue per hour with no menu change, which is why alternating the weeks
helps.

Read the 2 numbers together. If purchases per hour falls while tokens per hour rises, each
buyer is paying more. If both fall, the variant is not working for your room yet. Those
are readings for your own record, not thresholds from Stripchat.

## Price the private-style shows

- **Private show.** Set a per-minute rate clearly above your menu items, and state what is included before the timer starts.
- **Group show.** Several viewers pay per minute, so price for the pacing you can keep with more than 1 person in the room.
- **Ticket show.** Charge 1 price for the whole show and describe the format in the announcement.
- **Minimum duration.** Stripchat lets you set a minimum length for private and exclusive private shows.

Minimum duration deserves attention, because it decides who takes the risk. A viewer who leaves early pays for the minimum, and you receive the full amount. If you stop the show early, the viewer pays only for the minutes used. Technical problems cancel the minimum, so check your connection before a long booking.

Stripchat also gives you 2 discount tools. A temporary discount on private shows runs once in 24 hours and cannot be cancelled while it is active. The discount applies to any viewer who starts during the discount window. Personal Offers target grey viewers who have not bought tokens and who visited on 2 consecutive days. The offer gives 30% off a first private or exclusive private show, and it stays available for 7 days from activation. Once shown to a viewer, the offer gives 10 minutes to accept. The [offer ladder guide sets out the full Personal Offers rules]({{ '/guides/intermediate/offer-architecture/' | relative_url }}).

A short private show delivered well protects your private show rating, and viewers can see that rating after 10 ratings. A cheap, rushed show damages the factor that later buyers depend on. The [private shows and Cam2Cam pack]({{ '/resources/private-shows-and-cam2cam/' | relative_url }}) sets out what each format allows, including who can watch and who can record.

## Run a Ticket Show from announcement to close

Stripchat says a Ticket show charges 1 fixed price for the whole show, rather than a per-minute rate. You set the price between 8 and 1,000 tokens, and write a description. You also choose to start at once or after 5, 10 or 15 minutes. With a delay, you can see how many viewers have bought a ticket before you begin.

| Stage | What you do |
| --- | --- |
| 5 minutes before | Put the price, start time and length in your Topic, and describe what the show includes. |
| Start | Greet each ticket holder by name, and say how long the show runs. |
| First third | Open with the item you promised first, so buyers see value early. |
| Middle | Run the format in your description, and offer 1 or 2 choices that the buyers pick. |
| Final minutes | Finish at the announced time, and thank the buyers by name. |
| After | Offer 1 next step, such as your Tip Menu, a private show or the Fan Club. |

- **Announce a show you would run for 2 buyers.** A promised show that does not happen is a risk, and the [offer ladder guide sets out the rule]({{ '/guides/intermediate/offer-architecture/' | relative_url }}#the-tip-menu-rule-that-limits-every-rung).
- **Keep the description accurate.** Say what the ticket includes, and say what it does not include.
- **Convert the ticket price to USD first.** A 100-token ticket is USD 5.00 of token value at USD 0.05 per token.
- **Keep the promised length.** A show that ends early leaves buyers with a poor impression.
- **Test 1 detail at a time.** Change the price or the format between shows, not both, so you can see what moved sales.

Before you announce the show, check these 5 points:

- Price inside 8 to 1,000 tokens, and converted to USD.
- Description written, with the run time and the boundary.
- Start time posted in the Topic, with a delay of 5, 10 or 15 minutes.
- Run-of-show written for each part of the show.
- Next step ready to offer at the end.

## Use Goals as a price with a deadline

A Goal announces a public performance at a token amount, and Stripchat says the promised show must start when the Goal is reached. That rule sets your limit, because you must promise only a reward you can deliver at any hour the Goal could close and are happy to perform.

- You can add up to 5 Goals before you start a stream, and the next Goal is announced when one is reached.
- Stripchat's Community Guidelines treat a completed Goal that is not performed as a violation.
- Do not edit a Goal just before it completes, because the guidelines list that as misleading behaviour.
- A Goal announced inside a ticket show must say so in the Goal text, or the completed Goal counts as misleading.
- An Epic Goal starts at 2,000 tokens, stays visible while you are offline, and only tokens sent from the Epic Goal section count.
- A target that is too high feels unreachable, and a target that is too low gives viewers no reason to tip. Rotate a Goal that has sat at 90% for 3 weeks.

Example: a 3,000-token Goal that promises a 30-minute show carries USD 150 of token value at USD 0.05. Check that the reward fits the amount before you publish the Goal.

Non-nude and nude Goal ladders in [the goal progression guide]({{ '/guides/intermediate/goal-progression/' | relative_url }}) are examples to adapt, not guarantees or standard rates. [Goal rewards and scripts]({{ '/guides/intermediate/goal-rewards-and-scripts/' | relative_url }}) covers the wording, and [Goal progression templates]({{ '/resources/goal-progression-templates/' | relative_url }}) is a printable planner.

## Set Fan Club tier prices

Stripchat lets you change a Fan Club price at any time. You set the perks and the price, using a suggested value or your own figure.

- Design the middle tier as the best value, so a member sees the reason to pay more.
- Keep the top tier below 1 private show, or a member must choose between renewing and booking.
- Price for renewal, because a lower price that renews beats a higher price that churns.
- Check the current article before you promise a perk, because the optional extras are yours to define.

The [Fan Club guide designs tiers you can deliver every month]({{ '/guides/intermediate/fanclub-recurring-revenue/' | relative_url }}).

## Watch 4 numbers

- **Revenue per hour.** Stripchat's Earnings page calculates your average hourly income over your last 30 hours of streaming.
- **Average payment.** Total USD divided by the number of payments.
- **Conversion.** Viewer to first tipper, tipper to private show, viewer to Fan Club member.
- **Renewal.** Members who renewed divided by members due to renew.

We recommend reviewing these 4 numbers weekly in your own record, because the platform page shows a rolling 30 hours rather than your month. Before you judge a price change, [set a tax reserve and track profit]({{ '/guides/intermediate/financial-management/' | relative_url }}) from each payment.

## Common mistakes

- Pricing by the token number instead of the cash value.
- Never raising a price after the first month.
- 30 menu options that cause decision fatigue.
- Goals with rewards nobody wants, or a reward you cannot deliver at any hour.
- Cheap private shows that lower the rating you will rely on later.
- Changing everything at once, then blaming the wrong thing.
- A private show discount left active with no plan to review it.

## Checklist

- [ ] Prices converted to cash before deciding.
- [ ] Official limits checked for each offer.
- [ ] Menu tiered, with one real anchor.
- [ ] Every menu item is one I would happily perform on a bad day.
- [ ] Middle tier designed as the best value.
- [ ] Minimum duration decided for private shows.
- [ ] Ticket Show described, priced, timed and run-of-show written before I announce it.
- [ ] Goals tied to rewards I can perform at any hour, and rotated.
- [ ] One pricing test running, with a log.

## Sources

- Stripchat Help Centre — [What's StripScore and how to boost it](https://support.stripchat.com/hc/en-us/articles/5789747683857-What-s-StripScore-and-how-to-boost-it) (revenue roughly 50 to 80% of the score; checked 29 December 2026).
- Stripchat Help Centre — [Earning statistics page](https://support.stripchat.com/hc/en-us/articles/4410734346257-Earning-statistics-page) (hourly income averaged over your last 30 hours of broadcasts; checked 29 December 2026).
- Stripchat Help Centre — [Token value for models](https://support.stripchat.com/hc/en-us/articles/4410734353553-How-much-is-a-Stripchat-token-price-value-and-cost-for-models) (checked 17 December 2026).
- Stripchat Help Centre — [Payout percentage explained](https://support.stripchat.com/hc/en-us/articles/4410727786769-How-much-does-Stripchat-pay-payout-percentage-explained) (checked 17 December 2026).
- Stripchat Help Centre — [What is the Tip Menu?](https://support.stripchat.com/hc/en-us/articles/4410727800977-What-is-the-Tip-Menu) (paid items must be performed; checked 17 December 2026).
- Stripchat Help Centre — [What is minimum duration?](https://support.stripchat.com/hc/en-us/articles/4410734303377-What-is-minimum-duration) (checked 17 December 2026).
- Stripchat Help Centre — [How to set a temporary discount on Private shows](https://support.stripchat.com/hc/en-us/articles/11750390801553-How-to-set-a-temporary-discount-on-Private-shows) (checked 17 December 2026).
- Stripchat Help Centre — [How to use Personal Offers](https://support.stripchat.com/hc/en-us/articles/32545004774289-How-to-use-Personal-Offers) (checked 17 December 2026).
- Stripchat Help Centre — [What are Goal and Topic and how to set them up](https://support.stripchat.com/hc/en-us/articles/4410734367889-What-are-Goal-and-Topic-and-how-to-set-them-up) (checked 17 December 2026).
- Stripchat Help Centre — [What is Epic goal?](https://support.stripchat.com/hc/en-us/articles/4410734429073-What-is-Epic-goal) (checked 17 December 2026).
- Stripchat Help Centre — [Community Guidelines](https://support.stripchat.com/hc/en-us/articles/4410728017553-Stripchat-Community-Guidelines) (not performing a completed goal, or editing goals right before completion, counts as a violation; checked 17 December 2026).
- Stripchat Help Centre — [How to create your Fan Club](https://support.stripchat.com/hc/en-us/articles/4410727892625-How-to-create-your-Fan-Club) (checked 17 December 2026).
- Stripchat Help Centre — [How to start a Ticket show?](https://support.stripchat.com/hc/en-us/articles/4410727725457-How-to-start-a-Ticket-show) (ticket price 8 to 1,000 tokens; description; start at once or after 5, 10 or 15 minutes; checked 29 December 2026).
- Stripchat Help Centre — [What is Stripchat Spy mode and how to use it](https://support.stripchat.com/hc/en-us/articles/4410734311441-What-is-Stripchat-Spy-mode-and-how-to-use-it) (checked 17 December 2026).
