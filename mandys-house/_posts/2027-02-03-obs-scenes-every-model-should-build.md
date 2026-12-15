---
title: "OBS scenes every model should build"
date: 2027-02-03
updated: 2027-02-03
category: "Tech & Production"
category_slug: tech-and-production
day: 155
description: "Scenes are OBS's way of switching between arrangements of sources — camera, overlays, a break screen — without rebuilding anything mid-stream."
reading_time: 3
layout: post
---
Scenes are OBS's way of switching between arrangements of sources — camera, overlays, a break
screen — without rebuilding anything mid-stream. Most people build one scene and never touch it
again. Five is better, and each takes about four minutes.

## First, the setup facts

From Stripchat's OBS guide:

- Log in, start your broadcast, then click **"Switch to External Broadcast Software"** below the
  broadcast window. Review the recommended settings in the dialog — you will need those values.
- In OBS: **Settings → Stream**, Service **Stripchat**, Server = the RTMP URL from your broadcast
  page, Stream Key = your broadcast token. **Keep that token private.**
- **Starting OBS does not start your broadcast.** You must also start it on Stripchat.
- **Closing your browser will not stop the broadcast.** End the stream in the Broadcast Centre.

That last pair catches people every week.

## The five scenes

**1. Main.** Full-frame camera, minimal overlay. This is where 90% of the stream happens.

**2. Wide.** Camera pulled back, with the room visible. Useful for costume changes, props, and
anything where the environment is the point.

**3. Chat focus.** Camera smaller, chat or an overlay larger. For Q&A segments and reading
sessions.

**4. Break.** A static screen that says what it is. No sound, or gentle music.

**5. Closing.** A static screen with your schedule and where to find you.

## The break scene, and the rule about it

This is the one with a compliance consequence.

Stripchat's Community Guidelines list **using pre-recorded content in broadcasts** as dishonest
and misleading, and note that **passing pre-recorded footage off as a live show is a serious
violation**.

They also note the exception: **BRB screens and intro loops are fine, as long as it is completely
clear they are not live.**

So your break scene should:

- **Say it is a break**, in words.
- **Be static** — not a loop of you performing.
- **Not run for hours** while you are elsewhere.

If it looks like you might be there, it is not a break screen. It is a misleading broadcast.

## Building a scene in four minutes

1. **Duplicate the Main scene** (right-click → Duplicate).
2. **Rename it.**
3. **Change one thing** — hide the camera, add a text source, resize.
4. **Right-click the source → Transform → Fit to screen** so it does not spill.

Duplication is the whole trick. Building from scratch each time produces five scenes that look
like five different streams.

## Sources worth adding once

- **Video Capture Device** — your camera.
- **Audio Input Capture** — your microphone, if it is not auto-detected.
- **Image** — a logo or a divider, used sparingly.
- **Text** — schedule, or "back in five".
- **Browser** — only if you have a specific widget; it costs CPU.

Keep the list short. Every source is something that can fail.

## Transitions

A one-second fade between scenes is enough. Long transitions are a novelty that becomes an
annoyance by night three. Avoid stinger videos with loud audio.

## The test before you trust it

- **Switch through all five scenes** while recording locally.
- **Check the audio does not drop** when you switch.
- **Check no source is cropped** at the edges.
- **Check the break scene reads as a break** at a glance.

Two minutes, once, saves a stream.

## What not to build

- **A scene per outfit.** You will never use eight.
- **A scene with six browser sources.** CPU cost for no benefit.
- **A scene you cannot explain in one sentence.** That is a sign it is doing too much.
- **Anything that pretends to be live when it is not.**

## Checklist

- [ ] Stream key and RTMP URL from the broadcast page.
- [ ] Token kept private.
- [ ] Broadcast started on Stripchat, not just OBS.
- [ ] Five scenes built, duplicated from Main.
- [ ] Break scene clearly labelled.
- [ ] Closing scene shows the schedule.
- [ ] All scenes tested with a local recording.
- [ ] Broadcast ended in the Broadcast Centre, not by closing the browser.

## Sources

- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 3 December 2026).
- Stripchat Help Centre — [Stripchat Community Guidelines](https://support.stripchat.com/hc/en-us/articles/4410728017553-Stripchat-Community-Guidelines) (checked 3 December 2026).
- Stripchat Help Centre — [How to go live on Stripchat: start your stream and broadcast](https://support.stripchat.com/hc/en-us/articles/4410740328593-How-to-go-live-on-Stripchat-start-your-stream-and-broadcast) (checked 3 December 2026).
