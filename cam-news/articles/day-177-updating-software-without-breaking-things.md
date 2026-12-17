---
day: 177
date: "2027-05-29"
updated: "2027-05-29"
category: "Tech & Production"
title: "Updating software without breaking things"
description: "Updates repair faults and occasionally cause them. Choose a quiet day, keep one spare browser, and test after each change before your next stream."
status: "published"
---
# Updating software without breaking things

An update can repair a fault or create one. A browser that is months out of date is also a security risk. The aim is to choose when updates land, not to avoid them.

## Pick a day that is not a stream day

An 8-minute update is harmless on a Tuesday afternoon. At 19:55, before a show, it is a problem. Operating system updates also restart machines with little warning.

Our recommendation: keep one fixed hour each month for updates, on a day you do not stream.

## What to update, and how often

| Software | When | Risk |
| --- | --- | --- |
| Browser | Monthly, at a time you choose | Low |
| OBS | Rarely, after reading the notes | Medium |
| Operating system | Monthly, at a time you choose | Medium |
| Camera and microphone drivers | Only if something is broken | Medium |
| Streaming app | When needed | Low |

The driver row matters most. If the device works, leave the driver alone. New drivers for working hardware often bring new faults.

## The 4 steps

1. Save a copy of your scenes. OBS can export a scene collection and a profile. Do this before any change.
2. Read the release notes. Skip a version that changes encoding, capture or audio unless you need it.
3. Update one thing, then test. Record locally, check the audio, switch scenes and run a 2-minute broadcast.
4. Write it down: date, version and what changed.

That note helps you find the cause of a problem 6 weeks later.

## Why the browser matters most

Stripchat runs in a browser. The Help Centre's camera article starts with "update your browser", then "clear the cache and cookies". Both steps appear for a reason.

- Update the browser on a schedule, not when a prompt appears mid-show.
- Clear the cache and cookies if the site behaves oddly after an update.
- Check camera and microphone permissions afterwards. A browser update sometimes resets them, and the result looks like a broken camera.

## The permission reset

After a browser update, the site may lose access to the camera and microphone. The symptom is a black screen or silence, not an error message.

The camera access article gives the path: browser settings → content settings → camera → allow for the site. Then do the same for the microphone.

## Rollback, in practice

- OBS: keep the previous installer. A rollback is possible, and slow.
- Browsers: a rollback is rarely possible. Fix forward instead.
- Operating systems: a rollback is sometimes possible and always disruptive. That is why you choose the day.
- Drivers: a rollback is often possible through system settings, and it is sometimes the fix.

Keep a second browser installed and do not update both on the same day. If one breaks, you can still stream while you repair the other.

## What not to do

- Do not update everything at once. Then you will not know what broke.
- Do not accept a restart during a stream. Turn on active hours.
- Do not update a driver in the middle of a fault. You will have 2 variables.
- Do not install test or beta versions on the machine you stream from.
- Do not ignore updates for months. Old browsers fail on new sites, and they carry security risk.

## When an update goes wrong

If the browser, the streaming software or the system breaks after an update, work in this order:

1. Check which update you installed and when.
2. Reopen the app and try one short recording.
3. Clear the cache and cookies.
4. Check the camera and microphone permissions again.
5. Roll back the last change, if a previous installer is available.

Change one thing, then test. A second change hides the cause and turns a 10-minute fix into an evening.

## The update hour

Turn the list above into one task:

1. Pick the hour.
2. Export your scenes.
3. Update the browser.
4. Clear the cache and cookies.
5. Check camera and microphone permissions.
6. Run a 2-minute broadcast.
7. Note the date and result.

One hour a month removes most of the "it broke before a show" nights.

If you also stream from a phone, update that device on a different day. Two broken browsers on the same night make a hard evening.

## Checklist

- [ ] No updates on a stream day.
- [ ] OBS scenes and profile exported.
- [ ] Release notes read.
- [ ] One update at a time.
- [ ] Short test after each update.
- [ ] Browser camera and microphone permissions checked.
- [ ] Second browser installed as a fallback.
- [ ] Monthly update hour booked.

## Sources

- Stripchat Help Centre — [How to fix common streaming problems](https://support.stripchat.com/hc/en-us/articles/33833133754385-How-to-fix-common-streaming-problems) (checked 17 December 2026).
- Stripchat Help Centre — [Camera access denied error](https://support.stripchat.com/hc/en-us/articles/4410734263057-Camera-access-denied-error) (checked 17 December 2026).
- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 17 December 2026).
