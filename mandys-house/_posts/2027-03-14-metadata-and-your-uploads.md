---
title: "Metadata and your uploads"
date: 2027-03-14
updated: 2027-03-14
category: "Safety & Legal"
category_slug: safety-and-legal
day: 194
description: "Every photo from a phone carries a small file of hidden information: when it was taken, on what device, and — if location services were on — roughly where."
reading_time: 3
layout: post
---
Every photo from a phone carries a small file of hidden information: when it was taken, on what
device, and — if location services were on — roughly where. That file travels with the image unless
you remove it.

## What is in there

**EXIF data** typically includes:

- **Date and time**, to the second.
- **Device make and model.**
- **Camera settings.**
- **GPS coordinates**, if location was enabled.
- **Sometimes software and editing history.**

For a video, there is similar embedded data, plus creation timestamps.

None of that is visible when you look at the picture. All of it is readable by anyone who downloads
the file.

## Why it matters more than it sounds

- **Two photos taken at the same place at different times** can be linked by coordinates.
- **A timestamp** can be matched against something else you posted publicly.
- **A device model**, combined with other details, narrows things down.
- **A file posted to one platform and reposted elsewhere** carries its metadata along the way.

The platform's rules on personal information apply to images as much as to text, and coordinates are
personal information.

## How to strip it

**The reliable method: re-encode.** Opening an image in an editor and exporting it usually drops
metadata. That is why screenshots are metadata-free — they are new files.

Options:

- **A metadata removal tool** that processes a folder in bulk. Best for regular use.
- **Your editor's export**, which typically strips by default.
- **A screenshot**, for a single image in a hurry — crude but effective, at the cost of quality.
- **Phone settings**: disabling location for the camera app prevents GPS data being written in the
  first place.

The last one is the best default. Prevention beats scrubbing.

## The batch habit

Build it into your export step:

1. **Export** from your editor.
2. **Run the folder** through the stripping tool.
3. **Check one file** occasionally, using a metadata viewer, to confirm the tool works.
4. **Then upload.**

One extra step, thirty seconds, and it is done for everything in the folder.

## What platforms do

Some social platforms strip metadata on upload. Some do not. Some strip location but keep other
fields. The behaviour changes, and it varies by file type.

**Do not rely on it.** Treat stripping as your job, because it is the only part you control.

## The other metadata people forget

- **File names.** "IMG_20260605_143022.jpg" contains a date. "Work CV final.pdf" contains an
  identity.
- **Document properties.** Some editors embed your name or device in the file.
- **Titles and descriptions** you write yourself, which can contain more than you meant.
- **Screenshots of screens**, which may include notification previews in the corner.

Rename before uploading, and look at the whole frame.

## Videos are worse

- **More fields**, including creation time and device.
- **Larger files** that get re-uploaded and re-hosted, each hop possibly preserving metadata.
- **Recordings from OBS** carry their own file metadata.

The same rule applies: strip before publishing, and check one file.

## What to do if you already published something

- **Remove the post**, then re-upload a stripped version.
- **Remember that copies may already exist** with the metadata intact.
- **Act on the assumption that the data is out.** If it was your address, that is a safety matter,
  not a tidy-up.
- **Check future uploads**, because the habit is the actual fix.

## The simple rule

If you would not publish your street name in the caption, do not publish it in the file either.

## Checklist

- [ ] Location disabled for the camera app.
- [ ] Metadata stripped as part of every export.
- [ ] One file checked per batch to confirm the tool works.
- [ ] Files renamed before upload.
- [ ] No document properties leaking a name.
- [ ] Videos treated the same as photos.
- [ ] Existing posts reviewed for embedded data.
- [ ] Never relying on a platform to strip for you.

## Sources

- Stripchat Help Centre — [Stripchat Community Guidelines](https://support.stripchat.com/hc/en-us/articles/4410728017553-Stripchat-Community-Guidelines) (checked 3 December 2026).
- Stripchat Help Centre — [Technical requirements for uploading videos and images](https://support.stripchat.com/hc/en-us/articles/7120418979345-Technical-requirements-for-uploading-videos-and-images) (checked 3 December 2026).
- Stripchat Help Centre — [How we pre-moderate your content on the site](https://support.stripchat.com/hc/en-us/articles/4410727555345-How-we-pre-moderate-your-content-on-the-site) (checked 3 December 2026).
