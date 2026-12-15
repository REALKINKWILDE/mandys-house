---
day: 180
date: "2027-06-01"
updated: "2027-06-01"
category: "Tech & Production"
title: "Troubleshooting the black-screen camera"
description: "You go live and the frame is black. The light is on, the camera is plugged in, and nothing appears. Work through these checks in order and fix it fast."
status: "published"
---

# Troubleshooting the black-screen camera

You go live and the frame is black. The light is on, the camera is plugged in, and nothing appears.
This is the single most common streaming failure, and the platform publishes a specific fix order
for it.

## The official steps

Stripchat's "Camera Access Denied" article addresses exactly this — an access-denied error or a
black screen when you start broadcasting. Its steps, in its own order:

1. **Update your browser to the latest version.**
2. **Clear the cache and cookies.**
3. **Disconnect the camera from your computer.**
4. **Close any applications that may be using the camera** — the article names video call apps,
   OBS and screen splitters.
5. **Restart your browser and your device.**
6. **Check browser permissions**: settings → content settings → camera → allow, and the same for
   the microphone.

Work down that list in order. Do not skip to the last step because it feels most likely — the order
exists because the cheap fixes come first.

## The most common cause

**Another application is holding the camera.** Most operating systems allow only one application to
use a camera at a time.

The usual culprits:

- **A video call app** running minimised.
- **OBS still open** while you try to stream from the browser.
- **A camera utility** from the manufacturer.
- **A virtual camera** driver from another piece of software.
- **A browser tab** from an earlier session that never fully closed.

Closing the application and restarting the browser fixes this in about thirty seconds.

## The second most common cause

**Browser permissions were reset.** This happens after browser updates, after clearing cookies, and
after privacy setting changes. The failure looks identical to a hardware fault and is not.

The fix is the last step of the official list, and it is worth knowing the path: browser settings →
content settings (or site settings) → camera → allow for the site. Then the same for the microphone.

## If it is still black

Beyond the official list:

- **Try a different cable.** Especially if the camera uses USB-C and the cable carries data.
- **Try a different port.** Front-panel ports are often unreliable.
- **Try the camera in another application** — a system camera app. If it fails there too, the
  problem is hardware or driver, not the browser.
- **Check the camera's privacy shutter.** Some models have a physical slider. It has caught
  everyone at least once.
- **Reinstall the driver** — and note that this is a last resort, because driver updates can
  introduce new problems.

## What not to do

- **Reboot everything at once.** Then you do not know what fixed it.
- **Reinstall the operating system**, which is not a troubleshooting step.
- **Buy a new camera** before trying another port.
- **Change OBS settings** for a browser problem. They are separate paths.

## The before-stream version

Thirty seconds, every time:

- **Open the camera preview** before you start.
- **Confirm it is the right device.**
- **Confirm the frame is not black.**
- **Speak, and confirm the audio meter moves.**

That catches the problem before an audience sees it.

## The recording trick

If you are not sure whether the issue is capture or transmission:

- **Record locally** in OBS.
- **If the recording is black**, the capture is failing.
- **If the recording is fine but the stream is black**, the problem is on the output side.

Two minutes, and the category is settled.

## Checklist

- [ ] Browser updated.
- [ ] Cache and cookies cleared.
- [ ] Camera disconnected and reconnected.
- [ ] Other camera-using apps closed.
- [ ] Browser and device restarted.
- [ ] Camera and microphone permissions allowed.
- [ ] Different cable and port tried.
- [ ] Local recording checked to isolate capture from output.

## Sources

- Stripchat Help Centre — [Camera access denied error](https://support.stripchat.com/hc/en-us/articles/4410734263057-Camera-access-denied-error) (checked 3 December 2026).
- Stripchat Help Centre — [How to fix common streaming problems](https://support.stripchat.com/hc/en-us/articles/33833133754385-How-to-fix-common-streaming-problems) (checked 3 December 2026).
- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 3 December 2026).
