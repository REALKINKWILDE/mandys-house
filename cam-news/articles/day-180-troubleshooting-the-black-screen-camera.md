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

You go live and the frame is black, while the camera light is on and the device is connected to the computer. Stripchat publishes a fix order for exactly this fault, so start with the official order of steps. Other picture faults are in [the streaming troubleshooting decision tree](/resources/stream-troubleshooting/).

## The official steps in order

Stripchat's camera access article covers an access-denied error or a black screen at the start of a broadcast. The article gives 6 steps to work through in the order below.

1. Update your browser to the latest available version of the browser.
2. Clear the cache and the cookies of the browser you use for streaming.
3. Disconnect the camera from your computer and connect it again.
4. Close any application that may be using the camera. The article names video call apps, OBS and splitters.
5. Restart your browser and then restart your device.
6. Check the browser permissions by going to browser settings, then content settings, then camera, then allow for the site. Then do the same steps for the microphone permission.

Work down the list in that order, and do not jump to step 6 early because step 6 feels likely. The order puts the cheap fixes first, which is the reason for the order.

## The most common cause of a black frame

Another application holds the camera, because most systems let 1 application use a camera at a time. The common cases include these 5 applications and utilities.

- A video call app running in the background of the system.
- OBS still open in the background while you stream from the browser.
- A camera utility from the manufacturer of the camera.
- A virtual camera driver from another program on the computer.
- An old browser tab that did not close properly.

Closing the app and restarting the browser fixes this case in about 30 seconds of work.

## The second most common cause

Browser permissions were reset at some point after an earlier stream. A reset can happen after a browser update, after you clear cookies, or after a privacy setting change. The result looks like a hardware fault and is not a hardware fault, and step 6 of the list covers this case.

## If the frame is still black

Stripchat's webcam troubleshooting article names 2 more cases to check.

- A blank camera feed: stop broadcasting, wait 2 minutes, refresh the page and start again.
- A black feed with no device: no camera is selected in your capture software. Check that the software uses the same camera you selected before the broadcast.

You can also try these 5 things on the device itself.

- A different cable, especially if the camera uses USB-C and the cable carries data.
- A different port on the computer, because front ports are often unreliable.
- The camera in a system camera app, because a failure there means the device or the driver is at fault and not the browser.
- The privacy shutter on the camera, because some models have a physical slider.
- A driver reinstall, as a last step, because driver changes can bring new faults.

## Why the light is on and the frame is black

A camera light means the device has power, and the light does not mean that an application can read the picture from it. Another program may hold the device, the browser may lack permission, or the selected device may not be the camera in front of you.

That is why the official steps start with the browser and the applications, and move to the device itself last.

## When to ask for help

If the official steps fail and the camera works in another app, contact support with specifics. Give your browser version, the device name and the error text, because support can check the account side while you check your side.

If the camera fails in every app and on another computer, the device is the likely fault. A cable test costs far less than a new camera.

## What not to do about a black frame

- Do not restart everything at once, because then you will not know what worked.
- Do not reinstall the operating system for this kind of fault.
- Do not buy a new camera before you try another port on the computer.
- Do not change OBS settings for a browser fault, because the 2 paths are separate.

## The 30-second check before every stream

- Open the camera preview window on the broadcast page.
- Confirm that the right device is selected in the list.
- Confirm that the frame is not black.
- Speak into the microphone, and check that the audio meter moves.

## The recording test

If you cannot tell whether the fault is capture or output, use the recording test.

- Record locally in OBS for 1 minute.
- A black recording means capture is failing.
- A good recording with a black stream means the problem sits on the output side.

## Checklist

- [ ] Browser updated to the latest version.
- [ ] Cache and cookies cleared in the browser.
- [ ] Camera disconnected and connected again.
- [ ] Other camera apps closed, including OBS if needed.
- [ ] Browser and device restarted in that order.
- [ ] Camera and microphone permissions allowed for the site.
- [ ] Different cable and port tried as a test.
- [ ] Local recording checked to separate capture from output.

## Sources

- Stripchat Help Centre — [Camera access denied error](https://support.stripchat.com/hc/en-us/articles/4410734263057-Camera-access-denied-error) (checked 17 December 2026).
- Stripchat Help Centre — [How to fix webcam issues](https://support.stripchat.com/hc/en-us/articles/4410727684625-How-to-fix-webcam-issues) (checked 17 December 2026).
- Stripchat Help Centre — [How to fix common streaming problems](https://support.stripchat.com/hc/en-us/articles/33833133754385-How-to-fix-common-streaming-problems) (checked 17 December 2026).
- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 17 December 2026).
