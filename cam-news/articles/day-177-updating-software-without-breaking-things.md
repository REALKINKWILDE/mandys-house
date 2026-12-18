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

An update can repair a fault or create 1, and a browser that is months out of date is also a security risk for you. The aim is to choose when updates land, and the aim is not to avoid updates forever after. The account habits that go with updates are in [Sign-up, verification and account security](/guides/starter/signup-verification-security/).

## Pick a day that is not a stream day

An 8-minute update is harmless on a Tuesday afternoon, and that same update at 19:55 before a show is a real problem. Operating system updates also restart machines with very little warning.

Our recommendation is 1 fixed hour each month for updates, on a day when you do not stream.

## What to update and how often

| Software | When | Risk |
|---|---|---|
| Browser | Monthly, at a time you choose | Low |
| OBS | Rarely, after reading the notes | Medium |
| Operating system | Monthly, at a time you choose | Medium |
| Camera and microphone drivers | Only if something is broken | Medium |
| Streaming app | When needed | Low |

The driver row matters most, because new drivers for working hardware often bring new faults. If the device works, leave the driver alone.

## The 4 steps for an update

1. Save a copy of your scenes, because OBS can export a scene collection and a profile. Do this step before any change.
2. Read the release notes, and skip a version that changes encoding, capture or audio unless you need the change.
3. Update 1 thing and then test the update. Record locally, check the audio, switch scenes and run a 2-minute broadcast.
4. Write the change down in a note: the date, the version and what changed.

That note helps you find the cause of a problem 6 weeks later.

## Why the browser matters most

Stripchat runs in a browser, so the browser is the most important program to keep current. The Help Centre's camera article starts with "update your browser" and then says "clear the cache and cookies", and both steps appear for a reason.

- Update the browser on a schedule, and not when a prompt appears in the middle of a show.
- Clear the cache and cookies if the site behaves oddly after any update at all.
- Check camera and microphone permissions afterwards, because a browser update sometimes resets them and the result looks like a broken camera.

## The permission reset after an update

After a browser update the site may lose access to the camera and the microphone. The symptom is a black screen or silence, and the symptom is not an error message.

The camera access article gives the path: browser settings, then content settings, then camera, then allow for the site. Then do the same for the microphone.

## Rollback in practice

- OBS: keep the previous installer on the computer, because a rollback is possible and slow.
- Browsers: a rollback is rarely possible at all, so fix forward instead.
- Operating systems: a rollback is sometimes possible and always disruptive, which is why you choose the day.
- Drivers: a rollback is often possible through system settings, and a rollback is sometimes the fix.

Keep a 2nd browser installed and do not update both browsers on the same day. If 1 breaks, you can still stream while you repair the other browser.

## What not to do with updates

- Do not update everything at once, because then you will not know what broke.
- Do not accept a restart during a stream, so turn on active hours.
- Do not update a driver in the middle of a fault, because you will have 2 variables.
- Do not install test or beta versions on the machine that you stream from.
- Do not ignore updates for months, because old browsers fail on new sites and carry a real security risk.

## When an update goes wrong

If the browser, the streaming software or the system breaks after an update, work in this order.

1. Check which update you installed, and when you installed the update.
2. Reopen the app and try 1 short recording of the show.
3. Clear the cache and cookies.
4. Check the camera and microphone permissions again.
5. Roll back the last change, if a previous installer is available.

Change 1 thing and then test, because a 2nd change hides the cause and turns a 10-minute fix into an evening.

## The monthly update hour

Turn the list above into 1 task for the month.

1. Pick the hour on a day without a stream.
2. Export your scenes and profile.
3. Update the browser.
4. Clear the cache and cookies.
5. Check camera and microphone permissions.
6. Run a 2-minute broadcast.
7. Note the date, the version and the result in your notes.

1 hour a month removes most of the "it broke before a show" nights for good.

If you also stream from a phone, update that device on a different day. Two broken browsers on the same night make a hard evening.

## Checklist

- [ ] No updates installed on a stream day or night.
- [ ] OBS scenes and profile exported first of all.
- [ ] Release notes read before installing anything new.
- [ ] One update at a time, then a test.
- [ ] Short test after each update, before the next stream.
- [ ] Browser camera and microphone permissions checked.
- [ ] Second browser installed as a fallback.
- [ ] Monthly update hour booked in the calendar for the year.

## Sources

- Stripchat Help Centre — [How to fix common streaming problems](https://support.stripchat.com/hc/en-us/articles/33833133754385-How-to-fix-common-streaming-problems) (checked 17 December 2026).
- Stripchat Help Centre — [Camera access denied error](https://support.stripchat.com/hc/en-us/articles/4410734263057-Camera-access-denied-error) (checked 17 December 2026).
- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 17 December 2026).
