---
title: "Testing a new rig before going live"
date: 2027-02-19
updated: 2027-02-19
category: "Tech & Production"
category_slug: tech-and-production
day: 171
description: "A new camera, microphone or desk layout brings at least one fault. A short recording and one small broadcast find it before an audience does."
reading_time: 4
layout: post
---
A new camera, a new microphone or a moved desk brings at least one fault. Test the rig alone first, so a viewer does not find the fault for you.

## Record first, broadcast later

OBS records without streaming. Record 2 minutes of your normal show and watch it back. Check the sound before the picture, because sound is what viewers forgive least.

## The test, in order

1. Record locally with OBS, not to the site.
2. Listen to the audio. Check your voice, hiss, echo and alerts.
3. Switch through every scene. Watch for resizing, cropping and audio drops.
4. Run the speed test. Stripchat's mobile guide recommends at least 4 Mbps upload for 720p.
5. Start a 2-minute live broadcast.
6. Watch the recording afterwards, not during the show.

## What to look for in the recording

Audio:

- Is your voice clear and at a sensible level?
- Do you hear hiss when you stop talking?
- Do alert sounds sit below your voice?
- Is the music below both?

Video:

- Is your face exposed correctly, not the wall?
- Is the white balance neutral?
- Does exposure or focus move when you move?
- Is the framing right at the edges?
- Do your overlays cover any platform controls?

Performance:

- Dropped frames in the OBS stats panel.
- CPU use, if you have 2 cameras or browser sources.
- Stutter when you switch scenes.

## Why audio comes first

Viewers can watch a soft picture. They cannot follow a show they cannot hear. A new microphone, a new desk or a new room changes the sound more often than the picture, so the audio check catches most faults.

Play the recording on speakers as well as headphones. Speakers show echo that headphones hide, and you will hear the level of your voice the way a viewer hears it.

## The short live test

Stripchat's OBS guide says you must start the broadcast on Stripchat after you start streaming in OBS. Starting OBS alone does not begin the stream.

- Start the broadcast on Stripchat.
- Say something and listen for echo.
- Check that chat is visible and moving.
- End the stream in the Broadcast Center. Closing the browser does not stop it.
- Watch your local recording, or the platform recording if one was made.

## Common faults

| Symptom | First thing to check |
| --- | --- |
| Black screen | Another application is using the camera |
| No audio | Wrong device in Settings → Audio |
| Audio but no video | Wrong Video Capture Device |
| Pixelation | Bitrate above what the connection can carry |
| Echo | Speakers instead of headphones |

Change one thing at a time. Two changes at once hide the cause.

## The 10-minute check before a normal stream

- Open OBS.
- Check the Audio Mixer for movement.
- Check that the camera device is correct.
- Look at exposure and framing in the preview.
- Run a speed test if the connection has felt slow.

## Write down what works

Keep 3 lines:

- The settings that work: resolution, bitrate and devices.
- The date of the last change.
- What broke and what fixed it.

Keep the note on your phone as well as on the computer. You will want it when the computer is the thing that broke.

## If the test fails

Fix one fault, then run the test again. If the second run passes, you know the cause and you have a note for next time.

If the fault goes away on its own, write that down too. An intermittent fault is worth watching, because it will return when a cable moves or the computer gets warm.

## The same rule for a phone

No. A new phone, a new mount or a new app is a new rig. The same test works: record a short clip, check the sound, then run a short broadcast. The mobile guide adds a few checks for phone broadcasts: strong signal, battery above 50%, other apps closed, and the broadcast page in the foreground.

## Common mistakes

- Making the first stream on new gear a full show.
- Testing the video and skipping the audio.
- Fixing 2 faults at once.
- Trusting the preview instead of the recording. A recording shows echo and level changes that headphones hide.

## Checklist

- [ ] Local test recording made.
- [ ] Audio checked before video.
- [ ] Every scene switched through.
- [ ] Speed test run.
- [ ] 2-minute live test completed.
- [ ] Recording reviewed afterwards.
- [ ] Broadcast ended in the Broadcast Center.
- [ ] Settings and fixes written down.

## Sources

- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 17 December 2026).
- Stripchat Help Centre — [How to fix common streaming problems](https://support.stripchat.com/hc/en-us/articles/33833133754385-How-to-fix-common-streaming-problems) (checked 17 December 2026).
- Stripchat Help Centre — [Camera access denied error](https://support.stripchat.com/hc/en-us/articles/4410734263057-Camera-access-denied-error) (checked 17 December 2026).
- Stripchat Help Centre — [How to properly set up your mobile broadcasting](https://support.stripchat.com/hc/en-us/articles/33602991770129-How-to-properly-set-up-your-mobile-broadcasting) (checked 17 December 2026).
