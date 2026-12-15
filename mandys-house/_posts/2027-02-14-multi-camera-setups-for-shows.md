---
title: "Multi-camera setups for shows"
date: 2027-02-14
updated: 2027-02-14
category: "Tech & Production"
category_slug: tech-and-production
day: 166
description: "A second camera changes what a show can be, not just how it looks. It also doubles the things that can fail. Worth doing on purpose."
reading_time: 3
layout: post
---
A second camera is one of the few upgrades that changes what a show can *be*, rather than how it
looks. It also doubles the number of things that can fail. Worth doing deliberately.

## What a second camera buys you

- **Two framings.** A close angle for conversation and a wide angle for movement.
- **Two spaces.** Bed and desk, chair and floor.
- **Variety without movement.** You can change the shot without changing your position.
- **A cut that marks a segment.** Switching camera is a natural "we are doing something else
  now" signal.

That last one is underrated. A cut is punctuation.

## What it costs

| Cost | Reality |
|---|---|
| Money | A second webcam, or a phone used as one |
| CPU | Two capture sources, both encoded |
| Complexity | Two devices that can fail independently |
| Audio | Still one microphone — do not run two |
| Framing | Two setups to light |

The audio point matters: **use one microphone.** Two microphones in one room produce echo and
phase problems that are far harder to fix than they are to avoid.

## The simplest version

**Camera one: your webcam.** Camera two: your phone, mounted, capturing a wide angle.

There are apps that turn a phone into a network camera, and OBS can ingest a phone feed over the
local network. This is cheap and effective, and it depends on a stable local connection — so it
is a bad idea on flaky Wi-Fi, which is exactly the connection you should not be streaming on
anyway.

## The scene structure

You already have scenes from Part 2. Add one:

- **Main** — close camera.
- **Wide** — second camera.
- **Chat** — close camera, smaller.
- **Break**, **Closing** — unchanged.

Then bind a hotkey to each so you can switch without moving the mouse. A hotkey is the difference
between a cut and a fumble.

## Matching the two cameras

Nothing makes a multi-camera stream look amateur faster than two cameras that disagree:

- **White balance.** Set both manually, in the same light.
- **Exposure.** Match perceived brightness.
- **Frame rate.** Both at 30fps.
- **Colour.** If one camera leans warm, correct it in OBS so the cut does not flash.

Test by cutting between them on a recording and watching for a jump.

## When a second camera is a mistake

- **Your first camera is not good yet.** Fix that.
- **Your CPU is already near capacity.** Two sources will drop frames.
- **Your connection is unstable.** Two cameras tempt you to raise bitrate.
- **The show does not need it.** If you are seated and talking for two hours, a second angle is a
  feature nobody asked for.

## The honest economics

A second camera costs money, CPU, and attention. The return is variety, and variety is worth
something — but it is worth less than audio (Part 1) and less than a stable connection (Part 6).

If you have budget and a working setup, add the camera. If you have neither, add neither.

## The switching habit

Once you have two cameras, the temptation is to cut constantly. Resist:

- **Cut at segment boundaries**, not randomly.
- **Stay on one camera for at least a few minutes.**
- **Use the wide shot when something is happening**, not as decoration.
- **Do not cut during a sentence** if you can help it.

A calm cut is a production choice. A fidgety one is a distraction.

## Checklist

- [ ] Second camera justified by the show format.
- [ ] One microphone only.
- [ ] Both cameras set to the same frame rate.
- [ ] White balance and exposure matched.
- [ ] A scene per camera, hotkeys bound.
- [ ] CPU headroom checked during a test.
- [ ] Cut test recorded and reviewed for jumps.
- [ ] Segment boundaries planned.

## Sources

- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 3 December 2026).
- Stripchat Help Centre — [How can I get the best stream quality?](https://support.stripchat.com/hc/en-us/articles/5842626354449-How-can-I-get-the-best-stream-quality) (checked 3 December 2026).
