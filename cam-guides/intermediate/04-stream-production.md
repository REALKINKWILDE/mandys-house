---
title: "Stream Setup: Light, Camera Angle and Sound"
description: "What viewers see before they click: light on the face, camera angle, framing, phone limits, microphone checks and the camera check before you go live."
related:
  - equipment-tech-setup
  - first-broadcast
  - analytics-experimentation
  - build-your-profile
date: 2026-12-17
---
# I4. Stream Setup: Light, Camera Angle and Sound

*Level 2 · Build a picture and a sound that hold up, and a stream that does not fail.*

We recommend you fix the sound before you buy a camera. Stripchat's StripScore article lists stream quality, a turned-on microphone and an uploaded background among its factors. This guide covers each part in the order a viewer notices a problem.

## What a viewer sees before they click

Your live room shows a preview in the grid. Make the live picture one you would click: face in frame, light on your face and a tidy background. Stripchat publishes rules for the cover image, which shows on the broadcasting window while you are offline. Treat the live picture as a thumbnail test, because what the camera shows is what a viewer sees.

- **Light on the face.** A lit face is the clearest sign that a person is in the room.
- **Angle.** At eye level or slightly above. A low lens shows your chin and the ceiling.
- **Framing.** Face and shoulders fill a small preview better than a full body at the back of the room.
- **Background.** One calm area behind you, with cups and cables moved out of shot.

Stripchat's camera and room article says the same: do not stream from a messy room. Keep garbage, wires and dirty clothes out of frame. Add one colour that reads at small size, such as a lamp, a throw or a chair. Stripchat's guidelines say the cover image must represent the real performer, cover intimate parts and carry no watermark.

Your dashboard preview is larger than a grid tile. Open the site in a private window, logged out, and find your room. Can you tell there is a person there, what they are doing, and whether anything in frame needs tidying? Check before your first stream, monthly, and whenever you move the camera.

The profile guide shows how to [choose a thumbnail that works in the grid]({{ '/guides/starter/build-your-profile/' | relative_url }}).

## Fix quality in this order

{:.steps}
1. **Fix the audio** so speech is close, clear and free of echo.
2. **Light your face** evenly from the front.
3. **Stabilise the connection** so the video does not buffer.
4. **Set resolution and framing** for the room you host.
5. **Add overlays last**, and keep them small.

Spend money in this order too. A new camera will not fix poor sound.

[Add these checks to your launch plan]({{ '/guides/starter/30-day-launch-plan/' | relative_url }}) before you start buying gear.

## Audio

- Use a USB microphone or a wired headset instead of the laptop's built-in microphone.
- Set the gain so loud speech stays below clipping. Record 30 seconds and listen back on headphones.
- Place the microphone close to your mouth and slightly to one side. This reduces bursts of air on hard sounds.
- Wear headphones. Speakers feed room audio back into the microphone and cause echo.
- Use noise suppression or a gate lightly. A heavy gate cuts the first syllable of each sentence.
- Keep the microphone on for the whole broadcast. Stripchat lists a turned-on microphone as a StripScore factor. Silence also reads as an empty room.

Before you open the room, say "hello" and watch the level meter. If the meter does not move, the microphone is muted or the wrong input is selected.

## Lighting

- Put the key light in front of you and slightly above eye level.
- Add fill light from a second lamp to soften the shadow side.
- Add a back light if you have space, to separate you from the background.
- Use the same colour temperature on all lights. Warm and cool light together look uneven.
- Do not sit with a window behind you. The camera exposes for the window, and you become a silhouette.

{% include figures/studio-light.html caption="Side view of a basic setup. The key light sits between you and the camera, slightly above eye level; a window behind you turns you into a silhouette." %}

## Camera

- Put the camera at eye level. A stack of books works as a stand.
- Frame for your brand. Close-up chat and a full-body show need different positions.
- Lock focus and exposure where the app allows it, so the image does not drift when you move.
- Clean the lens before each stream.
- With a recent webcam or phone, resolution is not the main limit. Stability is.

## Streaming from a phone

Stripchat's camera and room article says streaming from a phone is easy and attracts users. A phone has limits.

- The lens is fixed, so frame for your main show rather than a wide room.
- Stand it at eye level. A phone on a pillow points at the ceiling.
- Keep it plugged in, and turn off notifications so a banner does not land mid-show.

