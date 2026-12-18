# Photography sources and licensing

Mandy’s House uses ten lifestyle image stems, each with a separate **light** photograph and
**dark** photograph. The site serves local copies only: no image is hotlinked or loaded from
a third-party CDN. This file records where every photograph came from, its licence, the
search term that found it and how it was checked.

## How the images work

- `mandys-house/_build/image-sources/<stem>-light.jpg` and `<stem>-dark.jpg` are the
  source photographs (kept locally, git-ignored).
- `npm run images:build` crops each source into:
  - desktop light: `<stem>.jpg`
  - desktop dark: `<stem>-dark.jpg`
  - mobile light 3:4 crop at 760×1013: `<stem>-mobile.jpg`
  - mobile dark 3:4 crop at 760×1013: `<stem>-mobile-dark.jpg`
  - plus AVIF and WebP siblings for every frame.
- Those generated files live in `mandys-house/assets/images/lifestyle/` and are what the
  Jekyll `_includes/picture.html` include references locally.
- Light and dark are genuinely different photographs. Nothing is derived by dimming or
  tinting the other theme’s image.
- Every image was checked visually for the brief: adult subject, non-nude, no explicit
  sexual content, no watermarks or brand logos, and a real connection to webcam, camera,
  podcast, streaming, laptop or home-studio work.

## Where to source future images

The reliable source for this pass is **Burst by Shopify** (`https://www.shopify.com/stock-photos`):
free stock photography, royalty-free for commercial and non-commercial use, modification
allowed, no attribution required, and no sale of unaltered copies as stock. The site credits
photographers anyway.

1. Search Burst with a page-relevant term (`podcast`, `woman laptop`, `camera woman`,
   `neon portrait`, `home office desk`, `getting ready`, `coffee laptop`, etc.). Use a normal
   browser User-Agent and wait about 4–6 seconds between requests; Burst rate-limits rapid
   scraping.
2. Download the high-resolution file from `https://burst.shopifycdn.com/photos/<handle>.jpg`
   (use `?width=2400&format=pjpg&exif=0&iptc=0` where available).
3. Record the photo page, photographer, title, search query and tags before accepting it.
4. Open every finalist with vision. Reject anything nudity-adjacent, explicit, watermarked,
   off-topic or with a distracting logo. A search tag alone is not enough.
5. Put the chosen light and dark files in `mandys-house/_build/image-sources/`, run
   `cd mandys-house && npm run images:build`, then inspect the generated desktop and mobile
   crops in both themes.
6. Update this file and every `alt`/caption that describes the replaced stem.

Fallback sources checked during this pass, with commercial-use licences: ISO Republic
(`https://isorepublic.com/license/`), Negative Space (`https://negativespace.co/license/`)
and Openverse filtered to CC0/Public Domain Mark (`https://api.openverse.org/`). Avoid
sources requiring an API key or login, and never ship an unlicensed image.

## Licence summary

All 20 source photographs below are from **Burst by Shopify** under the Burst Some Rights
Reserved licence: free for commercial and non-commercial use, adaptation and cropping
allowed, no attribution required, no resale of unaltered photos as stock. Burst terms:
<https://www.shopify.com/stock-photos/legal/terms> · licence:
<https://www.shopify.com/stock-photos/licenses/shopify-some-rights-reserved>.

Photographers are credited below as a courtesy. Stock models are models, not Mandy’s House
clients, staff or readers; captions do not imply endorsement or a testimonial.

## Credits register

Accessed and checked 18 December 2026.

