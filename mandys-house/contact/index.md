---
layout: page
title: "Contact Mandy’s House"
subtitle: "Corrections, questions, and things I got wrong."
description: "How to contact Mandy’s House: send a message through the form, email info@mandys.house, or find the house on Telegram and Reddit."
permalink: /contact/
eyebrow: "Contact"
next_steps:
  - label: "Corrections log"
    url: "/corrections/"
    note: "Every confirmed error, dated."
  - label: "Editorial standards"
    url: "/editorial/"
    note: "Who writes this and how it is checked."
  - label: "Ways to help"
    url: "/support/"
    note: "Free ways to support the site."
---
<!--
  OWNER NOTES (not rendered):
  • The email address is set in `_data/contact.yml`.
  • The contact form posts to Web3Forms via `_data/contact.yml`; it is a normal
    HTML POST, so it works without JavaScript and redirects to `/thanks/`.
-->
<p class="callout"><strong>If you are dealing with a leak, a threat or a stalker:</strong>
do not send identifying details by email. Start with the
<a href="{{ '/resources/takedown-and-leaks/' | relative_url }}">takedown and leak response
pack</a>. For a report, use Stripchat’s own routes: the
<a href="https://support.stripchat.com/hc/en-us/articles/32343916144529-How-can-I-report-users-and-models-for-violating-the-rules">report users and models article</a>
or the
<a href="https://support.stripchat.com/hc/en-us/articles/4410740283281-Someone-is-harassing-me-what-should-I-do">harassment article</a>.
If you are in immediate danger, call your local emergency number first. This site is
not a crisis service.</p>

The fastest way to reach me is email. I read every message, but I cannot promise a
reply to every one.

<div class="contact-card">
  <p class="contact-card__label">Email</p>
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

{% include contact-form.html %}

Corrections are read before general email. I log every confirmed error in the
[public corrections log]({{ '/corrections/' | relative_url }}).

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
[Stripchat support](https://support.stripchat.com/hc/en-us) directly, and I have no
influence over them. I also can't give legal, tax or medical advice; the guides point
you at the right professionals instead.
