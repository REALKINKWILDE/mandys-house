---
layout: page
title: "Privacy and data use"
subtitle: "What this site knows about you, which is almost nothing."
description: "Mandy’s House privacy policy: no cookies, no ad tracking, local theme storage, Umami analytics, the Web3Forms contact form and the Buttondown newsletter."
permalink: /privacy/
toc: true
eyebrow: "Legal"
next_steps:
  - label: "Terms & disclaimer"
    url: "/terms/"
    note: "Educational content only, and the limits of it."
  - label: "Accessibility"
    url: "/accessibility/"
    note: "How the site is built to be usable."
---
Short version: this site counts visits with an analytics tool that sets no cookies. It shows no ads and builds no cross-site profile.

## What I collect

**As you browse.** This site uses Umami Cloud to count visits and see which pages are
read. Umami Cloud is a hosted version of the open-source Umami analytics tool. The
script loads from `cloud.umami.is` and sends an event to `gateway.umami.is`. It records
the page you viewed, your rough country, browser and device type, and when a visit
starts and ends. No referrer is sent. The script runs only on the live production site.

Umami sets no cookies and writes nothing to your browser's local storage. It does not store visitor IP addresses in its analytics records, though its infrastructure may keep security logs like any web service. I see aggregate reports only; I cannot identify you from them. Umami's own privacy policy is at [umami.is/privacy](https://umami.is/privacy).

There is no advertising pixel, no social embed and no session recorder. There is one email signup, described under [Newsletter](#newsletter). If you send a message through the contact form, the form provider handles it as described under [Contact form](#contact-form).

## Cookies

This site sets no cookies. Umami uses no cookies.

## Local storage

A few small things are stored in your browser so the site can remember choices you made.
None of them leaves your device, none is readable by other sites, and clearing this site's
data in your browser removes all of them.

- `mh-theme` — if you use the light/dark toggle, your choice.
- `mh-progress:v1` — which guides you have marked as read and the last one you finished, so
  the guide sidebar, the level hubs and the home page can show where you left off. It holds
  the guide's address and the date, nothing else.
- `mh-checklist:v1` — the boxes you have ticked in the first-week checklist, the 30-day plan
  and a guide's own checklist, keyed by page address and box number.

There is no account and nothing is sent anywhere: these values never reach me or any
server. If you never tick a box, mark a guide as read or touch the toggle, nothing is
stored. "Reset" controls on the checklists and in the guide sidebar clear the relevant
store whenever you want.

## Offline copy

The site saves a set of guides, reference pages and recent journal articles in your
browser's cache, so they open without a connection. That copy stays on your device, is
never sent to me, and is removed when you clear this site's data.

## Server logs

The site is served by GitHub Pages. GitHub may keep standard server logs (IP address,
requested page, user agent) for security and abuse prevention, as described in GitHub's
own privacy statement. That data is not available to me and I do not process it.

## Newsletter

The newsletter is free and optional. If you subscribe, Buttondown stores your email address
and the subscription record it needs to send the email. I use it only to send the
newsletter; I do not add you to any other list or share your address. Every email has a
one-click unsubscribe link. Buttondown uses double opt-in, so your subscription starts only
after you confirm the address by email. The site turns off open and click tracking. See
[Buttondown's privacy policy](https://buttondown.com/legal/privacy) for how it handles data.

## Email

If you email me, I have your email address and whatever you choose to write. I use it to
reply, and nothing else. I do not add addresses to the mailing list automatically, and I
do not share them. I delete correspondence that no longer needs to be kept.

Please do not send identifying details you would not want stored, particularly anything that
links your work identity to your legal name.

## Reader quotes

Reader quotes on this site are published with the reader's permission, using the first
name, age and city they agreed to share. If a reader wants a quote changed or removed, they
can email me and I will do that.

{% if site.data.contact.endpoint and site.data.contact.endpoint != '' %}

## Contact form

The contact form is processed by Web3Forms, a third-party form service that accepts the
submission and forwards it to my inbox. Web3Forms receives your name, email address,
message, topic, IP address and browser details so it can deliver and filter the message.
Its own privacy policy is at [web3forms.com/privacy](https://web3forms.com/privacy).

Web3Forms stores submissions on AWS for its configured retention period, up to three years
by default. I use your details only to reply, and I never add them to a mailing list. I keep
the message until our conversation is resolved, and I delete correspondence that no longer
needs to be kept.

{% endif %}

## Outbound links

This site links to official Stripchat and My.Club pages, and to the privacy policies of the
services named on this page. If a tip jar opens, the support page will link to payment
providers. Once you follow a link, that provider's privacy policy applies, not mine. Outbound
links send no referrer, so the destination does not learn which page you came from. I do not embed third-party widgets or load external fonts. The only third-party script is the Umami
analytics script described above.

## Children

This site is written for adults and is not intended for anyone under 18. It contains no
explicit imagery, but the subject matter is adult.

## Your rights

If you email me, use the contact form, subscribe to the newsletter or agree to a reader
quote, I hold the details you gave. Ask and I will delete our correspondence, remove
your newsletter address, and change or remove your reader quote. I can also request
deletion of any contact-form submission held by Web3Forms. The analytics I see are
aggregate.

## Changes

If this policy changes, for example if I change the analytics provider or add another
tool, I will update it here with a date. I will describe the change in plain language,
not legal paragraphs.

<p class="muted">Last updated: 18 December 2026.</p>
