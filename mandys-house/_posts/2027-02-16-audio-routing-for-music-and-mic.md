---
title: "Audio routing for music and mic"
date: 2027-02-16
updated: 2027-02-16
category: "Tech & Production"
category_slug: tech-and-production
day: 168
description: "Your voice and the rest of the sound need separate channels. With the routing right, the room sounds like a place instead of an echo."
reading_time: 3
layout: post
---
A stream has 2 sound sources. One is your voice, and the other is everything else, such as music, alerts and video. They need different treatment. With correct routing the room sounds like a place, and with poor routing every alert echoes while the music buries your voice.

## The 2 channels

Stripchat's OBS guide describes the default. OBS captures desktop audio and the microphone. Check the Audio Mixer for activity, and if the wrong device is captured, go to Settings, then Audio, and select the right one.

The microphone channel carries your voice and nothing else. The desktop audio channel carries everything the computer plays, including music, alerts and video.

Keep the 2 channels separate. If you mix them into one track, you cannot fix one without changing the other.

## The 3 rules

Voice sits above everything. If you cannot be heard over the music, the music is too loud, not slightly loud.

Alerts sit below your voice. Alerts travel on the desktop audio channel, so the level of the whole channel matters.

Nothing echoes. If the microphone can hear your speakers, every sound plays twice. Headphones solve that completely, and they are not optional if you run music and alerts.

## Ducking, simply

Ducking means lowering the music while you speak. Some software does it automatically, and OBS can do it with a compressor filter that is linked to the microphone.

For most streams, a simpler approach works better. Set the music low enough that you never need ducking. A music bed at a level you can forget is the right level.

## Music and rights

Commercial music in a stream is a licensing question. It can lead to muted or removed recordings on other sites, and it can create a problem when you make clips later.

Stripchat's background content rules say that uploaded photos and videos must not contain copyrighted content with watermarks. Copyright rules also vary by country, so we recommend music that you have the right to use. Royalty-free libraries cost little. A quiet room needs no music at all, and silence makes conversation easier to hear.

If you are unsure, assume that popular music is not safe to reuse in content you publish.

## The monitoring trap

If you monitor through speakers, the microphone hears them and every sound is doubled. The delay between the 2 copies makes the room sound like a tunnel. Turning the microphone down fixes the echo and loses your voice.

Use headphones. A wired pair is simpler, because wireless audio adds delay that makes monitoring confusing. Cheap earbuds are enough.

## Recording separately

If you publish clips, record with separate audio tracks so you can remove the music later without losing your voice. OBS supports more than one track, and learning the setting once makes every future clip easier. Name the tracks so you can find your voice track quickly when you edit.

## What not to do

- Play music and alerts at full volume on the same output.
- Fill silence with music at a volume that forces you to shout.
- Run a playlist you have not checked for adverts or sudden loud tracks.
- Assume nobody will notice the rights question.

Routing is dull, and it is the difference between a room that sounds professional and a room that echoes. It takes 10 minutes to set and about 30 seconds to check. Two channels, one rule each, headphones, and music you have the right to use.

## Checklist

- [ ] Microphone and desktop audio on separate channels.
- [ ] Correct devices selected in Settings, then Audio.
- [ ] Music below voice, and alerts below music.
- [ ] Headphones in use.
- [ ] Royalty-free or licensed music only.
- [ ] Playlist checked for adverts and volume spikes.
- [ ] Separate tracks considered for future clips.
- [ ] Thirty-second audio check before each stream.

## Sources

- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 17 December 2026).
- Stripchat Help Centre — [How to fix common streaming problems](https://support.stripchat.com/hc/en-us/articles/33833133754385-How-to-fix-common-streaming-problems) (checked 17 December 2026).
- Stripchat Help Centre — [Background content guidelines](https://support.stripchat.com/hc/en-us/articles/4410734150417-Background-content-guidelines) (checked 17 December 2026).
