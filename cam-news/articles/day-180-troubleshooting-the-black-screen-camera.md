---
day: 180
date: "2027-06-01"
updated: "2027-06-01"
category: "Tech & Production"
title: "Troubleshooting the black-screen camera"
description: "A black frame with the camera light on is a common fault. Follow Stripchat's six-step order, then check the cable, the port and the camera shutter."
status: "published"
---
# Troubleshooting the black-screen camera

You go live and the frame is black. The camera light is on and the device is connected. Stripchat publishes a fix order for exactly this fault, so start there.

## The official steps, in order

Stripchat's camera access article covers an access-denied error or a black screen at the start of a broadcast. Its steps are:

1. Update your browser to the latest version.
2. Clear the cache and cookies of your browser.
3. Disconnect the camera from your computer.
4. Close any application that may be using the camera. The article names video call apps, OBS and splitters.
5. Restart your browser and your device.
6. Check the browser permissions. Go to browser settings → content settings → camera → allow for the site. Then do the same for the microphone.

Work down the list. Do not jump to step 6 because it feels likely. The order puts the cheap fixes first.

## The most common cause

Another application holds the camera. Most systems let one application use a camera at a time. Common cases:

- A video call app running in the background.
- OBS still open while you stream from the browser.
- A camera utility from the manufacturer.
- A virtual camera driver from another program.
- An old browser tab that did not close.

Closing the app and restarting the browser fixes this in about 30 seconds.

## The second most common cause

Browser permissions were reset. This can happen after a browser update, after you clear cookies, or after a privacy setting change. It looks like a hardware fault and is not. Step 6 covers it.

## If the frame is still black

Stripchat's webcam troubleshooting article names 2 more cases:

- A blank camera feed: stop broadcasting, wait 2 minutes, refresh the page and start again.
- A black feed with no device: no camera is selected in your capture software. Check that the software uses the same camera you selected before the broadcast.

Also try:

- A different cable, especially if the camera uses USB-C and the cable carries data.
- A different port. Front ports are often unreliable.
- The camera in a system camera app. If it fails there, the problem is the device or the driver, not the browser.
- The privacy shutter on the camera. Some models have a physical slider.
- A driver reinstall, as a last step. Driver changes can bring new faults.

## Why the light is on and the frame is black

A camera light means the device has power. It does not mean an application can read the picture. Another program may hold the device, the browser may lack permission, or the selected device may not be the one in front of you.

That is why the official steps start with the browser and the applications, and only then move to the device itself.

## When to ask for help

If the official steps fail and the camera works in another app, contact support with specifics. Give your browser version, the device name and the error text. Support can check the account side while you check your side.

If the camera fails in every app and on another computer, the device is the likely fault. A cable test costs less than a new camera.

## What not to do

- Do not restart everything at once. Then you will not know what worked.
- Do not reinstall the operating system.
- Do not buy a new camera before you try another port.
- Do not change OBS settings for a browser fault. They are separate paths.

## The 30-second check before every stream

- Open the camera preview.
- Confirm the right device is selected.
- Confirm the frame is not black.
- Speak, and check that the audio meter moves.

## The recording test

If you cannot tell whether the fault is capture or output:

- Record locally in OBS.
- A black recording means capture is failing.
- A good recording with a black stream means the problem is on the output side.

## Checklist

- [ ] Browser updated.
- [ ] Cache and cookies cleared.
- [ ] Camera disconnected and connected again.
- [ ] Other camera apps closed.
- [ ] Browser and device restarted.
- [ ] Camera and microphone permissions allowed.
- [ ] Different cable and port tried.
- [ ] Local recording checked to separate capture from output.

## Sources

- Stripchat Help Centre — [Camera access denied error](https://support.stripchat.com/hc/en-us/articles/4410734263057-Camera-access-denied-error) (checked 17 December 2026).
- Stripchat Help Centre — [How to fix webcam issues](https://support.stripchat.com/hc/en-us/articles/4410727684625-How-to-fix-webcam-issues) (checked 17 December 2026).
- Stripchat Help Centre — [How to fix common streaming problems](https://support.stripchat.com/hc/en-us/articles/33833133754385-How-to-fix-common-streaming-problems) (checked 17 December 2026).
- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 17 December 2026).
