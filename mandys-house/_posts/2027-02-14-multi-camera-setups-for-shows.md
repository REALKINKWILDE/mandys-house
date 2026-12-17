---
title: "Multi-camera setups for shows"
date: 2027-02-14
updated: 2027-02-14
category: "Tech & Production"
category_slug: tech-and-production
day: 166
description: "A second camera changes what a show can be, not only how it looks. It also doubles the number of things that can fail, so plan it carefully."
reading_time: 3
layout: post
---
A second camera is one of the few upgrades that changes what a show can be rather than how it looks. It also doubles the number of things that can fail, so it is worth adding on purpose.

## What a second camera gives you

- 2 framings. A close angle for conversation and a wide angle for movement.
- 2 spaces. A bed and a desk, or a chair and the floor.
- Variety without moving. You can change the shot without changing your position.
- A cut that marks a section. Switching camera is a natural signal that something new is starting.

That last one is underrated. A cut works like punctuation. The wide shot also lets you show a prop or a new outfit without moving the camera.

## What it costs

It costs money, for a second webcam or a phone used as a camera. It costs computer power, because 2 sources must both be encoded. It adds complexity, because 2 devices can fail separately. It also asks for 2 sets of lighting and framing, and one more thing to check before every stream.

Use 1 microphone only. Two microphones in one room create echo and phase problems that are much harder to fix than to avoid.

## The simplest version

Camera one is your webcam. Camera two is your phone on a mount, capturing a wide angle. OBS can take a phone feed over your local network, and that setup is cheap and effective. It also depends on a stable local connection, so it is a poor choice on weak Wi-Fi. If the budget is tight, a second hand webcam is a better buy than a new main camera. It adds a new angle rather than a slightly better version of the same one.

## Scenes and hotkeys

You already have scenes for your main camera. Add one scene for the wide camera, and keep your chat, break and closing scenes as they are.

Then bind a hotkey to each scene so you can switch without reaching for the mouse. A hotkey is the difference between a clean cut and a fumble.

If you use a phone as the second camera, add it as its own source rather than replacing the webcam source.

## Match the two cameras

Nothing makes a multi-camera stream look amateur faster than 2 cameras that disagree.

Set white balance by hand on both, in the same light. Match the perceived brightness. Use the same frame rate on both, such as 30 frames per second. If one camera leans warm, correct it in OBS so the cut does not flash.

Record a test, cut between the cameras, and watch for a jump.

## When a second camera is a mistake

Do not add one if your first camera is not good yet, because that is the thing to fix. Do not add one if your processor is already near its limit, because 2 sources will drop frames. Do not add one on an unstable connection, because 2 cameras tempt you to raise the bitrate. Do not add one if your show does not need it, since a seated conversation does not gain much from a second angle.

## Switching with care

Once you have 2 cameras, the temptation is to cut constantly. Resist it.

Cut at the start of a section rather than at random. Stay on one camera for a few minutes at a time. Use the wide shot when something is happening, not as decoration. Avoid cutting in the middle of a sentence if you can.

A calm cut is a production choice. A restless one is a distraction.

## Checklist

- [ ] Second camera justified by the show format.
- [ ] One microphone only.
- [ ] Both cameras set to the same frame rate.
- [ ] White balance and exposure matched.
- [ ] A scene per camera, with hotkeys bound.
- [ ] Processor headroom checked during a test.
- [ ] Cut test recorded and reviewed for jumps.
- [ ] Section boundaries planned.

## Sources

- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 17 December 2026).
- Stripchat Help Centre — [How can I get the best stream quality?](https://support.stripchat.com/hc/en-us/articles/5842626354449-How-can-I-get-the-best-stream-quality) (checked 17 December 2026).
