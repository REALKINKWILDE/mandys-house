# Staying Safe — online and in person

Seven guides in a parallel track that sits beside the three-level curriculum. The levels
teach the platform; this keeps the rest of your life out of it. It never reorders the
levels and it has no `level` value of its own: safety guides carry `track: safety` and a
`pathway` (`online` or `in-person`).

Read the online pathway in order first, then the in-person pathway before your first
meeting, collab or trip.

## Online (4 guides)

What protects you before anything goes wrong, what to do in the first 48 hours when it
does, and how to turn both into a system.

1. [Your accounts, devices and the trail you leave](online/01-accounts-devices-trail.md)
2. [Doxxing, harassment and leaks: the first 48 hours](online/02-doxxing-harassment-and-leaks.md)
3. [OpSec as a system](online/03-opsec-as-a-system.md)
4. [Streaming without showing your face](online/04-streaming-without-your-face.md)

## In person (3 guides)

Everything that happens when there are other people in the room.

1. [Meeting someone from the internet for the first time](in-person/01-meeting-someone-for-the-first-time.md)
2. [Collaborating in person: consent, verification and shared space](in-person/02-collaborating-in-person.md)
3. [Touring, events and meeting people at scale](in-person/03-touring-events-and-scale.md)

## How the track is wired on the site

- Source files live in `cam-guides/safety/<pathway>/NN-slug.md`; `mandys-house/_build/migrate.py`
  writes them to `mandys-house/_guides/staying-safe/<pathway>/slug.md` with
  `track: safety`, `pathway`, `stage`, `order` and `layout: guide-safety`.
- Permalinks are `/guides/staying-safe/<pathway>/<slug>/`.
- The hub is `/guides/staying-safe/` (`layout: safety-hub`), each pathway has a page at
  `/guides/staying-safe/<pathway>/` (`layout: safety-pathway`), and pathway names and blurbs
  come from `mandys-house/_data/safety.yml`.
- Order numbers run 01–04 online and 01–03 in person. `migrate.py` maps each order to a
  stage through `SAFETY_STAGES`, so a new order number needs an entry there before the
  source validates.
- The track appears in the header menu, the hub, the guidebook, the guides index, search
  and the sitemap. Its length is counted from `site.guides` (seven guides at the time of
  writing: four online, three in person).

## Ground rules

- 18+, consent and privacy first.
- Nothing here asks a reader to hand over account access, identity documents or money to a
  stranger.
- Advice is general safety practice, not legal advice; where a platform rule applies, cite
  the official article.
