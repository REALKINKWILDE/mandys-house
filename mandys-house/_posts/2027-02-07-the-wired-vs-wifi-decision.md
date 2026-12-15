---
title: "The wired-vs-wifi decision"
date: 2027-02-07
updated: 2027-02-07
category: "Tech & Production"
category_slug: tech-and-production
day: 159
description: "The least interesting article of the month and the one most likely to fix your stream. Wi-Fi causes most faults that people blame on their camera."
reading_time: 3
layout: post
---
This is the least interesting article in the month and the one most likely to fix your stream.
Wi-Fi is the single most common cause of the problems people blame on their camera.

## What the platform says

Stripchat's camera and room guide puts it plainly: prefer a **cable connection**, because Wi-Fi
may not be stable enough. Its mobile guidance adds the practical version — if you stream from
home on Wi-Fi, stay close to the router.

Note what that is not saying. It is not saying Wi-Fi cannot work. It is saying Wi-Fi is the
variable, and variables are what ruin streams.

## Why Wi-Fi fails in ways you cannot see

- **Interference.** Neighbours' networks, microwaves, baby monitors, thick walls.
- **Contention.** Everyone in the house streaming, downloading, or on a call.
- **Signal fluctuation.** A bar drops for four seconds; the stream drops frames for twenty.
- **Upload asymmetry.** Home connections are usually much slower up than down. Your download
  speed tells you almost nothing about your stream.

That last point is the one people miss. A 500 Mbps download with a weak upload will stream badly.

## The test that actually matters

Run an upload speed test, repeatedly, at the time you usually stream:

- **Before the stream**, on the device you stream from.
- **Three times**, because the first result is often optimistic.
- **On the same connection**, not a phone on mobile data.

Stripchat links regional WebRTC connection tests in its quality article. Run the one for your
region, then run it again at 8pm on a Saturday, which is when everything is worst.

## The decision tree

**Can you run a cable?**

- **Yes** → do it. Even a long one along a skirting board beats a perfect Wi-Fi signal.
- **No** → next question.

**Can you use powerline adapters or a mesh node with an ethernet port?**

- **Yes** → that is usually close enough to wired for streaming purposes.
- **No** → next question.

**Can you move the router closer, or stream closer to it?**

- **Yes** → do that, and remove obstructions between you and it.
- **No** → accept Wi-Fi and reduce your bitrate until it is stable. Stability beats sharpness.

## Things that help Wi-Fi if you must

- **5GHz where possible**, shorter range but less crowded.
- **A clear line of sight** to the router, or one wall maximum.
- **Stop other devices**, or at least pause the downloads.
- **Avoid streaming on mobile data** unless the signal is genuinely strong; Stripchat's mobile
  guide notes weather and location changes affect it.
- **Restart the stream periodically** on long sessions, as the mobile guide suggests.

## What a cable costs

A long ethernet cable costs less than a ring light and fixes more. If you have been considering a
camera upgrade, buy the cable first and see whether the "camera problem" was a connection
problem.

## The diagnostic habit

When something looks wrong, ask in this order:

1. **Is it wired?**
2. **Is anything else using the connection?**
3. **What is the dropped-frame count?**
4. **What did the speed test say at this time of day?**

Most streams never get past question one.

## Checklist

- [ ] Upload speed tested three times, at streaming time.
- [ ] Dropped frames checked during a stream.
- [ ] Cable used, or a documented reason it cannot be.
- [ ] Powerline or mesh considered as an alternative.
- [ ] Router position optimised.
- [ ] Other devices paused during streams.
- [ ] Bitrate reduced if Wi-Fi is the only option.
- [ ] Speed test repeated when problems appear.

## Sources

- Stripchat Help Centre — [Stripchat hacks: camera & room](https://support.stripchat.com/hc/en-us/articles/15928396632465-Stripchat-hacks-camera-room) (checked 3 December 2026).
- Stripchat Help Centre — [How can I get the best stream quality?](https://support.stripchat.com/hc/en-us/articles/5842626354449-How-can-I-get-the-best-stream-quality) (checked 3 December 2026).
- Stripchat Help Centre — [How to properly set up your mobile broadcasting](https://support.stripchat.com/hc/en-us/articles/33602991770129-How-to-properly-set-up-your-mobile-broadcasting) (checked 3 December 2026).
