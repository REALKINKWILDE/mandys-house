---
title: "Multi-camera setups for shows"
date: 2027-02-14
updated: 2027-02-14
category: "Tech & Production"
category_slug: tech-and-production
day: 166
description: "A second camera changes what a show can be, not only how it looks. It also doubles the number of things that can fail, so plan it carefully."
reading_time: 4
layout: post
---
A second camera is 1 of the few upgrades that changes what a show can be rather than how the show looks. A second camera also doubles the number of things that can fail, so it is worth adding on purpose. The single-camera setup that comes first is in [Stream setup: light, camera angle and sound](/guides/intermediate/stream-production/).

## What a second camera gives a show

- 2 framings: a close angle for conversation and a wide angle for movement.
- 2 spaces, such as a bed and a desk, or a chair and the floor.
- Variety without moving, because you can change the shot without changing your position.
- A cut that marks a section, because switching camera is a natural signal that something new is starting.

The last benefit is underrated. A cut works like punctuation, and the wide shot lets you show a prop or a new outfit without moving the camera.

## What a second camera costs

A second camera costs money for a second webcam or a phone used as a camera. A second camera costs computer power, because 2 sources must both be encoded at the same time. A second camera adds complexity, because 2 devices can fail separately. A second camera also asks for 2 sets of lighting and framing, and 1 more thing to check before every stream.

Use 1 microphone only. Two microphones in 1 room create echo and phase problems that are much harder to fix than to avoid.

## The simplest version

Camera 1 is your webcam, and camera 2 is your phone on a mount capturing a wide angle. OBS can take a phone feed over your local network, and that setup is cheap and effective. The setup also depends on a stable local connection, so the setup is a poor choice on weak Wi-Fi. If the budget is tight, a second hand webcam is a better buy than a new main camera. A second angle adds more than a slightly better version of the same angle.

## Scenes and hotkeys

You already have scenes for your main camera. Add 1 scene for the wide camera, and keep your chat, break and closing scenes as they are.

Then bind a hotkey to each scene, so you can switch scenes without reaching for the mouse. A hotkey is the difference between a clean cut and a fumble during a live show.

If you use a phone as the second camera, add the phone as its own source rather than replacing the webcam source.

## Match the 2 cameras to each other

Nothing makes a multi-camera stream look amateur faster than 2 cameras that disagree with each other.

Set white balance by hand on both cameras, in the same light. Match the perceived brightness, and use the same frame rate on both cameras, such as 30 frames per second. If 1 camera leans warm, correct the camera in OBS so the cut does not flash.

Record a test, cut between the cameras, and watch for a jump in colour or brightness.

## When a second camera is a mistake

Do not add a second camera if your first camera is not good yet, because the first camera is the thing to fix. Do not add a second camera if your processor is already near its limit, because 2 sources will drop frames. Do not add a second camera on an unstable connection, because 2 cameras tempt you to raise the bitrate. Do not add a second camera if your show does not need 1, since a seated conversation does not gain much from a second angle.

## Switching between cameras with care

Once you have 2 cameras, the temptation is to cut constantly, and you must resist the temptation.

Cut at the start of a section rather than at random. Stay on 1 camera for a few minutes at a time. Use the wide shot when something is happening and not as decoration. Avoid cutting in the middle of a sentence if you can avoid it.

A calm cut is a production choice, while a restless cut is a distraction.

## Checklist

- [ ] Second camera justified by the show format.
- [ ] One microphone only in the room.
- [ ] Both cameras set to the same frame rate.
- [ ] White balance and exposure matched by hand.
- [ ] A scene per camera, with hotkeys bound.
- [ ] Processor headroom checked during a test.
- [ ] Cut test recorded and reviewed for jumps.
- [ ] Section boundaries planned before the show.

## Sources

- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 17 December 2026).
- Stripchat Help Centre — [How can I get the best stream quality?](https://support.stripchat.com/hc/en-us/articles/5842626354449-How-can-I-get-the-best-stream-quality) (checked 17 December 2026).
