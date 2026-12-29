---
layout: page
title: "Accessibility statement"
subtitle: "How accessible this site is, how it was tested, and what I know is still missing."
description: "Accessibility statement for Mandy’s House: WCAG 2.2 targets, testing method, known gaps, and how to report an accessibility problem."
permalink: /accessibility/
toc: true
eyebrow: "Legal"
next_steps:
  - label: "Contact"
    url: "/contact/"
    note: "Report an accessibility problem."
  - label: "Editorial standards"
    url: "/editorial/"
    note: "How the site is made and maintained."
---
Mandy’s House is committed to making this site usable by everyone who needs it. That includes
people who use screen readers, magnification, keyboard-only navigation, or a high-contrast or
dark display. The advice here is aimed at people who are already dealing with enough friction;
the site should not add to it.

This statement applies to **this website** — every guide, article, listing, the guidebook
and the offline copy. It was written by me (Stephen, KINKWILDE), who builds and maintains
the site.

## Compliance status

**This website is partially compliant with the Web Content Accessibility Guidelines
(WCAG) version 2.2 Level AAA, due to the non-compliances listed below.** I believe it
meets Level AA in full.

Where the two levels differ, the site targets AAA. Body text is designed for a 7:1
contrast ratio rather than 4.5:1, and touch targets are at least 44px. Every page works
without JavaScript. Automated checks confirm that on the pages tested. The gap between
that and a full AAA claim is set out under [Non-accessible content](#non-accessible-content).

## How accessible this website is {#how}

What is in place, and how it was verified:

- **No JavaScript required for reading.** Navigation links, the mobile menu, the FAQ
  accordions and every page of content stay reachable with scripting disabled. Search
  filtering needs JavaScript; the search page lists every page as a fallback. JavaScript adds
  the theme toggle, the header's hide-on-scroll and the service worker's background caching.
- **Keyboard only.** There is a skip link to the main content, focus is always visible, the
  mobile menu traps focus while open and releases it on Escape, and no component requires a
  pointer.
- **Text can be resized.** The site is built on relative units throughout; text and layout
  hold together at 400% zoom and reflow to a 320px viewport without horizontal scrolling.
- **Two themes.** A light and a dark theme, following the operating system by default, with
  a manual toggle that is remembered. Both were contrast-tested separately.
- **Reduced motion is honoured.** If your system asks for less animation, transitions and
  animated effects are switched off.
- **Forced colours work.** Under Windows High Contrast the site keeps its rules, borders and
  text instead of collapsing into flat blocks.
- **Every image has a description or is marked decorative.** Illustrative photographs in
  listings are marked decorative because the heading beside them carries the meaning. An
  article's lead photograph has alt text describing the picture.
- **Tables are labelled and scroll.** Each table sits in its own focusable region with a
  label, and header cells are marked as column or row headers.
- **Form controls are labelled.** The contact form uses real `<label>` elements, its hints
  are tied to the fields, and there is no CAPTCHA anywhere on the site.
- **It works offline.** After one visit, the guides, reference pages, topic hubs and a set of
  recent journal articles are saved for offline reading. Search and older articles need a
  connection.
- **Plain language.** Long guides are structured with a table of contents, numbered steps
  where there is an order, and short paragraphs rather than dense walls of text.

## Non-accessible content {#non-accessible-content}

The content and functions listed below are not fully accessible yet. I would rather name
them than claim a clean sheet.

### Testing gaps

- **No screen-reader testing with real users yet.** The site has been tested
  automatically with axe-core against WCAG 2.0, 2.1 and 2.2 at Levels A, AA and AAA, at
  both 1440px and 390px and in both themes. It has also been checked by hand for
  keyboard use and no-JavaScript behaviour. It has **not** yet been tested with NVDA,
  JAWS, VoiceOver or TalkBack, or with people who use them. Automated tools find a
  minority of real problems, so there may be issues I have not seen. The most likely
  places are the search filter's live status message and the header's mega menus.
- **No third-party audit.** Everything above is my own testing. It is not a certification.

### Content outside my control

- **Links to other sites.** Guides link only to official Stripchat and My.Club pages. Those
  pages are not mine to fix, and their wording can change after I check it.
- **The contact form hands off to a third party.** It posts to Web3Forms, which processes
  the submission before emailing it to me. The provider's own processing and error pages
  are outside my control; the [privacy policy]({{ '/privacy/' | relative_url }}#contact-form)
  describes what it receives.

### Nothing claimed under disproportionate burden

No part of this site is excluded on the grounds of disproportionate burden.

## Preparation of this statement

This statement was prepared on **4 December 2026**. It was last reviewed on **15 December
2026**, and corrections were applied on **17 and 18 December 2026**.

It was prepared by the site owner, not by a third party, using:

- **Automated testing** — axe-core run against WCAG 2.2 A, AA and AAA rules across the home
  page, the guide index, a guide, the guidebook, the journal, a topic listing, a roundup,
  the resources pages, the legal pages, search, the sitemap and the 404 page, at 1440px and
  390px, in light and dark mode.
- **Manual checks** — keyboard-only navigation, focus order, no-JavaScript behaviour at both
  widths, zoom to 400%, reflow at 320px, reduced motion, forced colours, and measured
  contrast on every text and background pair.
- **A build-time audit** on every deploy, which fails the build on broken links, duplicate
  IDs and unrendered template tags.

This statement will be reviewed at least once a year, and whenever the design, the
navigation or the content structure changes substantially.

## Feedback and contact information

If something on this site is inaccessible to you, I want to know. A specific page, what you
were trying to do, and the browser or assistive technology you were using is enough to start.

- The [contact page]({{ '/contact/' | relative_url }}) has the message form, email address
  and Telegram.
- Corrections and accessibility reports are read by me directly. I aim to reply within a
  few days, though I cannot promise a reply to every message.

If you tell me about a problem, I will confirm that I have received it. I will tell you what I
propose to do and when, and let you know when it is fixed.

## Enforcement

Mandy’s House is an independent educational site, not a public sector body, so the Public
Sector Bodies (Websites and Mobile Applications) (No. 2) Accessibility Regulations 2018 do
not apply to it. **This statement is published voluntarily** because it is the right way to
work, not because a regulator requires it.

That also means there is no enforcement body to escalate to. If you are unhappy with how
I respond, tell me. That is the whole of the available process, and I would rather hear
it than not.

<p class="callout"><strong>Found a barrier?</strong> Report it through the
<a href="{{ '/contact/' | relative_url }}">contact page</a>. Accessibility problems get
fixed at the source, like any other correction.</p>
