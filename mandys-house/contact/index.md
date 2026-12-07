---
layout: page
title: "Contact"
subtitle: "Corrections, questions, and things I got wrong."
description: "How to contact Mandy's House — corrections, guide requests and press."
permalink: /contact/
eyebrow: "Contact"
---
<!--
  OWNER NOTES (not rendered):
  • The email address is set in `_data/contact.yml`.
  • To enable the contact form, set `endpoint:` in _data/contact.yml to a form
    service URL (Formspree, Basin, Getform…). It posts as a normal HTML form,
    so it works without JavaScript.
-->
The fastest way to reach me is email. I read everything and I reply to most things,
usually within a few days.

<div class="contact-card">
  <p class="contact-card__label">Email</p>
  {% if site.data.contact.placeholder %}
  <p class="contact-card__address"><em>Address being set up</em></p>
  <p class="muted">The mailbox is not live yet. Corrections are still welcome once it is — the
  platform documentation remains the final word in the meantime.</p>
  {% else %}
  <p class="contact-card__address">
    <a href="mailto:{{ site.data.contact.email }}">{{ site.data.contact.email }}</a>
  </p>
  <button
    class="btn btn--ghost btn--sm"
    type="button"
    data-copy="{{ site.data.contact.email }}"
    aria-live="polite"
  >
    Copy address
  </button>
  {% endif %}
</div>

<div class="contact-card">
  <p class="contact-card__label">Elsewhere</p>
  <ul class="social" aria-label="Social channels">
    {%- for s in site.data.social %}
      <li>
        <a class="social__link" href="{{ s.url }}" rel="me noopener" target="_blank">
          <svg class="social__icon" aria-hidden="true" focusable="false">
            <use href="#i-{{ s.icon }}"></use>
          </svg>
          <span class="social__name">{{ s.name }}</span>
          <span class="sr-only">(opens in a new tab)</span>
        </a>
      </li>
    {%- endfor %}
  </ul>
</div>

## What to write about

- **A correction.** If a guide states something wrong about how Stripchat works, tell me
  and say where you saw it. Corrections get fixed at the source, not just annotated.
- **A question the guides don't answer.** If several people ask the same thing, it becomes
  an article.
- **Something that changed.** Features, fees, payout timing and rules shift. If a guide is
  out of date, that's useful to know — with the caveat that platform documentation is the
  final word, not me.
- **Press or collaboration.** Only if it's genuinely relevant to models' interests.

## What I can't help with

I can't help with account bans, verification disputes or payment problems — those need
Stripchat support directly, and I have no influence over them. I also can't give legal,
tax or medical advice; the guides point you at the right professionals instead.

{% include contact-form.html %}
