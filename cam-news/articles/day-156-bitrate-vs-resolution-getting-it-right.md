---
day: 156
date: "2027-05-08"
updated: "2027-05-08"
category: "Tech & Production"
title: "Bitrate vs resolution: getting it right"
description: "A bigger picture needs more data. If your connection cannot carry it, the stream drops frames. Here is how to choose a pair that works."
status: "published"
---

# Bitrate vs resolution: getting it right

Everyone wants 1080p, but few people check whether their connection can carry 1080p. Resolution and bitrate are 2 halves of the same choice. A bad pair is the most common reason a stream looks worse than it could.

## The short version of the 2 settings

Resolution is the size of the picture, and bitrate is the amount of data used each second to describe the picture. Too little bitrate for a resolution gives a mushy picture, while too much bitrate gives buffering and dropped frames.

## The OBS table from Stripchat

Stripchat's OBS setup guide lists a bitrate range for each resolution. For 320×240 the guide suggests 300 to 600 kbps, and for 640×480 the guide suggests 600 to 1,000 kbps. For 854×480 the range is 800 to 1,200 kbps, and for 1024×576 the range is 1,200 to 2,000 kbps. For 1280×720 the guide gives 1,500 to 2,500 kbps, and for 1920×1080 the guide gives 3,000 to 6,000 kbps. Every row uses 24 to 30 frames per second.

The guide's text gives an audio bitrate of 128 kbps, while the table in the same guide lists 96 kbps. Check the current page before you copy either value.

The same article gives advanced settings for OBS. The article asks for CBR as the rate control, a keyframe interval of 2 seconds, and a CPU preset of veryfast or faster. The article also lists the Main or High profile and zerolatency as the tune setting. It says to set B-frames to 0 with another encoder.

## Conflicting figures in the Help Centre

Stripchat's troubleshooting article gives slightly different advice from the setup guide. The troubleshooting article lists a maximum resolution of 1080p, a keyframe interval of 2 to 5 seconds, and a bitrate of up to 4 Mbps.

A large Help Centre can hold numbers written at different times by different people. Use the setup article as your starting point, then test your own stream before you trust a single number.

## Find your own limit in 5 steps

1. Run a speed test before you change anything, because Stripchat's article on [getting the best stream quality](https://support.stripchat.com/hc/en-us/articles/5842626354449-How-can-I-get-the-best-stream-quality) links to a speed test for models (checked 17 December 2026).
2. Choose the resolution you want, and not the largest resolution on the list.
3. Start in the middle of the range for that resolution, and not at the top of it.
4. Watch the OBS statistics panel for dropped frames while you stream for 10 minutes.
5. Ask a viewer whether the picture looks blocky or smooth, because a viewer's view is the only test that counts.

## Which trade to make

If you must choose 1 setting, keep the resolution and lower the bitrate. A slightly soft 720p picture reads better than a sharp 480p picture, and much better than a 1080p stream that stutters.

If movement matters, such as dancing or games, bitrate matters more than resolution. Fast movement at a low bitrate turns into blocks on the screen. If your show is mostly talking and reading, you can lower the bitrate without anyone noticing the change.

## What ruins quality on a normal night

- Wi-Fi, which is less stable than a cable in most homes.
- Other programs using the connection or the processor at the same time.
- A bitrate above your upload speed, which forces the stream to drop frames.
- Software encoding on a weak processor, when a hardware encoder is available in OBS.

## Settings that must not drift

Keep the keyframe interval at 2 seconds, because changing the interval affects playback for viewers. Use CBR so your bitrate is predictable from minute to minute, and choose 1 frame rate and stay there.

## A realistic summary of the choice

There is no best setting, because there is only the highest quality your connection can carry without dropping frames. That number changes with your internet provider, your home and the time of day. Find the number once, write the number down, and stop adjusting it every week. If frames still drop, work through our [stream troubleshooting decision tree](/resources/stream-troubleshooting/).

## Checklist

- [ ] Speed test run before any change to the settings.
- [ ] Resolution chosen on purpose for the connection.
- [ ] Bitrate inside the range for that resolution.
- [ ] CBR, 2-second keyframe and zerolatency set.
- [ ] Hardware encoding used if the processor allows it.
- [ ] Dropped frames checked during a 10-minute test stream.
- [ ] Settings written down for the next stream.
- [ ] Conflicting Help Centre figures checked on the current page.

## Sources

- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 17 December 2026).
- Stripchat Help Centre — [How to fix common streaming problems](https://support.stripchat.com/hc/en-us/articles/33833133754385-How-to-fix-common-streaming-problems) (checked 17 December 2026).
- Stripchat Help Centre — [Broadcast Resolution options](https://support.stripchat.com/hc/en-us/articles/4410740211729-Broadcast-Resolution-options) (checked 17 December 2026).