A laptop or desktop gives more control when your connection allows it. The [equipment guide]({{ '/guides/starter/equipment-tech-setup/' | relative_url }}) puts purchases in order.

## The camera check before you go live

Run this before every stream, at the camera preview rather than the room.

{:.steps}
1. **Light.** Is your face brighter than the wall behind it?
2. **Angle.** Is the lens at your eye line, with a little wall at the top of the frame?
3. **Framing.** Are your face and hands in shot in the pose you use most?
4. **Background.** Scan the frame edges for wires, cups, clothes and bins.
5. **Colour.** Can you see your one recognisable colour?
6. **Sound.** Say your opening line, watch the meter and listen on headphones for echo.
7. **Grid.** Open the room logged out and check the tile as a stranger sees it.

The [chat guide]({{ '/guides/intermediate/chat-moderation/' | relative_url }}) covers what to say when the room is quiet. For a shorter list, the first broadcast guide runs [the five-minute check before you go live]({{ '/guides/starter/first-broadcast/' | relative_url }}) step by step.

## Use an encoder

Stripchat supports broadcasting from a browser. Its model guide also describes an encoder such as OBS as a route to higher quality. The encoder is optional; use one if you want scenes.

- Match canvas and output resolution to what you broadcast. A mismatch makes the video soft or stretched.
- Set a bitrate your upload can hold. A stable low bitrate is better than a high bitrate that drops frames.
- Build a few scenes: starting soon, main show, private show, back in a moment.
- Add sources in this order: camera, microphone, alerts, one small overlay.

## Keep the stream reliable

- Use a wired connection where you can, and close heavy applications: other browsers, downloads, cloud sync, backups.
- Leave headroom. A machine at 95% load before you start will fail at the worst moment.
- Have a fallback: a phone, a second device, a second connection. Know how to switch.
- Run a 60-second test before each stream: video, audio, alerts, and the prices on your Tip Menu.

## Match quality to your connection

If viewers report buffering, lower the bitrate or the resolution. A plain stream that runs smoothly is easier to watch than a sharp stream that stops. A minimum requirement is not the same as a recommendation.

## Quick fixes

| Symptom | Likely cause | Fix |
|---|---|---|
| Buffering | Connection or bitrate | Use a cable, lower the bitrate, close other apps |
| Echo | Speakers feeding the microphone | Wear headphones; remove duplicate audio sources |
| Washed out | Overexposure | Lower exposure, add fill light |
| Blurry | Focus hunting or a dirty lens | Lock focus, clean the lens, add light |
| No alerts | Wrong source or permissions | Add the browser source again, check permissions |
| No sound | Microphone muted or wrong input | Select the microphone, unmute, watch the meter |

## Common mistakes

- Replacing the camera before fixing the audio.
- Encoding far above what the connection supports.
- Overlays that cover the part viewers came to see.
- Mixing warm and cool lights.
- Checking the preview only in the dashboard, never in the grid.

## Checklist

- [ ] Audio clean, gain set, microphone on and showing a level.
- [ ] Key and fill lights matched in temperature.
- [ ] Face lit, camera at eye level, framed on purpose.
- [ ] Background cleared of wires, cups and clothes.
- [ ] Room checked in the grid while logged out.
- [ ] Encoder scenes built; bitrate sustainable.
- [ ] Wired connection and a fallback ready.
- [ ] Camera check and 60-second test before going live.

## Sources

- Stripchat Help Centre — [How does Stripchat work: guide for models and studios](https://support.stripchat.com/hc/en-us/articles/15307096703889-How-does-Stripchat-work-guide-for-models-and-studios) (checked 17 December 2026).
- Stripchat Help Centre — [What's StripScore and how to boost it](https://support.stripchat.com/hc/en-us/articles/5789747683857-What-s-StripScore-and-how-to-boost-it) (stream quality, turned-on microphone and uploaded background are listed factors; checked 17 December 2026).
- Stripchat Help Centre — [Stripchat hacks: camera and room](https://support.stripchat.com/hc/en-us/articles/15928396632465-Stripchat-hacks-camera-room) (messy rooms, phone streaming and connection advice; checked 17 December 2026).
- Stripchat Help Centre — [Profile and cover image upload guidelines](https://support.stripchat.com/hc/en-us/articles/4410734448401-Profile-and-Cover-image-upload-guidelines) (cover image rules; checked 17 December 2026).
