---
day: 177
date: "2027-05-29"
updated: "2027-05-29"
category: "Tech & Production"
title: "Updating software without breaking things"
description: "Updates fix things and occasionally break things. The trick is not to avoid them — an out-of-date browser is a security problem — but to choose when they land."
status: "published"
---

# Updating software without breaking things

Updates fix things and occasionally break things. The trick is not to avoid them — an out-of-date
browser is a security problem — but to choose when they land.

## The golden rule

**Never update on a stream day.**

An update that takes eight minutes is fine on a Tuesday afternoon and catastrophic at 7:55pm. The
same principle applies to operating system updates, which have a habit of restarting a machine at
exactly the wrong moment.

## What to update, and how often

| Software | Frequency | Risk |
|---|---|---|
| Browser | Monthly, manually timed | Low |
| OBS | Rarely, and after reading notes | Medium |
| Operating system | Monthly, timed | Medium |
| Camera/mic drivers | Only if something is broken | Medium |
| Streaming app | As needed | Low |

The camera driver line is the important one: **if it works, leave it.** Driver updates for working
hardware frequently introduce new problems.

## The four-step process

**1. Back up your scene collection.** OBS can export scenes and profiles. Do it before any update.

**2. Read the release notes.** Skip versions with changes to encoding, capture or audio handling
unless you have a reason to take them.

**3. Update, then test.** Use the short test from Part 18 — local recording, audio check, one scene
switch, a two-minute broadcast.

**4. Write it down.** Date, version, what changed.

That note is how you diagnose a problem six weeks later.

## Why browsers matter most

Stripchat runs in a browser, and the Help Centre's troubleshooting steps start with updating it.
An out-of-date browser is both a compatibility risk and a security risk.

- **Update it on a schedule**, not when prompted.
- **Clear cache and cookies** if you see odd behaviour after an update — the troubleshooting
  article lists this explicitly.
- **Check permissions** afterwards: browsers sometimes reset camera and microphone access, which
  presents as a black screen.

## The permission reset

This catches people every time. After a browser update:

- **Camera access** may need to be re-allowed for the site.
- **Microphone access** likewise.
- **The result looks like a hardware failure** and is not.

The Help Centre's camera-access article walks through browser settings → content settings → camera
→ allow, and the same for the microphone.

## Rollback, realistically

- **OBS:** keep the previous installer. A rollback is possible and annoying.
- **Browsers:** rarely possible to roll back. Fix forward, or use a second browser as a fallback.
- **Operating systems:** sometimes possible, always disruptive. This is why you time them.
- **Drivers:** often possible through device manager, and sometimes the fix.

The practical version: **keep a second known-good browser installed.** If one breaks after an
update, you can still stream while you fix it.

## What not to do

- **Update everything at once.** You will not know what broke.
- **Accept a Windows restart during a stream.** Set active hours.
- **Update a driver mid-problem.** You now have two variables.
- **Install beta versions** on the machine you stream from.
- **Ignore updates forever.** Security matters, and old browsers fail on modern sites.

## The maintenance window

Pick one:

- **A fixed Sunday afternoon**, once a month.
- **The day after your last stream of the week.**

Then do all the updates in one go, and test afterwards. A monthly maintenance window costs an hour
and removes the whole category of "it broke before a stream".

## Checklist

- [ ] No updates on stream days.
- [ ] OBS scenes and profiles exported.
- [ ] Release notes read.
- [ ] One update at a time.
- [ ] Short test after each update.
- [ ] Browser permissions checked.
- [ ] Second browser installed as fallback.
- [ ] Maintenance window scheduled monthly.

## Sources

- Stripchat Help Centre — [How to fix common streaming problems](https://support.stripchat.com/hc/en-us/articles/33833133754385-How-to-fix-common-streaming-problems) (checked 3 December 2026).
- Stripchat Help Centre — [Camera access denied error](https://support.stripchat.com/hc/en-us/articles/4410734263057-Camera-access-denied-error) (checked 3 December 2026).
- Stripchat Help Centre — [Stripchat OBS setup: stream key guide](https://support.stripchat.com/hc/en-us/articles/4410727731729-Stripchat-OBS-setup-stream-key-guide) (checked 3 December 2026).
