---
layout: page
title: "Streaming troubleshooting decision tree"
subtitle: "Start with the symptom. Run the checks. Restart once, not five times."
description: "Stripchat streaming problems: a decision tree for no picture, black screen, no sound, echo, blur, stutter, OBS, mobile and restarts."
date: 2026-12-17
permalink: /resources/stream-troubleshooting/
eyebrow: "Reference"
wide: true
next_steps:
  - label: "Equipment and tech setup"
    url: "/guides/starter/equipment-tech-setup/"
    note: "Camera, microphone, light and connection before anything breaks."
  - label: "Stream production"
    url: "/guides/intermediate/stream-production/"
    note: "Framing, audio and reliability once the basics work."
  - label: "First-week checklist"
    url: "/resources/first-week/"
    note: "A printable pre-stream test and day-by-day list."
---

Find your symptom in the table, run the three checks, then act. Most streaming
problems are a browser permission, a wrong device selected, a second program holding
the camera, a resolution mismatch, or a connection that cannot carry the bitrate.

The platform steps below come from Stripchat's Help Centre, checked on 17 December
2026. Where a step is our advice, it says so.

## Start with the symptom

| Symptom | First three checks | Section |
| --- | --- | --- |
| No picture, or "Camera Access Denied" | Browser permission, other apps using the camera, cache | [No picture](#no-picture-or-camera-access-denied) |
| Black screen | Camera selected as the source, splitter device, browser permission | [Black or blank picture](#black-or-blank-picture) |
| Viewers see nothing, you see yourself | Splitter source, stop and restart once | [Black or blank picture](#black-or-blank-picture) |
| Viewers cannot hear you | Microphone mute, device selected, browser microphone permission | [No sound](#no-sound) |
| You hear an echo | Headphones, speakers, second device | [Echo](#echo) |
| Blurry or soft image | Camera settings changed too far, low light, selected resolution | [Blurry or pixelated](#blurry-or-pixelated) |
| Freezes, lags or stutters | Cable not Wi-Fi, CPU load, free VPN or proxy | [Lag, stutter and dropped connections](#lag-stutter-and-dropped-connections) |
| Mobile stream drops | Battery, signal, background apps, time streaming | [On a phone](#on-a-phone) |

## No picture or "Camera Access Denied"

Stripchat's camera article covers the error "Camera Access Denied" and a black screen
at the start of a broadcast. Work through the list in order:

1. Update your browser to the latest version.
2. Clear the cache and cookies.
3. Disconnect your camera from the computer and reconnect it.
4. Close any application that may be using the camera, including OBS or a splitter.
5. Restart the browser and restart the device.
6. Check the browser permission for camera and microphone. Allow the Stripchat site
   in your browser's content settings.

## Black or blank picture

Stripchat names two different faults here.

**Black camera feed.** No camera device is selected as a source in your splitter or
encoder. Make sure the device selected in the splitter is exactly the camera you
selected before starting the broadcast.

**Blank camera feed.** Your viewers cannot see your image at all. Stripchat's fix is
specific: stop broadcasting, wait 2 minutes, refresh the page, then start again. The
wait is part of the fix.

**If you stream through OBS**, check the Source list first: an OBS scene pointing at
the wrong camera shows black.

## No sound

Stripchat's sound article starts with the simplest check: make sure the sound button
is not muted. Then confirm four more things from the common streaming problems
article:

- The microphone is connected and powered on.
- The microphone is not muted, on the hardware switch or in software.
- The browser has permission to use the microphone.
- The microphone drivers are up to date.

**Our advice on system volume:** use your operating system's sound settings. On Windows,
use the sound icon in the system tray. On a Mac, open System Preferences, then Sound,
then Output Volume. On a phone, use the device volume controls.

**Our advice: test the path you will use.** Check that the correct microphone is selected
in the broadcast controls. Say "one, two, three" and watch the level
meter before you go live. A microphone that works in a voice call may not be the
device your browser selects for the stream.

## Echo

Echo is not covered in Stripchat's troubleshooting articles, so this section is our
advice. Your microphone is picking up sound from a speaker in the same room.

- **Wear headphones.** This removes the loop in one step.
- **Turn the speakers down** if headphones are not an option, and move the microphone
  away from them.
- **Check for a second device or tab.** A phone logged into your own room with sound
  on, or two tabs on the broadcast page, feed your microphone back to you.

## Blurry or pixelated

Stripchat gives two causes and two fixes.

- **Slow or blurry image** comes from the camera settings. Do not make drastic changes
  when you adjust them. Move one setting, look at the result, then decide.
- **Pixelated image or the wrong aspect ratio** comes from a mismatch. The resolution
  selected in your splitter differs from the resolution you stream at on Stripchat.
  Use the same resolution in both places.

In a browser broadcast, Stripchat offers three video resolutions: Widescreen at
864×480 and 30 frames per second, High at 640×480 and 30 frames per second, and Low at
320×240 and 30 frames per second. Pick one, and match it in the splitter if you use
one.

Low light looks like a blurry picture even when the camera is sharp. Add light on
your face before you change camera settings.

## Lag, stutter and dropped connections

Stripchat's webcam article lists these causes for lag:

- **Use a cable, not Wi-Fi.** Wi-Fi may not give the stability a stream needs.
- **Close programs and browser tabs you do not need.** An overloaded processor drops
  frames.
- **Clear the browser cache and cookies** weekly, as Stripchat suggests.
- **Do not use a free VPN, a proxy or ad-blocking software while streaming.** If you
  pay for a VPN, try changing the server location.
- **Update the browser** to the latest version.

Then check the connection itself. Stripchat's speed test is at
**speedtest.stripchat.com**. Stripchat advises at least **4 Mbps upload**. Slower
connections still work, but the model platform guide says stream quality will not be
optimal, and 4 Mbps will not be enough if you stream to another platform at the same
time. For mobile streaming, Stripchat recommends at least 4 Mbps upload and
download for 720p, and at least 7 Mbps download and 4 Mbps upload for 1080p. It also
gives target figures of ping under 200 ms and jitter under 4 ms. To separate a
browser problem from a connection problem, try a private window or a different
browser.

**Buffering with low latency on.** Low Latency mode reduces the delay to about 0.5
seconds. It is in the broadcasting window, marked with a lightning icon, or in the
settings menu. Stripchat notes that low latency can cause more playback buffering.
Turn it off if viewers report buffering.

## OBS settings

Stripchat's OBS article is the most detailed technical source. Its numbers are
recommendations for quality, not one mandatory setting. The stream key steps matter
most:

1. In OBS Studio, open Settings, then Stream.
2. Select Stripchat as the service.
3. Paste the RTMP URL from your Stripchat broadcast page as the server.
4. Paste your broadcast token, the green alphanumeric code, as the stream key. Keep it
   private.

The article's output table gives a bitrate range for each resolution, at 24–30 frames
per second:

| Resolution | Video bitrate | Audio bitrate |
| --- | --- | --- |
| 320×240 | 300–600 kbps | 96 kbps |
| 640×480 | 600–1000 kbps | 96 kbps |
| 854×480 | 800–1200 kbps | 96 kbps |
| 1024×576 | 1200–2000 kbps | 96 kbps |
| 1280×720 | 1500–2500 kbps | 96 kbps |
| 1920×1080 | 3000–6000 kbps | 96 kbps |

**Three places where the official articles disagree.** Check the current pages before
you copy a number.

- **Audio bitrate.** The OBS article's table says 96 kbps; its setup steps and the
  common streaming problems article say 128 kbps.
- **Keyframe interval and bitrate.** The OBS article says a 2-second keyframe interval
  and marks it important; the common problems article says 2–5 seconds. The OBS table
  allows up to 6000 kbps at 1080p; the common problems article caps bitrate at 4 Mbps.
  A 2-second interval and 3000–4000 kbps at 1080p sit inside both.
- **Resolution width.** The browser broadcast article lists Widescreen at 864×480. The
  OBS article's table lists 854×480 for the same 480p preset. Both are official; check
  which resolution your own broadcast page offers.

For Advanced Output Mode the OBS article also recommends CBR rate control, the
Veryfast or Faster CPU preset, the Main or High profile, the zerolatency tune, and
B-frames set to 0 when you use a non-default encoder.

## On a phone

Stripchat's mobile broadcasting article covers the common causes:

- **Stay close to the router** on Wi-Fi, or check that mobile data is strong, 4G or
  better.
- **Keep the battery above 50%** and watch the temperature.
- **Close background apps** on iOS and on Android.
- **Keep the broadcast page in the foreground.** Browser rules can freeze or close a
  page in the background.
- **Restart the stream after 1 to 2 hours.** Check the connection, battery and
  temperature when you do.

Two limits are worth knowing before you blame the phone. You cannot rotate the screen
after the broadcast starts, so hold the phone as you want it before you press start.
Stripchat also says Honor, ZTE and Huawei phones cannot broadcast. The mobile browser
route uses Safari on iOS and Chrome on Android.

## When to restart

Restart once, then diagnose. Restarting in a loop hides the cause.

| Situation | Action |
| --- | --- |
| Blank feed for viewers | Stop, wait 2 minutes, refresh the page, start again |
| Camera access denied | Restart the browser and the device, after checking permissions |
| Phone stream running over 1 hour | Restart the stream, then check battery and temperature |
| Two restarts did not help | Stop changing settings. Run the speed test and check the log in OBS |

## Five-minute test before you go live

- [ ] Speed test shows at least 4 Mbps upload, with ping under 200 ms.
- [ ] Camera permission allowed for Stripchat, for camera and for microphone.
- [ ] Correct camera and microphone selected, and the splitter resolution matches the site.
- [ ] Sound level moves when you speak, and headphones are on if you use speakers.
- [ ] No other tab or app is using the camera or microphone.
- [ ] Battery above 50% on a phone, and the phone is held the right way round.

Then read the [stream production guide]({{ '/guides/intermediate/stream-production/' | relative_url }})
for framing and audio, or the [first-week checklist]({{ '/resources/first-week/' | relative_url }}).

## Sources

Stripchat Help Centre articles, each checked 17 December 2026:

- [How to fix common streaming problems](https://support.stripchat.com/hc/en-us/articles/33833133754385-How-to-fix-common-streaming-problems) (checked 17 December 2026).
- [Camera access denied error](https://support.stripchat.com/hc/en-us/articles/4410734263057-Camera-access-denied-error) (checked 17 December 2026).
- [How to fix webcam issues](https://support.stripchat.com/hc/en-us/articles/4410727684625-How-to-fix-webcam-issues) (checked 17 December 2026).
- [How can I fix sound issues?](https://support.stripchat.com/hc/en-us/articles/4410734493329-How-can-I-fix-sound-issues) (checked 17 December 2026).
- [Stripchat speedtest: fix streaming issues](https://support.stripchat.com/hc/en-us/articles/4410734166801-Stripchat-speedtest-fix-streaming-issues) (checked 17 December 2026).
- [How can I view a stream in low latency?](https://support.stripchat.com/hc/en-us/articles/4410727912081-How-can-I-view-a-stream-in-low-latency) (checked 17 December 2026).
- [Broadcast Resolution options](https://support.stripchat.com/hc/en-us/articles/4410740211729-Broadcast-Resolution-options) (checked 17 December 2026).
- [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 17 December 2026).
- [How to properly set up your mobile broadcasting](https://support.stripchat.com/hc/en-us/articles/33602991770129-How-to-properly-set-up-your-mobile-broadcasting) (checked 17 December 2026).
- [Clear your browser of cache and cookies](https://support.stripchat.com/hc/en-us/articles/4410727708305-Clear-your-browser-of-cache-and-cookies) (checked 17 December 2026).

Numbers here can change. Check the live articles before you rely on one.
