---
title: "OBS scenes every model should build"
date: 2027-02-03
updated: 2027-02-03
category: "Tech & Production"
category_slug: tech-and-production
day: 155
description: "A scene is a saved layout of your stream. Five simple scenes cover almost every show, and each one takes about 4 minutes to build."
reading_time: 3
layout: post
---
A scene is a saved arrangement of sources. It can hold your camera, an overlay or a break screen. With one click you can change the whole layout without rebuilding anything during a show.

## The setup facts

Stripchat's OBS guide gives these steps.

- Log in to your model account and start a broadcast.
- Below the broadcast window, click "Switch to External Broadcast Software" and read the recommended settings.
- In OBS, open Settings, then Stream. Choose Stripchat as the service, paste the RTMP URL from your broadcast page as the server, and paste your broadcast token as the stream key.
- Keep the stream key private.
- Starting OBS does not start your broadcast. You must also start it on Stripchat.
- Closing your browser does not stop the broadcast. End the stream in the Broadcast Centre.

The last 2 points catch people every week.

## Five scenes

1. Main. Full-frame camera with little overlay. Most of the stream happens here.
2. Wide. The camera pulled back so the room is visible. Useful for costume changes and props.
3. Chat focus. A smaller camera and larger chat or overlay, for questions and reading.
4. Break. A static screen that says it is a break.
5. Closing. A static screen with your schedule and where to find you.

## The break scene and the rules

This scene has a policy side. Stripchat's Community Guidelines list the use of pre-recorded content in broadcasts as dishonest behaviour. The same page says that BRB screens and intro loops are fine, as long as it is completely clear that they are not live. Passing pre-recorded footage off as a live show is a serious violation.

So the break scene should say "break" in words. It should be static rather than a loop of you performing, and it should not run for hours while you are elsewhere.

If the screen could make a viewer think you are there, it is not a break screen.

## Build a scene in 4 minutes

Duplicate the Main scene, then rename it. Change one thing, such as hiding the camera or adding a text source. Right-click the new source, open Transform, and choose Fit to Screen so nothing spills outside the frame.

Duplication is the trick. Five scenes built from scratch look like 5 different streams.

## Sources worth adding once

Add your camera as a Video Capture Device. Add a microphone as Audio Input Capture if OBS does not find it. An Image source can hold a logo, and a Text source can hold your schedule or "back in 5 minutes". Add a Browser source only if you need a particular widget, because it costs processor time.

Keep the list short. Every source is something else that can fail.

## Transitions

A 1-second fade between scenes is enough. A long transition feels like a novelty on night one and an annoyance by night three. Avoid stinger videos with loud audio.

## Test before you trust it

Switch through all 5 scenes while recording locally. Check that the audio does not drop when you switch. Check that nothing is cropped at the edges, and that the break scene reads as a break at a glance.

## What not to build

- A scene for every outfit, since you will never use 8 of them.
- A scene with 6 browser sources, which costs processor time for no gain.
- A scene you cannot explain in one sentence.
- Anything that pretends to be live when it is not.

## Checklist

- [ ] Stream key and RTMP URL copied from the broadcast page.
- [ ] Stream key kept private.
- [ ] Broadcast started on Stripchat, not only in OBS.
- [ ] Five scenes built by duplicating Main.
- [ ] Break scene clearly labelled.
- [ ] Closing scene shows the schedule.
- [ ] All scenes tested with a local recording.
- [ ] Broadcast ended in the Broadcast Centre, not by closing the browser.

## Sources

- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 17 December 2026).
- Stripchat Help Centre — [Stripchat Community Guidelines](https://support.stripchat.com/hc/en-us/articles/4410728017553-Stripchat-Community-Guidelines) (checked 17 December 2026).
- Stripchat Help Centre — [How to go live on Stripchat: start your stream and broadcast](https://support.stripchat.com/hc/en-us/articles/4410740328593-How-to-go-live-on-Stripchat-start-your-stream-and-broadcast) (checked 17 December 2026).
