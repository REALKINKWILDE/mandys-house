---
title: "Testing a new rig before going live"
date: 2027-02-19
updated: 2027-02-19
category: "Tech & Production"
category_slug: tech-and-production
day: 171
description: "A new camera, a new microphone, a new machine, a re-cabled desk — every change is a chance to discover a problem in front of an audience."
reading_time: 3
layout: post
---
A new camera, a new microphone, a new machine, a re-cabled desk — every change is a chance to
discover a problem in front of an audience. Twenty minutes of testing turns that into a
five-minute fix you do alone.

## The rule

**Never make the first stream on new gear a full stream.**

Do a short test, ideally when nobody is expecting you, and use it to find the things that are
wrong. There are always things that are wrong.

## The test, in order

**1. Record locally first.** OBS can record without streaming. That gives you your own footage to
review, with no audience and no bandwidth cost.

**2. Check the audio before the video.** It is the thing people forgive least, and the thing that
most often gets missed because the video looks fine.

**3. Switch through every scene.** Watch for resizing, cropping, and audio dropping on transition.

**4. Run the speed test.** Stripchat links regional WebRTC tests in its quality article.

**5. Do a short live broadcast.** Two minutes is enough to confirm the stream reaches viewers.

**6. Watch it back at the end** — not live. You will notice twice as much.

## What to look for in the recording

**Audio:**

- Is your voice clear and at a sensible level?
- Is there hiss when you are silent?
- Is there echo when you clap?
- Do alerts sit below your voice?
- Is the music below both?

**Video:**

- Is the exposure right for your face, not the wall?
- Is the white balance neutral?
- Does anything move when you move — auto exposure, auto focus?
- Is the framing right at the edges?
- Do overlays clear the platform UI?

**Performance:**

- Dropped frames in the OBS stats panel.
- CPU usage, if you have two cameras or browser sources.
- Any stutter on scene switches.

## The two-minute live test

- **Start the broadcast properly**, from the platform, not just OBS — the Help Centre is clear that
  starting OBS does not start your broadcast.
- **Say something, wait, and listen** for the echo you might not hear in headphones.
- **Check the chat is visible and updating.**
- **End the stream in the Broadcast Centre.** Closing the browser does not stop it.
- **Watch the recording** if the platform offers one, or your local copy.

## The failure you should expect

Something will not work. Usually one of these:

| Symptom | First thing to try |
|---|---|
| Black screen | Camera in use by another app |
| No audio | Wrong device in Settings → Audio |
| Audio but no video | Wrong Video Capture Device |
| Pixelation | Bitrate above connection capacity |
| Echo | Speakers instead of headphones |

Do not fix two of them at once, or you will not know which fix worked.

## The pre-stream window

On a normal night, do the short version:

- **Ten minutes before**, open OBS.
- **Check the Audio Mixer** for movement.
- **Check the camera** is the right device.
- **Look at the preview** for exposure and framing.
- **Confirm the internet** briefly if anything has felt slow.

Ten minutes, five checks, and most bad nights do not happen.

## What to write down

Keep a note of:

- **The settings that work** — resolution, bitrate, devices.
- **The date of the last change.**
- **What broke, and what fixed it.**

Three lines. After a year, that note is more useful than any guide, because it is about your
equipment rather than someone else's.

## Checklist

- [ ] Local test recording made.
- [ ] Audio checked before video.
- [ ] Every scene switched through.
- [ ] Speed test run.
- [ ] Two-minute live test completed.
- [ ] Recording reviewed afterwards.
- [ ] Broadcast ended in the Broadcast Centre.
- [ ] Settings and fixes written down.

## Sources

- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 3 December 2026).
- Stripchat Help Centre — [How to fix common streaming problems](https://support.stripchat.com/hc/en-us/articles/33833133754385-How-to-fix-common-streaming-problems) (checked 3 December 2026).
- Stripchat Help Centre — [Camera access denied error](https://support.stripchat.com/hc/en-us/articles/4410734263057-Camera-access-denied-error) (checked 3 December 2026).
