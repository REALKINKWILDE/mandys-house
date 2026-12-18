---
layout: page
title: "Ways to Help Mandy’s House"
subtitle: "Free to read, forever. Here is how to help."
description: "Mandy's House has no ads, sponsors, affiliate links or paywall. Here is how to help: share a guide, send a correction, or follow the RSS feed."
permalink: /support/
eyebrow: "Support"
next_steps:
  - label: "Community"
    url: "/community/"
    note: "The Telegram channel and the Reddit community."
  - label: "Editorial standards"
    url: "/editorial/"
    note: "Why there are no ads or sponsors."
---
This site has no ads, no sponsors and no affiliate links. The newsletter is free and
optional, nothing is behind a paywall, and there is no "premium" tier. That is deliberate:
the advice is not shaped by who is paying.

{% if site.data.support.placeholder %}
<p class="callout"><strong>There is no tip jar open right now.</strong> If that changes, it
will appear on this page with no paywall, no tracking and no extra perks. The free ways to
help below matter more.</p>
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

## Ways to help that cost nothing

- **Share a guide with someone who needs it.** The person about to spend their first
  month guessing is exactly who this is for.
- **Subscribe to the [RSS feed]({{ '/feed.xml' | relative_url }}).** It is a simple way to
  follow new guides and journal posts, and it does not track you.
- **Join the free [newsletter]({{ '/newsletter/' | relative_url }}).** Optional, double
  opt-in and one click to leave; it never tracks you.
- **Send a correction.** Accuracy is the whole product. A precise correction helps more
  than a tip.
- **Link to a guide** from a forum, Discord or group where the question keeps coming up.

## What a tip would cover

<ul class="plain-list">
  {%- for use in site.data.support.uses %}
  <li><strong>{{ use.title }}.</strong> {{ use.body }}</li>
  {%- endfor %}
</ul>

This is not a charity and not a full-time income. Any support covers costs first, then buys
research time for harder guides.

{% include testimonial.html %}

## A note on what I will not take

No payment for coverage, placement, reviews or links. No affiliate deals. No sponsored
posts. If that ever changes, it will be disclosed on the page where it appears. The plan is
that it does not change.

<p class="callout"><strong>18+ only.</strong> Any future tips would be voluntary gifts for
free educational content. Nothing here is a service, subscription or investment, and nothing
buys influence over what gets written.</p>
