---
title: "Overlays that don't clutter"
date: 2027-02-10
updated: 2027-02-10
category: "Tech & Production"
category_slug: tech-and-production
day: 162
description: "An overlay is anything drawn on top of your camera feed: a name, a schedule, a border, an alert box. Used well, it makes a stream feel intentional."
reading_time: 3
layout: post
---
An overlay is anything drawn on top of your camera feed: a name, a schedule, a border, an alert
box. Used well, it makes a stream feel intentional. Used badly, it makes the room look like a
spreadsheet with a person behind it.

## The test for any overlay

**Does it give the viewer something they need, or does it give you something to look at?**

That question removes about 80% of the overlays people add. A countdown to your next stream is
information. A decorative border is a preference. Six decorative borders are a problem.

## What actually earns its space

**Your name or handle.** Small, consistent, ideally matched to the visual identity you already
use. Useful for a screenshot that travels.

**One schedule line.** "Tue / Thu / Sat, 8pm UK" in the corner. This answers the most common
question before it is asked.

**One goal or status element**, if you run goals. Keep it to a single bar or counter.

**A break indicator** on the break scene, which Part 2 covers, and which has a rules dimension.

That is four. Most streams need two.

## Placement rules

- **Avoid the bottom edge.** Platform UI lives there: the chat input, controls, and the parts
  people actually use.
- **Avoid the top edge.** Notifications and headers sit there on many layouts.
- **Keep it inside a safe margin** on all four sides.
- **Do not cover your face.** Ever.
- **Put the important thing top-left or bottom-left**, where reading starts in most languages.

## Legibility rules

- **High contrast.** White text with a dark outline, or a solid bar behind.
- **One font**, the same one you use on thumbnails.
- **Large enough to read on a phone** at arm's length.
- **Six words maximum** per element.
- **No thin weights.** They disappear when the video is compressed — and your stream is
  compressed.

That last point catches people: text that looks crisp in OBS turns into grey mush after encoding.
Always judge overlays on the *stream*, not in the preview.

## The cost

Every source in your scene costs a little:

- **Browser sources** are the expensive ones — they render a web page inside OBS.
- **Image sources** are cheap.
- **Text sources** are cheap.
- **Animated overlays** are cheap in file size and expensive in attention.

If your CPU is already near capacity, overlays are the first thing to cut, not the last.

## A minimal, deliberate set

| Element | Size | Position | Why |
|---|---|---|---|
| Handle | Small | Top-left | Recognition |
| Schedule | Small | Bottom-left | Answers the common question |
| Goal bar | One line | Top-centre | Only if you run goals |
| Break text | Large | Centre | Only on the break scene |

Four elements, and one of them only appears when you are on a break.

## What to remove

- **Social handles for platforms you do not maintain.**
- **"18+" badges.** The platform already establishes that; yours is noise.
- **Follower counters.** They invite comparison and add nothing.
- **Scrolling text.** Unreadable and unread.
- **Animated mascots.** Charming for one stream; then it is just a thing moving.
- **Anything covering the chat area.**

## The consistency rule

Whatever you choose, keep it the same for at least a quarter. Overlays are recognition tools;
changing them weekly resets the recognition.

If you change one, change one. A full redesign is a new identity, and identities should not churn
monthly.

## The review

Once a quarter, hide every overlay and look at the plain feed.

- **What do you miss?** Keep that.
- **What do you not notice?** Remove it.

That is the whole audit. Three minutes.

## Checklist

- [ ] Every overlay answers a viewer need.
- [ ] Nothing covers the face or the platform UI.
- [ ] Text judged on the compressed stream, not the preview.
- [ ] One font, consistent with thumbnails.
- [ ] Six words maximum per element.
- [ ] Browser sources minimised.
- [ ] Removed anything that is decoration only.
- [ ] Quarterly hide-everything review scheduled.

## Sources

- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 3 December 2026).
- Stripchat Help Centre — [Stripchat hacks: camera & room](https://support.stripchat.com/hc/en-us/articles/15928396632465-Stripchat-hacks-camera-room) (checked 3 December 2026).
