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
Pixelation shows as blocks, smeared movement and a face that breaks up when you move. Pixelation is a data problem almost every time it appears. A new camera often makes the problem worse, because a better camera captures more detail to send. The wider fault list is in [the streaming troubleshooting decision tree](/resources/stream-troubleshooting/).

## What pixelation means

The encoder has a budget of data for each second of video. When the scene needs more than the budget, the encoder spends fewer bits on each part of the picture, and blocks appear on the screen.

Four causes cover almost every case of pixelation.

1. A bitrate that is too low for the content and the resolution.
2. A connection that cannot carry the bitrate you set.
3. A CPU that cannot encode fast enough for the setting.
4. Packet loss, which is often on Wi-Fi.

## Check in this order

Change 1 thing at a time, and start with the connection.

1. Run a speed test, because Stripchat's mobile guide recommends at least 4 Mbps upload for 720p. For 1080p the guide recommends 4 Mbps upload and 7 Mbps download. The guide also gives targets of under 200 ms for ping and under 4 ms for jitter.
2. Check the connection type, because Stripchat's webcam article says to use a cable and Wi-Fi may not give the stability that streaming needs.
3. Check the dropped frames in OBS, because the statistics panel shows the dropped frames.
4. Lower the bitrate. If dropped frames and pixelation both improve, the connection was the limit.
5. Lower the resolution before the frame rate, because 1080p at a low bitrate looks worse than 720p at the same bitrate.
6. Check the CPU load, because software encoding at a high resolution on a weak machine produces blocks that look like a network fault.
7. Check the room, because Wi-Fi interference, other devices and another person streaming all take bandwidth.

## What each change does

| Change | Effect |
|---|---|
| Lower bitrate | Fewer dropped frames, more blocks |
| Lower resolution | Fewer but larger blocks |
| Lower frame rate | Less movement to encode |
| Better connection | Fixes the cause |
| Hardware encoding | Frees the CPU |

Lowering the bitrate can make detail worse and stability better, and that trade is usually the right trade. Viewers forgive a soft image and viewers do not forgive a frozen 1.

If the stream is blocky only when you move, the bitrate is the first suspect. If the stream is blocky when you sit still, check the resolution and the CPU load.

## What does not help a pixelated stream

- A better camera, because the camera captures more detail and the detail needs more bitrate.
- A higher resolution on the same connection and bitrate.
- Compression settings that you do not understand at all.
- Blaming the platform before you check your own side of the connection.

## The recording test

Record locally at the same time as you stream, then compare the 2 results.

- A clean recording with a blocky stream means the problem is bandwidth.
- A blocky recording means the problem is encoding or the settings in the software.

That 1 comparison separates the 2 main causes, and few people try the comparison at all.

## Mobile and OBS settings

On mobile, Stripchat's guide suggests staying near the router, closing background apps and restarting the stream after 1 to 2 hours. The guide also recommends keeping the battery above 50% and the broadcast page in the foreground.

In OBS, the setup guide recommends CBR, a keyframe interval of 2 seconds, the zerolatency tune and a bitrate inside the table for your resolution. The guide also suggests hardware encoding if the CPU struggles with the load.

## Bitrate to try

Stripchat's OBS guide gives a starting range for each resolution, and you can treat the range as a starting point and not a target.

- 320 × 240: 300 to 600 kbps at 24 to 30 fps.
- 640 × 480: 600 to 1,000 kbps.
- 854 × 480: 800 to 1,200 kbps.
- 1280 × 720: 1,500 to 2,500 kbps.
- 1920 × 1080: 3,000 to 6,000 kbps.

Start at the lower end for your resolution. If the picture blocks during movement, move up 1 step when the upload line allows the higher bitrate.

The guide also sets an audio bitrate of 128 kbps and lists 96 kbps in the table, and either value is enough for speech. Speech needs less data than music, so an audio change rarely fixes a picture problem.

## Check the camera setting too

Stripchat's webcam article says a pixelated image or a wrong aspect ratio can come from a different resolution in the capture software. The site and the capture software need the same resolution. Set the same resolution in both places, and check the camera setting before you change anything else.

## Checklist

- [ ] Speed test run at the time you stream.
- [ ] Wired connection tested instead of Wi-Fi.
- [ ] Dropped frames checked in the OBS panel.
- [ ] Bitrate lowered as a test, and the result noted.
- [ ] Resolution reduced before the frame rate.
- [ ] CPU load checked during a busy scene.
- [ ] Local recording compared with the stream recording.
- [ ] Same resolution set on the camera and on the site.
- [ ] CBR and a 2-second keyframe confirmed in OBS.

## Sources

- Stripchat Help Centre — [How can I get the best stream quality?](https://support.stripchat.com/hc/en-us/articles/5842626354449-How-can-I-get-the-best-stream-quality) (checked 17 December 2026).
- Stripchat Help Centre — [How to fix common streaming problems](https://support.stripchat.com/hc/en-us/articles/33833133754385-How-to-fix-common-streaming-problems) (checked 17 December 2026).
- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 17 December 2026).
- Stripchat Help Centre — [How to properly set up your mobile broadcasting](https://support.stripchat.com/hc/en-us/articles/33602991770129-How-to-properly-set-up-your-mobile-broadcasting) (checked 17 December 2026).
- Stripchat Help Centre — [How to fix webcam issues](https://support.stripchat.com/hc/en-us/articles/4410727684625-How-to-fix-webcam-issues) (checked 17 December 2026).
