---
title: "Troubleshooting pixelation"
date: 2027-02-27
updated: 2027-02-27
category: "Tech & Production"
category_slug: tech-and-production
day: 179
description: "Pixelation — blocky squares, smeared motion, a face that dissolves when you move — is a bandwidth symptom, almost always."
reading_time: 3
layout: post
---
Pixelation — blocky squares, smeared motion, a face that dissolves when you move — is a bandwidth
symptom, almost always. It is also the problem people most often try to fix by buying a camera,
which is like fixing a radio signal by buying a better speaker.

## What pixelation actually means

The encoder has a fixed budget of data per second. When the scene needs more than the budget — fast
motion, lots of detail, changing light — it spends less on each part of the picture. Blocks appear.

So the causes are always one of:

1. **Not enough bitrate** for the content and resolution.
2. **Not enough connection** to carry the bitrate.
3. **Not enough CPU** to encode properly.
4. **Packet loss**, usually on Wi-Fi.

## The diagnostic order

Work down this list, changing one thing at a time.

**1. Run a speed test.** Upload, at streaming time. Stripchat links regional WebRTC tests in its
quality article. If upload is unstable, nothing downstream will fix it.

**2. Check the connection type.** Wired? If not, that is the first suspect (Part 6).

**3. Check dropped frames.** OBS shows a stats panel. Dropped frames mean the connection cannot
carry what you are sending.

**4. Lower the bitrate.** If dropping frames and lowering bitrate fixes it, the connection was the
limit.

**5. Lower the resolution, not the frame rate first.** 1080p at low bitrate looks worse than 720p
at the same bitrate.

**6. Check CPU.** Software encoding at high resolution on a weak machine produces blockiness that
looks like bandwidth loss and is not.

**7. Check the room.** Wi-Fi interference, other devices, someone else streaming.

## The trade-offs, plainly

| Change | Effect on pixelation |
|---|---|
| Lower bitrate | Fewer dropped frames, more blocks |
| Lower resolution | Blocks get bigger but fewer |
| Lower frame rate | Less motion to encode |
| Better connection | Directly fixes the cause |
| Hardware encoding | Frees CPU, often smoother |

The counter-intuitive one: **lowering bitrate can make pixelation worse and stability better.**
You are trading detail for continuity. That is usually the right trade, because viewers forgive
softness and never forgive stutter.

## What does not help

- **A better camera.** It captures more detail, which costs more bitrate.
- **A bigger resolution.** Same problem.
- **More aggressive compression settings** you do not understand.
- **Blaming the platform.** Check your side first; the troubleshooting article starts there too.

## The mobile version

Pixelation on mobile has the same causes with different names:

- **Wi-Fi distance** from the router.
- **Mobile signal** and weather.
- **Battery and heat** causing throttling.
- **Background apps** competing.

The mobile guidance suggests staying near the router, closing background apps, monitoring battery,
and restarting the stream after an hour or two.

## The settings that reduce it

- **CBR**, so the encoder does not starve during motion.
- **2-second keyframe**, which the OBS article flags as important.
- **A bitrate inside the recommended band** for your resolution.
- **Hardware encoding** if your machine struggles.
- **zerolatency tune**, which the OBS article also flags.

## The test that settles it

Record locally while streaming. Then:

- **If the recording is clean and the stream is blocky**, the problem is bandwidth.
- **If the recording is also blocky**, the problem is encoding or settings.

That single comparison separates the two categories, and almost nobody does it.

## Checklist

- [ ] Speed test run at streaming time.
- [ ] Connection type checked.
- [ ] Dropped frames observed.
- [ ] Bitrate lowered to test.
- [ ] Resolution reduced before frame rate.
- [ ] CPU usage checked.
- [ ] Local recording compared with stream.
- [ ] CBR and 2-second keyframe confirmed.

## Sources

- Stripchat Help Centre — [How can I get the best stream quality?](https://support.stripchat.com/hc/en-us/articles/5842626354449-How-can-I-get-the-best-stream-quality) (checked 3 December 2026).
- Stripchat Help Centre — [How to fix common streaming problems](https://support.stripchat.com/hc/en-us/articles/33833133754385-How-to-fix-common-streaming-problems) (checked 3 December 2026).
- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 3 December 2026).
- Stripchat Help Centre — [How to properly set up your mobile broadcasting](https://support.stripchat.com/hc/en-us/articles/33602991770129-How-to-properly-set-up-your-mobile-broadcasting) (checked 3 December 2026).
