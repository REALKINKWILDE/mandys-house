---
day: 154
date: "2027-05-06"
updated: "2027-05-06"
category: "Tech & Production"
title: "Audio first: the mic upgrade that matters"
description: "If you can only improve one thing this month, improve the audio. Not the camera, not the lighting, not the backdrop."
status: "published"
---

# Audio first: the mic upgrade that matters

If you can only improve one thing this month, improve the audio. Not the camera, not the
lighting, not the backdrop. Audio is the sense people forgive least, and it is the cheapest of
the four to fix properly.

## Why audio beats video

- **Bad video is tolerable.** A soft image still reads as a person.
- **Bad audio is exhausting.** Crackle, echo and clipping make people leave without knowing why.
- **Audio carries personality.** Tone, laughter, timing — the things that make people stay.
- **Viewers often listen while doing something else.** If they cannot hear you, there is no
  stream.

A viewer will watch a slightly grainy 720p stream for an hour. Nobody listens to a hiss for ten
minutes.

## What the platform expects

Stripchat's OBS setup article is specific about audio:

- **Audio bitrate: 128 kbps.**
- The troubleshooting article adds **sample rate 48,000 Hz**, with CBR preferred.
- OBS captures desktop audio and your microphone by default; check the **Audio Mixer** for
  activity.
- If there is no movement, or the wrong device is captured, go to **Settings → Audio** and
  select the correct devices.

That last point is the single most common audio failure: the stream is running, the mixer is
flat, and the microphone was never selected.

## The order to fix things in

**1. Get the microphone close.** Distance matters more than quality. A cheap mic 15cm from your
mouth beats an expensive one across the room, because it picks up your voice instead of the
room.

**2. Kill the room noise.** A fan, a fridge, a neighbour. Turn it off or move it. Software noise
suppression helps and cannot perform miracles.

**3. Treat the echo.** A hard room with bare walls makes everything sound like a bathroom. Soft
furnishings, a curtain, a rug, a wardrobe behind you. (Part 16 of this month covers this
properly.)

**4. Then, and only then, buy a microphone.** A USB microphone on a stand is the standard first
purchase, and the Help Centre lists examples of recommended models — treat those as examples,
not requirements.

## The settings that matter

- **Gain**: raise until your normal speaking voice sits comfortably, then stop. If you have to
  shout to peak, the gain is wrong.
- **No clipping.** Peaks should not touch the top. Clipping cannot be fixed later.
- **No compression tricks.** OBS has filters; use noise suppression and a gentle limiter if you
  know what you are doing, and nothing else.
- **Monitor with headphones.** You cannot judge audio through laptop speakers, because they
  colour everything.

## The five-minute test

Before every stream:

- [ ] Audio Mixer shows movement when you speak.
- [ ] Recording a ten-second clip sounds like you, not like a room.
- [ ] No hiss when you are silent.
- [ ] No echo when you clap once.
- [ ] Music (if any) sits under your voice, not over it.

Ten seconds of recording catches more problems than any checklist.

## What not to spend money on

- **A condenser microphone in an untreated room.** It will hear the room better than it hears
  you.
- **A shock mount before you have a stand.** Fix the basic chain first.
- **An audio interface** before you have a reason for one.
- **A brand because someone on a forum insisted.** Your room is the variable.

## The honest hierarchy

| Fix | Cost | Effect |
|---|---|---|
| Move the mic closer | £0 | Largest |
| Soft furnishing | £0–20 | Large |
| USB mic on a stand | £40–100 | Moderate |
| Audio interface | £100+ | Small, for most |

Spend down that list, not up it.

## Checklist

- [ ] Correct microphone selected in OBS.
- [ ] Audio bitrate 128 kbps; sample rate 48 kHz.
- [ ] Mic within 15–20cm of your mouth.
- [ ] Background noise sources removed.
- [ ] Headphones used for monitoring.
- [ ] Ten-second test recording checked.
- [ ] Gain set with no clipping.

## Sources

- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 3 December 2026).
- Stripchat Help Centre — [How to fix common streaming problems](https://support.stripchat.com/hc/en-us/articles/33833133754385-How-to-fix-common-streaming-problems) (checked 3 December 2026).
- Stripchat Help Centre — [How can I get the best stream quality?](https://support.stripchat.com/hc/en-us/articles/5842626354449-How-can-I-get-the-best-stream-quality) (checked 3 December 2026).
