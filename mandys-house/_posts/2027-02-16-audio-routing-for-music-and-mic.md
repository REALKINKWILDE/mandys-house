---
title: "Audio routing for music and mic"
date: 2027-02-16
updated: 2027-02-16
category: "Tech & Production"
category_slug: tech-and-production
day: 168
description: "Two sound sources in one stream — your voice and everything else — and they need different treatment. Get the routing right and the room sounds like a place."
reading_time: 3
layout: post
---
Two sound sources in one stream — your voice and everything else — and they need different
treatment. Get the routing right and the room sounds like a place. Get it wrong and every tip
alert echoes while the music buries your voice.

## The two channels

Stripchat's OBS article describes the default: **OBS captures desktop audio and the microphone.**
Check the Audio Mixer for activity; if the wrong device is captured, go to **Settings → Audio**
and select the right one.

- **Microphone channel** — your voice, and only your voice.
- **Desktop audio channel** — everything else the computer plays: music, alerts, video.

Keep them separate. Mixing them into one track means you cannot fix one without the other.

## The three rules

**1. Voice sits above everything.** If you cannot be heard over the music, the music is too loud.
Not "slightly loud" — too loud.

**2. Alerts sit below voice.** Covered in Part 10, and it applies here too: desktop audio carries
the alerts, so the whole channel's level matters.

**3. Nothing echoes.** If the mic can hear the speakers, every sound plays twice. Headphones
solve this completely and are not optional if you are running music and alerts.

## Ducking, simply

"Ducking" means lowering the music when you speak. Some software does it automatically; OBS can do
it with a compressor filter sidechained to the mic.

For most streams, a simpler approach works better: **set the music low enough that you never need
to duck.** A bed of music at a level where you can forget it is there is the right level.

## Music, and the rights question

This is the part people skip, and it has consequences beyond the stream.

- **Commercial music in a stream** is a licensing problem. It can lead to muted or removed
  recordings on other platforms, and it is a risk when you clip highlights.
- **Your recordings** may include the music. If you later publish a clip, you may be publishing
  unlicensed audio.
- **Royalty-free libraries** exist and cost little. Use them if you want music without the
  question.
- **Silence is a valid choice.** Plenty of rooms have no music at all.

If you are unsure, assume that popular music is not safe to reuse in content you publish. The
platform's own rules on copyright and content apply to your uploads.

## The monitoring trap

If you monitor through speakers:

- **The mic hears the speakers**, so every sound is doubled.
- **The delay** between the two copies makes it sound like a tunnel.
- **Turning the mic down** fixes the echo and loses your voice.

Headphones. Wired, if you can. Bluetooth introduces latency that makes monitoring confusing.

## The settings to check before every stream

- [ ] Mic channel shows movement when you speak.
- [ ] Desktop audio shows movement when music plays.
- [ ] Neither channel clips.
- [ ] Music is audible but below voice.
- [ ] Alerts are audible but below music.
- [ ] Headphones connected.
- [ ] No echo when you clap.

Seven checks, thirty seconds.

## When to record separately

If you ever publish highlights, consider recording with **separate audio tracks** so you can drop
the music later without losing your voice. OBS supports multiple tracks; the detail is in its own
documentation, and it is worth learning once.

That single habit makes every future clip easier to publish.

## What not to do

- **Play music through the same output as alerts at full volume.** Two loud sources, one channel.
- **Use music to fill silence** at a volume that forces you to shout.
- **Run a playlist you have not checked** — adverts, sudden loud tracks, silence gaps.
- **Assume a platform will not notice.** It will.

## The honest summary

Routing is boring and it is the difference between "professional" and "why is there an echo".
Two channels, one rule each, headphones, and a music library you have the right to use.

## Checklist

- [ ] Mic and desktop audio on separate channels.
- [ ] Correct devices selected in Settings → Audio.
- [ ] Music below voice; alerts below music.
- [ ] Headphones in use.
- [ ] Royalty-free or licensed music only.
- [ ] Playlist checked for adverts and volume spikes.
- [ ] Separate tracks considered for future clips.
- [ ] Thirty-second pre-stream audio check.

## Sources

- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 3 December 2026).
- Stripchat Help Centre — [How to fix common streaming problems](https://support.stripchat.com/hc/en-us/articles/33833133754385-How-to-fix-common-streaming-problems) (checked 3 December 2026).
- Stripchat Help Centre — [Stripchat Community Guidelines](https://support.stripchat.com/hc/en-us/articles/4410728017553-Stripchat-Community-Guidelines) (checked 3 December 2026).
