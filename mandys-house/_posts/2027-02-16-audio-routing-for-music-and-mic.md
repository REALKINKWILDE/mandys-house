---
title: "Audio routing for music and mic"
date: 2027-02-16
updated: 2027-02-16
category: "Tech & Production"
category_slug: tech-and-production
day: 168
description: "Your voice and the rest of the sound need separate channels. With the routing right, the room sounds like a place instead of an echo."
reading_time: 4
layout: post
---
A stream has 2 sound sources, and 1 source is your voice while the other is everything else. The other sounds include music, alerts and any video you play, and the 2 sources need different treatment. With correct routing the room sounds like a place, and with poor routing every alert echoes while the music buries your voice.

## The 2 channels in OBS

Stripchat's OBS guide describes the default behaviour of the software. OBS captures desktop audio and the microphone, so check the Audio Mixer for activity. If the wrong device is captured, go to Settings, then Audio, and select the right device.

The microphone channel carries your voice and nothing else. The desktop audio channel carries everything the computer plays, including music, alerts and video.

Keep the 2 channels separate, because if you mix them into 1 track you cannot fix 1 without changing the other.

## The 3 rules for a mix

Voice sits above everything, and if you cannot be heard over the music the music is too loud. The fix is not a slightly lower music level, because the music needs to sit clearly below the voice. The wider sound setup is in [Stream setup: light, camera angle and sound](/guides/intermediate/stream-production/).

Alerts sit below your voice. Alerts travel on the desktop audio channel, so the level of the whole channel matters for every alert.

Nothing echoes. If the microphone can hear your speakers, every sound plays twice, and headphones solve that completely. Headphones are not optional when you run music and alerts.

## Ducking in simple terms

Ducking means lowering the music while you speak. Some software does the lowering automatically, and OBS can do the same job with a compressor filter linked to the microphone.

For most streams, a simpler approach works better than automatic ducking. Set the music low enough that you never need ducking, because a music bed at a level you can forget is the right level.

## Music and the rights question

Commercial music in a stream is a licensing question. Commercial music can lead to muted or removed recordings on other sites, and the same music can create a problem when you make clips later.

Stripchat's background content rules say that uploaded photos and videos must not contain copyrighted content with watermarks. Copyright rules also vary by country, so we recommend music that you have the right to use. Royalty-free libraries cost little, and a quiet room needs no music at all. Silence also makes conversation easier to hear.

If you are unsure about a track, assume that popular music is not safe to reuse in content you publish.

## The monitoring trap

If you monitor through speakers, the microphone hears the speakers and every sound is doubled. The delay between the 2 copies makes the room sound like a tunnel, and turning the microphone down fixes the echo but loses your voice.

Use headphones instead. A wired pair is simpler than a wireless pair, because wireless audio adds delay that makes monitoring confusing, and cheap earbuds are enough.

## Recording the tracks separately

If you publish clips, record with separate audio tracks so you can remove the music later without losing your voice. OBS supports more than 1 track, and learning the setting once makes every future clip easier to edit. Name the tracks so you can find your voice track quickly when you edit.

## What not to do with audio routing

- Play music and alerts at full volume on the same output.
- Fill silence with music at a volume that forces you to shout.
- Run a playlist that you have not checked for adverts or sudden loud tracks.
- Assume that nobody will notice the rights question about a track.

Routing is dull work, and routing is the difference between a room that sounds professional and a room that echoes. The work takes 10 minutes to set and about 30 seconds to check. It needs 2 channels, 1 rule each, headphones, and music you have the right to use.

## Checklist

- [ ] Microphone and desktop audio on separate channels.
- [ ] Correct devices selected in Settings, then Audio.
- [ ] Music below voice, and alerts below the music.
- [ ] Headphones in use instead of speakers.
- [ ] Royalty-free or licensed music only, with no watermarks.
- [ ] Playlist checked for adverts and volume spikes.
- [ ] Separate tracks considered for future clips.
- [ ] Thirty-second audio check before each stream.

## Sources

- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 17 December 2026).
- Stripchat Help Centre — [How to fix common streaming problems](https://support.stripchat.com/hc/en-us/articles/33833133754385-How-to-fix-common-streaming-problems) (checked 17 December 2026).
- Stripchat Help Centre — [Background content guidelines](https://support.stripchat.com/hc/en-us/articles/4410734150417-Background-content-guidelines) (checked 17 December 2026).
