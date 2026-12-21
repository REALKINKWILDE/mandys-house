---
title: "OBS scenes every model should build"
date: 2027-02-03
updated: 2027-02-03
category: "Tech & Production"
category_slug: tech-and-production
day: 155
description: "A scene is a saved layout of your stream. Five simple scenes cover almost every show, and each one takes about 4 minutes to build."
reading_time: 4
layout: post
---
A scene is a saved arrangement of sources in OBS, and a scene can hold your camera, an overlay or a break screen. With 1 click you can change the whole layout without rebuilding anything during a show. The full stream setup is in [Stream setup: light, camera angle and sound](/guides/intermediate/stream-production/).

## The setup facts from the OBS guide

Stripchat's OBS guide gives these steps for a connection.

- Log in to your model account and start a broadcast on the site, so the page shows your settings.
- Below the broadcast window, click "Switch to External Broadcast Software" and read the recommended settings.
- In OBS, open Settings, then Stream. Choose Stripchat as the service, and paste the RTMP URL from your broadcast page as the server. Paste your broadcast token as the stream key, and keep the key private.
- Starting OBS does not start your broadcast, because you must also start the broadcast on Stripchat.
- Closing your browser does not stop the broadcast, because you end the stream in the Broadcast Centre.

The last 2 points of that list catch people every week of the year.

## Five scenes that cover almost every show

1. Main. A full-frame camera with little overlay, because most of the stream happens here.
2. Wide. The camera pulled back so the room is visible, which is useful for costume changes and props.
3. Chat focus. A smaller camera and a larger chat or overlay, for questions and reading.
4. Break. A static screen that says "break" in plain words on the screen.
5. Closing. A static screen with your schedule and where to find you.

## The break scene and the platform rules

The break scene has a policy side that you must know before you build one. Stripchat's Community Guidelines list the use of pre-recorded content in broadcasts as dishonest behaviour. The same page says that BRB screens and intro loops are fine, as long as the screen is clearly not live. Passing pre-recorded footage off as a live show is a serious violation.

A break scene has to make it obvious that you are not live. A static screen that says "break" in words does that, and the guidelines allow an intro loop when the loop is clearly not live. An answer for the room is this: the screen says "break", it does not loop a performance as if the show were running, and you close the stream instead of leaving it up for hours while you are elsewhere.

If the screen could make a viewer think you are there, the screen is not a break screen.

## Build a scene in about 4 minutes

Duplicate the Main scene and then rename the copy, so the original stays safe. Change 1 thing in the copy, such as hiding the camera or adding a text source. Right-click the new source and choose the Fit to Screen option, so nothing spills outside the frame.

Duplication is the trick, because 5 scenes built from scratch look like 5 different streams. A duplicated scene keeps the same position, the same size and the same audio settings without extra work.

## Sources to add to a scene once

Add your main camera as a Video Capture Device source. Add a microphone as Audio Input Capture if OBS does not find the microphone by itself. An Image source can hold a logo, and a Text source can hold your schedule or "back in 5 minutes". Add a Browser source only if you need a particular widget, because a browser source costs processor time.

Keep the list short, because every source you add is something else that can fail during a live show.

## Transitions between the 5 scenes

A 1-second fade between 2 scenes is enough for a live show. A long transition feels like a novelty on night 1, and by night 3 the same transition is an annoyance. Avoid stinger videos with loud audio.

## Test the scenes before you trust them

Switch through all 5 scenes while recording a local test file. Check that the audio does not drop when you switch, and check that nothing is cropped at the edges. Check also that the break scene reads as a break at a glance.

## What not to build in OBS

- A scene for every outfit, because you will never use 8 of them in a month.
- A scene with 6 browser sources, because the sources cost processor time and give no gain.
- Anything that pretends to be live when the picture is not live.

## Checklist

- [ ] Stream key and RTMP URL copied from the broadcast page.
- [ ] Stream key kept private and never shown on the screen.
- [ ] Five scenes built by duplicating the Main scene.
- [ ] Break scene clearly labelled with the word "break" in it.
- [ ] Closing scene shows the schedule and the next date.
- [ ] All 5 scenes tested with a local recording first.
- [ ] Broadcast started on Stripchat and ended in the Broadcast Centre.

## Sources

- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 17 December 2026).
- Stripchat Help Centre — [Stripchat Community Guidelines](https://support.stripchat.com/hc/en-us/articles/4410728017553-Stripchat-Community-Guidelines) (checked 17 December 2026).
- Stripchat Help Centre — [How to go live on Stripchat: start your stream and broadcast](https://support.stripchat.com/hc/en-us/articles/4410740328593-How-to-go-live-on-Stripchat-start-your-stream-and-broadcast) (checked 17 December 2026).
