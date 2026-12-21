---
layout: page
title: "Community spaces and rules"
subtitle: "Where to ask a question, and the rules that keep it safe."
description: "The Mandy's House Telegram channel and Reddit community: what they are for, the privacy and safety rules, and where to send corrections privately."
permalink: /community/
eyebrow: "Community"
next_steps:
  - label: "Editorial standards"
    url: "/editorial/"
    note: "How the guides are researched, labelled and funded."
  - label: "Contact"
    url: "/contact/"
    note: "Email and the contact form, for anything private."
---

Mandy's House has two public spaces where readers can ask questions and talk about the work.
They run alongside this site. They are not a crisis service, and they are not a support desk
for Stripchat or My.Club.

## The spaces {#spaces}

<ul class="social" aria-label="Community spaces">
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

**Telegram** is the public channel. New journal articles are posted there, and it is the
place for short questions about a guide.

**Reddit** is r/mandyshouse. It is for longer questions, corrections and discussion with other
readers.

Both spaces are public. A channel is a broadcast, not a private chat. A subreddit can be read
by anyone, forwarded and indexed by search engines. Treat every post as something that could
appear next to your stage name one day.

## What the spaces are for

- **Questions about a guide.** If a sentence is unclear, ask. A question that comes up often
  can become an article.
- **Sources that changed.** If a platform page has moved or a rule has changed, say which page
  and when you saw it. Corrections that need a fix belong by email or on the
  [contact page]({{ '/contact/' | relative_url }}), not in a public post.
- **What worked in your room.** Practical notes are welcome, as long as they contain no
  identifying details.
- **Pointing someone to a guide.** Share the link and the part that helped.

## Rules

These rules apply in both spaces. They exist because the people here are often using a stage
name to keep a real life separate. Reader quotes on the main site are shared with permission
and shown with only the first name, age and city each reader agreed to share.

1. **No identifying details.** Do not post legal names, addresses, towns, workplaces, phone
   numbers, payment handles or anything that links a stage name to a real person. That includes
   your own. Before you post a screenshot, check the usernames, browser tabs and notifications
   in it.
2. **No soliciting.** No advertising for studios, agencies, management, promotion services,
   paid reviews, content or other platforms. No recruiting. No asking readers to follow,
   subscribe or buy anything.
3. **No off-platform payments.** Never ask for or send money, tokens, gift cards, crypto or
   bank transfers for platform activity. Stripchat requires payment for platform activity in
   tokens. Anyone who asks for an off-platform payment is breaking the platform's rules.
4. **Respect boundaries.** No harassment, no pressure, no requests for explicit content or
   private photos, and no advice that pushes someone past a limit they have stated. No minors.
5. **Do not post a live incident in public.** If you are dealing with a leak, a threat, a
   stalker or a studio dispute, do not post the links, names or screenshots in a public space.
   Email us or use the contact form first.

<p class="callout"><strong>Public means public.</strong> Telegram channels and Reddit threads
can be read by anyone, forwarded, screenshotted and searched. If you would not want a viewer, a
studio or a family member to read it, do not post it.</p>

## If you need something private

Email [info@mandys.house](mailto:info@mandys.house) or use the
[contact page]({{ '/contact/' | relative_url }}). That is the route for corrections, questions
you do not want public, and anything involving identifying details.

- **Account, verification or payment problems:** contact Stripchat Support or My.Club Support.
  This site cannot access accounts or change platform decisions.
- **A leak, harassment or a threat:** the
  [staying safe guides]({{ '/guides/staying-safe/' | relative_url }}) set out what to capture
  and what to report, and the
  [takedown and leak response pack]({{ '/resources/takedown-and-leaks/' | relative_url }}) has
  a first-hour checklist. Do not pay anyone who offers to remove content.
- **Immediate danger:** contact your local emergency services. This site does not list
  helplines for every country, because services differ and change.

<p class="callout"><strong>18+ only.</strong> These spaces are for adults who do or are
considering this work. This site contains no explicit imagery, and neither space is a place to
share it.</p>
