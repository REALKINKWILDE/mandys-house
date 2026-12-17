---
title: "Troubleshooting pixelation"
date: 2027-02-27
updated: 2027-02-27
category: "Tech & Production"
category_slug: tech-and-production
day: 179
description: "Blocky squares and smeared motion usually point to bandwidth, not the camera. Check upload speed, bitrate, resolution and CPU load in that order."
reading_time: 4
layout: post
---
Pixelation shows as blocks, smeared movement and a face that breaks up when you move. It is a data problem almost every time. A new camera often makes it worse, because a better camera captures more detail to send.

## What pixelation means

The encoder has a budget of data each second. When the scene needs more than the budget, it spends fewer bits on each part of the picture. Blocks appear.

Four causes cover almost every case:

1. A bitrate that is too low for the content and the resolution.
2. A connection that cannot carry the bitrate.
3. A CPU that cannot encode fast enough.
4. Packet loss, often on Wi-Fi.

## Check in this order

Change one thing at a time.

1. Run a speed test. Stripchat's mobile guide recommends at least 4 Mbps upload for 720p. For 1080p it recommends 4 Mbps upload and 7 Mbps download. It also gives targets for ping and jitter: under 200 ms and under 4 ms.
2. Check the connection type. Stripchat's webcam article says to use a cable, because Wi-Fi may not provide the stability streaming needs.
3. Check dropped frames in OBS. The stats panel shows them.
4. Lower the bitrate. If dropped frames and pixelation both improve, the connection was the limit.
5. Lower the resolution before the frame rate. 1080p at a low bitrate looks worse than 720p at the same bitrate.
6. Check CPU load. Software encoding at a high resolution on a weak machine produces blocks that look like a network fault.
7. Check the room. Wi-Fi interference, other devices and another person streaming all take bandwidth.

## What each change does

| Change | Effect |
| --- | --- |
| Lower bitrate | Fewer dropped frames, more blocks |
| Lower resolution | Fewer but larger blocks |
| Lower frame rate | Less movement to encode |
| Better connection | Fixes the cause |
| Hardware encoding | Frees the CPU |

Lowering the bitrate can make detail worse and stability better. That trade is usually right. Viewers forgive a soft image and do not forgive a frozen one.

If the stream is blocky only when you move, the bitrate is the first suspect. If it is blocky when you sit still, check the resolution and the CPU.

## What does not help

- A better camera. It captures more detail, which needs more bitrate.
- A higher resolution on the same connection.
- Compression settings you do not understand.
- Blaming the platform before you check your own side.

## The recording test

Record locally while you stream. Then compare.

- A clean recording and a blocky stream means the problem is bandwidth.
- A blocky recording means the problem is encoding or settings.

That one comparison separates the 2 causes, and few people try it.

## Mobile and OBS settings

On mobile, Stripchat's guide suggests staying near the router, closing background apps and restarting the stream after 1 to 2 hours. It also recommends keeping the battery above 50% and the broadcast page in the foreground.

In OBS, the setup guide recommends CBR, a keyframe interval of 2 seconds, the zerolatency tune and a bitrate inside the table for your resolution. It also suggests hardware encoding if the CPU struggles.

## Bitrate to try

Stripchat's OBS guide gives a starting range for each resolution. Treat it as a starting point, not a target.

- 320 × 240: 300 to 600 kbps.
- 640 × 480: 600 to 1000 kbps.
- 854 × 480: 800 to 1200 kbps.
- 1280 × 720: 1500 to 2500 kbps.
- 1920 × 1080: 3000 to 6000 kbps.

Start at the lower end for your resolution. If the picture blocks during movement, move up one step when the upload line allows it.

The guide also sets an audio bitrate of 128 kbps and lists 96 kbps in the table. Either is enough for speech. Speech needs less data than music, so an audio change rarely fixes a picture problem.

## Check the camera setting too

Stripchat's webcam article says a pixelated image or wrong aspect ratio can come from a different resolution in the capture software compared with the site. Set the same resolution in both places.

## Checklist

- [ ] Speed test run at the time I stream.
- [ ] Wired connection tested.
- [ ] Dropped frames checked in OBS.
- [ ] Bitrate lowered as a test.
- [ ] Resolution reduced before frame rate.
- [ ] CPU load checked.
- [ ] Local recording compared with the stream.
- [ ] Same resolution set on the camera and the site.
- [ ] CBR and a 2-second keyframe confirmed.

## Sources

- Stripchat Help Centre — [How can I get the best stream quality?](https://support.stripchat.com/hc/en-us/articles/5842626354449-How-can-I-get-the-best-stream-quality) (checked 17 December 2026).
- Stripchat Help Centre — [How to fix common streaming problems](https://support.stripchat.com/hc/en-us/articles/33833133754385-How-to-fix-common-streaming-problems) (checked 17 December 2026).
- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 17 December 2026).
- Stripchat Help Centre — [How to properly set up your mobile broadcasting](https://support.stripchat.com/hc/en-us/articles/33602991770129-How-to-properly-set-up-your-mobile-broadcasting) (checked 17 December 2026).
- Stripchat Help Centre — [How to fix webcam issues](https://support.stripchat.com/hc/en-us/articles/4410727684625-How-to-fix-webcam-issues) (checked 17 December 2026).
