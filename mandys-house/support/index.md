---
layout: page
title: "Support Mandy’s House"
subtitle: "Free to read, forever. Tips keep it that way."
description: "Mandy's House has no ads, no paywall and no affiliate links. If the guides helped, you can leave a tip to keep the site free."
permalink: /support/
eyebrow: "Support"
---
This site has no ads, no sponsors, no affiliate links and no email capture. Nothing is
behind a paywall, and there's no "premium" tier. That's deliberate — it means the advice
isn't shaped by who's paying.

The trade-off is that it costs money and time to run: hosting, the domain, and the hours
it takes to research and write a long guide properly. If something here saved you a bad
night, a wasted month, or a chargeback, a tip covers the next one.

{% if site.data.support.placeholder %}
<p class="tip-note"><strong>Tip links are being set up.</strong> Check back soon — nothing
on the site is behind a paywall in the meantime.</p>
{% else %}
<ul class="tip-grid">
  {%- for option in site.data.support.options %}
  <li>
    <a class="tip-card" href="{{ option.url }}" rel="noopener">
      <span class="tip-card__name">{{ option.name }}</span>
      <span class="tip-card__blurb">{{ option.blurb }}</span>
      <span class="tip-card__go">
        Leave a tip<span class="sr-only"> to {{ option.name }}</span>
        <svg class="icon icon--xs" aria-hidden="true"><use href="#i-external"></use></svg>
      </span>
    </a>
  </li>
  {%- endfor %}
</ul>
{% endif %}

{%- if site.data.support.monthly and site.data.support.monthly.url != "" %}

## Prefer monthly?

<a class="btn btn--ghost" href="{{ site.data.support.monthly.url }}" rel="noopener">{{ site.data.support.monthly.name }}</a>
{{ site.data.support.monthly.blurb }}
{%- endif %}

## What the money goes to

<ul class="plain-list">
  {%- for use in site.data.support.uses %}
  <li><strong>{{ use.title }}.</strong> {{ use.body }}</li>
  {%- endfor %}
</ul>

I'd rather be upfront than grateful-and-vague: this isn't a charity and it isn't a
full-time income. It covers its costs, and when it does better than that, the extra buys
research time for harder guides.

{% include testimonial.html %}

## Other ways to help that cost nothing

- **Share a guide with someone who needs it.** The person about to spend their first
  month guessing is exactly who this is for.
- **Subscribe to the [RSS feed]({{ '/feed.xml' | relative_url }}).** It's the only
  distribution channel here, and it doesn't track you.
- **Send a correction.** Accuracy is the whole product. A precise correction is worth more
  than a tip.
- **Link to a guide** from a forum, Discord or group where the question keeps coming up.

## A note on what I won't take

No payment for coverage, placement, reviews or links. No affiliate deals. No sponsored
posts. If that ever changes, it will be disclosed on the page where it appears — but the
plan is that it doesn't change.

<p class="callout"><strong>18+ only.</strong> Tips are voluntary gifts for free
educational content. Nothing here is a service, subscription or investment, and nothing
buys influence over what gets written.</p>