| Stem | Theme | Photographer | Burst title and source page | Search tag / source tags | Used on |
|---|---|---|---|---|---|
| `heels` | Light | Sarah Pflug | [Woman Recording Podcast At Mic](https://www.shopify.com/stock-photos/photos/woman-recording-podcast-at-mic) | `podcast` · Woman, Smile, Blonde, Leader, Talking, Business, Recording, Headphones | Home hero; About gallery; journal hero |
| `heels` | Dark | Shopify Photos | [High Fashion With Neon](https://www.shopify.com/stock-photos/photos/high-fashion-with-neon) | `neon portrait` · Neon, Woman, White, Model, Cross, Fashion, Fur Coat, Young Woman, Black Woman | Home hero; About gallery; journal hero |
| `model-pink` | Light | Therese Reyes | [Woman Works At Her Desk With A Laptop](https://www.shopify.com/stock-photos/photos/woman-works-at-her-desk-with-a-laptop) | `woman home office` · Woman, Laptop, Desk, Home Office, Plant | Home strip; guidebook cover; starter hub; journal hero |
| `model-pink` | Dark | Therese Reyes | [Woman Works On Bright Computer Screens](https://www.shopify.com/stock-photos/photos/woman-works-on-bright-computer-screens) | `woman computer dark` · Woman, Computer, Screen, Desk, Laptop | Home strip; guidebook cover; starter hub; journal hero |
| `model-bw` | Light | Sarah Pflug | [Woman Adjusting Headphones At Mic](https://www.shopify.com/stock-photos/photos/woman-adjusting-headphones-at-mic) | `podcast` · Woman, Headphones, Microphone, Podcast, Laptop | Home strip; journal hero |
| `model-bw` | Dark | Laura BC | [Dark Portrait Of Woman With Her Eyes Closed](https://www.shopify.com/stock-photos/photos/dark-portrait-of-woman-with-her-eyes-closed) | `dark portrait` · Woman, Portrait, Dark, Earphones | Home strip; journal hero |
| `accessories` | Light | Henry Geddes | [Getting Ready In Style Flatlay](https://www.shopify.com/stock-photos/photos/getting-ready-in-style-flatlay) | `getting ready` · Flatlay, Accessories, Jewelry, Beauty, Makeup | Home strip; About gallery; journal hero |
| `accessories` | Dark | Avelino Calvar Martinez | [Black Tilted Microphone And A Computer Keyboard](https://www.shopify.com/stock-photos/photos/black-tilted-microphone-and-a-computer-keyboard) | `podcast` · Microphone, Keyboard, Podcast, Computer, Technology | Home strip; About gallery; journal hero |
| `model-red` | Light | Farah | [Smiling Photographer](https://www.shopify.com/stock-photos/photos/smiling-photographer) | `camera woman` · Camera, Person, Fashion, Photo Shoot, Photographer | Home strip; safety hub; news hub; About hero; journal hero |
| `model-red` | Dark | Shopify Photos | [Red On Red Fashion](https://www.shopify.com/stock-photos/photos/red-on-red-fashion) | `red light` · Red, Fashion, Model, Suit, Studio | Home strip; safety hub; news hub; About hero; journal hero |
| `heels-wide` | Light | Matthew Henry | [In Home Camera Set Up](https://www.shopify.com/stock-photos/photos/in-home-camera-set-up) | `photo shoot` · Camera, Tripod, Softbox, Backdrop, Home Studio | Home strip wide |
| `heels-wide` | Dark | Matthew Henry | [Laptop Keyboard Illuminated In Red](https://www.shopify.com/stock-photos/photos/laptop-keyboard-illuminated-in-red) | `laptop keyboard` · Laptop, Keyboard, Light, Technology, Night | Home strip wide |
| `model-studio` | Light | Laura BC | [Woman Smiles As She Works From Home On Her Laptop](https://www.shopify.com/stock-photos/photos/woman-smiles-as-she-works-from-home-on-her-laptop) | `woman home office` · Woman, Laptop, Home Office, Notebook, Desk | Home spread; About; intermediate hub; journal hero |
| `model-studio` | Dark | Therese Reyes | [Woman Sits In Front Of A Computer And Talks Into A Microphone](https://www.shopify.com/stock-photos/photos/woman-sits-in-front-of-a-computer-and-talks-into-a-microphone) | `recording studio` · Woman, Microphone, Computer, Recording, Podcast | Home spread; About; intermediate hub; journal hero |
| `model-sparkle` | Light | Shopify Photos | [Model Poses With Neon Reflection](https://www.shopify.com/stock-photos/photos/model-poses-with-neon-reflection) | `neon portrait` · Pose, Neon, Woman, Model, Fashion, Glasses, Portrait, Young Woman | My.Club hub; guidebook cover; journal hero |
| `model-sparkle` | Dark | Samantha Hurley | [A Model Smiles Through A Shower Of Confetti](https://www.shopify.com/stock-photos/photos/a-model-smiles-through-a-shower-of-confetti) | `disco` · Model, Smile, Confetti, Party, Glamour | My.Club hub; guidebook cover; journal hero |
| `coffee` | Light | Farah | [Laptop On The White Desk Of A Home Office](https://www.shopify.com/stock-photos/photos/laptop-on-the-white-desk-of-a-home-office) | `home office desk` · Desk, Laptop, Coffee, Notebook, Home Office | About gallery; journal hero |
| `coffee` | Dark | Tomáš Hustoles | [Flatlay Of Coffee And Computer On Wooden Surface](https://www.shopify.com/stock-photos/photos/flatlay-of-coffee-and-computer-on-wooden-surface) | `coffee laptop` · Coffee, Laptop, Keyboard, Desk, Flatlay | About gallery; journal hero |
| `desk` | Light | Farah | [A Clean Desk Setup For Success](https://www.shopify.com/stock-photos/photos/a-clean-desk-setup-for-success) | `desk setup` · Desk, Computer, Keyboard, Coffee, Workspace | Profile hero; About; journal hero |
| `desk` | Dark | Tomáš Hustoles | [Home Office Lit By Computer Monitors](https://www.shopify.com/stock-photos/photos/home-office-lit-by-computer-monitors) | `woman desk lamp` · Desk, Monitor, Laptop, Keyboard, Night, Office | Profile hero; About; journal hero |

## Quality checks

- 20 source photographs, all distinct between light and dark and across stems, all from
  Burst by Shopify under the same commercial-use licence.
- Full visual review of the downloaded originals and all four generated crops per stem
  (desktop/mobile × light/dark). One mobile crop (`model-sparkle`, light) needed an explicit
  focal point so the face stays centred; that override lives in `_build/build_images.mjs`.
- All images are non-nude, adult, fully non-explicit stock photography. No watermarks,
  stock-site credits or third-party logos appear in the shipped frames.
- Generated files: 10 stems × 4 frames × 3 formats = 120 local files in
  `mandys-house/assets/images/lifestyle/`. No external image URLs are used in templates.
