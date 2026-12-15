---
title: "Stream Production: Sound, Light and Camera"
level: intermediate
order: 4
subtitle: "Build a picture and a sound that hold up, and a stream that does not fail."
description: "Set up sound, light, camera and encoder so a Stripchat stream stays stable: what to fix first, what to buy, and what to skip."
reading_time: 4
related:
  - equipment-tech-setup
  - first-broadcast
  - analytics-experimentation
date: 2026-12-15
---
A viewer forgives a plain room more easily than bad sound. Stripchat's StripScore article lists stream quality, a microphone that is turned on, and an uploaded background among its factors. This guide sets up each part in the order a viewer notices a problem.

## Fix quality in this order

{:.steps}

1. **Fix the audio** so speech is close, clear and free of echo.
2. **Light your face** evenly from the front.
3. **Stabilise the connection** so the video does not buffer.
4. **Set resolution and framing** for the room you host.
5. **Add overlays last**, and keep them small.

Spend money in this order too. Replacing a camera while the sound is poor is the common wasted purchase.

## Audio

- Use a USB microphone or a wired headset instead of the laptop's built-in microphone.
- Set the gain so loud speech stays below clipping. Record 30 seconds and listen back on headphones.
- Place the microphone close to your mouth and slightly to one side. This reduces bursts of air on hard sounds.
- Wear headphones. Speakers feed room audio back into the microphone and cause echo.
- Use noise suppression or a gate lightly. A heavy gate cuts the first syllable of each sentence.
- Keep the microphone on for the whole broadcast. Stripchat lists a turned-on microphone as a StripScore factor, and silence reads as an empty room.

## Lighting

- Put the key light in front of you and slightly above eye level.
- Add fill light from a second lamp to soften the shadow side.
- Add a back light if you have space, to separate you from the background.
- Use the same colour temperature on all lights. Warm and cool light together look uneven.
- Do not sit with a window behind you. The camera exposes for the window, and you become a silhouette.
- Check the camera preview, not your eyes. The camera sees a different level of light.

{% include figures/studio-light.html caption="Side view of a basic setup. The key light sits between you and the camera, slightly above eye level; a window behind you turns you into a silhouette." %}

## Camera

- Put the camera at eye level. A stack of books works as a stand.
- Frame for your brand. Close-up chat and a full-body show need different positions.
- Lock focus and exposure where the app allows it, so the image does not hunt when you move.
- Clean the lens before each stream.
- Past a recent webcam or phone, resolution stops being the limit. Stability is the limit.

## Set up an encoder

Stripchat supports broadcasting from a browser. Its model guide also describes an encoder such as OBS as a route to higher quality. The encoder is optional. Use one when you want scenes or more control.

- Match the canvas resolution and the output resolution to what you broadcast. A mismatch makes the video soft or stretched.
- Set a bitrate your upload can hold. A stable low bitrate beats a high bitrate that drops frames.
- Check CPU and GPU load with the encoder running before you go live.
- Build a few scenes: starting soon, main show, private show, back in a moment.
- Add sources in this order: camera, microphone, alerts, one small overlay.

## Keep the stream reliable

- Use a wired connection where you can.
- Close heavy applications: other browsers, downloads, cloud sync, backups.
- Leave headroom. A machine at 95% load before you start will fail at the worst moment.
- Have a fallback: a phone, a second device, a second connection. Know how to switch.
- Run a 60-second test before each stream: video, audio, alerts, and the prices on your Tip Menu.

## Match quality to your connection

If viewers report buffering, lower the bitrate or the resolution. A plain stream that runs smoothly holds viewers longer than a sharp stream that stops. Stripchat's technical guide covers connection and setup advice, and the figures inside it can change. Read the current page for your setup. A minimum requirement is not the same as a recommendation.

## Quick fixes

| Symptom | Likely cause | Fix |
|---|---|---|
| Buffering | Connection or bitrate | Use a cable, lower the bitrate, close other apps |
| Echo | Speakers feeding the microphone | Wear headphones; remove duplicate audio sources |
| Washed out | Overexposure | Lower exposure, add fill light |
| Blurry | Focus hunting or a dirty lens | Lock focus, clean the lens, add light |
| No alerts | Wrong source or permissions | Add the browser source again, check permissions |

## Common mistakes

- Replacing the camera before fixing the audio.
- Encoding far above what the connection supports.
- Overlays that cover the part viewers came to see.
- Mixing warm and cool lights.
- Going live without a test.

## Checklist

- [ ] Audio clean, gain set, microphone on.
- [ ] Key and fill lights matched in temperature.
- [ ] Camera locked, at eye level, framed on purpose.
- [ ] Encoder scenes built; bitrate sustainable.
- [ ] Wired connection and a fallback ready.
- [ ] 60-second test before going live.

## Sources

- Stripchat Help Centre — [How does Stripchat work: guide for models and studios](https://support.stripchat.com/hc/en-us/articles/15307096703889-How-does-Stripchat-work-guide-for-models-and-studios) (checked 3 December 2026).
- Stripchat Help Centre — [What's StripScore and how to boost it](https://support.stripchat.com/hc/en-us/articles/5789747683857-What-s-StripScore-and-how-to-boost-it) (checked 3 December 2026).
