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

## Pages and images used

Every published page that renders one of the content photographs above is listed here. The
table covers the ten lifestyle stems only; the site logo, favicons, app icons and Open Graph
card are interface or sharing assets rather than page photography.

- **140 pages** display at least one lifestyle photograph: 1 home page, 2 About pages, 1
  guidebook, 1 guides index, 5 guide hubs, 1 roundups index, 21 journal index or thread
  pages and 108 journal articles.
- **Frames:** every stem in the table serves two distinct local photographs — the light
  frame (`<stem>.jpg`) and the dark frame (`<stem>-dark.jpg`) — plus their 3:4 mobile crops
  (`<stem>-mobile.jpg` and `<stem>-mobile-dark.jpg`). Each frame also has `.avif` and
  `.webp` siblings. The table lists the desktop light and dark JPEG stems; all four
  responsive frames are loaded from `mandys-house/assets/images/lifestyle/`.
- **Alt text:** light and dark frames use their own descriptions (`alt_dark` in the
  picture include), and the painter swaps the alt text with the theme.
- **Journal cards** use decorative empty alt text because the adjacent card title and
  excerpt carry the meaning; article lead photographs and all other slots use descriptive
  alt text.
- All other site pages — guide detail pages, resources, tools, topics, legal and trust
  pages, search, archive and the 404 page — do not render any of the lifestyle photographs.

| Page | URL | Type | Light frames used | Dark frames used | Placement / notes |
|---|---|---|---|---|---|
| Honest guides for new Stripchat models | `/` | Home | `heels.jpg`, `model-pink.jpg`, `model-bw.jpg`, `accessories.jpg`, `model-red.jpg`, `heels-wide.jpg`, `model-studio.jpg` | `heels-dark.jpg`, `model-pink-dark.jpg`, `model-bw-dark.jpg`, `accessories-dark.jpg`, `model-red-dark.jpg`, `heels-wide-dark.jpg`, `model-studio-dark.jpg` | heels: Hero image; model-pink: Home strip: a repeatable routine; model-bw: Home strip: one clear look; accessories: Home strip: details that read; model-red: Home strip: ready for the lens; heels-wide: Home strip: the whole setup; model-studio: House-style spread |
| About Mandy’s House | `/about/` | About | `model-studio.jpg`, `model-red.jpg`, `desk.jpg`, `heels.jpg`, `accessories.jpg` | `model-studio-dark.jpg`, `model-red-dark.jpg`, `desk-dark.jpg`, `heels-dark.jpg`, `accessories-dark.jpg` | model-studio: Hero portrait; model-red: Page band; desk: People card portrait; heels: House gallery; accessories: House gallery |
| Stephen “KINK” Wilde, founder of Mandy’s House | `/about/stephen/` | Profile | `desk.jpg`, `coffee.jpg`, `accessories.jpg`, `heels.jpg` | `desk-dark.jpg`, `coffee-dark.jpg`, `accessories-dark.jpg`, `heels-dark.jpg` | desk: Profile portrait; coffee: House gallery; accessories: House gallery; heels: House gallery |
| The guidebook: every guide at a glance | `/guidebook/` | Guidebook | `model-sparkle.jpg`, `model-pink.jpg` | `model-sparkle-dark.jpg`, `model-pink-dark.jpg` | model-sparkle: Cover plate; model-pink: Cover plate |
| Stripchat guides in reading order | `/guides/` | Guides index | `model-bw.jpg` | `model-bw-dark.jpg` | model-bw: Hero image |
| Starter guides: new to Stripchat | `/guides/starter/` | Guide hub | `model-pink.jpg` | `model-pink-dark.jpg` | model-pink: Hub hero |
| Intermediate Stripchat guides | `/guides/intermediate/` | Guide hub | `model-studio.jpg` | `model-studio-dark.jpg` | model-studio: Hub hero |
| Advanced Stripchat guides | `/guides/advanced/` | Guide hub | `model-red.jpg` | `model-red-dark.jpg` | model-red: Hub hero |
| Staying safe — online and in person | `/guides/staying-safe/` | Guide hub | `model-red.jpg` | `model-red-dark.jpg` | model-red: Hub hero |
| My.Club Guides for Stripchat Models | `/guides/myclub/` | Guide hub | `model-sparkle.jpg` | `model-sparkle-dark.jpg` | model-sparkle: Hub hero |
| Stripchat monthly roundups | `/roundups/` | Roundups index | `coffee.jpg` | `coffee-dark.jpg` | coffee: Hub hero |
| Stripchat journal for models | `/news/` | Journal index | `model-red.jpg`, `model-pink.jpg`, `desk.jpg`, `coffee.jpg`, `accessories.jpg`, `heels.jpg`, `model-sparkle.jpg`, `model-studio.jpg`, `model-bw.jpg` | `model-red-dark.jpg`, `model-pink-dark.jpg`, `desk-dark.jpg`, `coffee-dark.jpg`, `accessories-dark.jpg`, `heels-dark.jpg`, `model-sparkle-dark.jpg`, `model-studio-dark.jpg`, `model-bw-dark.jpg` | Hero, lead story and article card thumbnails |
| Page 2 of 10: Stripchat journal for models | `/news/page/2/` | Journal index | `model-red.jpg`, `accessories.jpg`, `heels.jpg`, `model-sparkle.jpg`, `model-studio.jpg`, `model-bw.jpg`, `model-pink.jpg`, `desk.jpg`, `coffee.jpg` | `model-red-dark.jpg`, `accessories-dark.jpg`, `heels-dark.jpg`, `model-sparkle-dark.jpg`, `model-studio-dark.jpg`, `model-bw-dark.jpg`, `model-pink-dark.jpg`, `desk-dark.jpg`, `coffee-dark.jpg` | Article card thumbnails |
| Page 3 of 10: Stripchat journal for models | `/news/page/3/` | Journal index | `model-red.jpg`, `model-sparkle.jpg`, `model-studio.jpg`, `model-bw.jpg`, `model-pink.jpg`, `desk.jpg`, `coffee.jpg`, `accessories.jpg`, `heels.jpg` | `model-red-dark.jpg`, `model-sparkle-dark.jpg`, `model-studio-dark.jpg`, `model-bw-dark.jpg`, `model-pink-dark.jpg`, `desk-dark.jpg`, `coffee-dark.jpg`, `accessories-dark.jpg`, `heels-dark.jpg` | Article card thumbnails |
| Page 4 of 10: Stripchat journal for models | `/news/page/4/` | Journal index | `model-red.jpg`, `model-bw.jpg`, `model-pink.jpg`, `desk.jpg`, `coffee.jpg`, `accessories.jpg`, `heels.jpg`, `model-sparkle.jpg`, `model-studio.jpg` | `model-red-dark.jpg`, `model-bw-dark.jpg`, `model-pink-dark.jpg`, `desk-dark.jpg`, `coffee-dark.jpg`, `accessories-dark.jpg`, `heels-dark.jpg`, `model-sparkle-dark.jpg`, `model-studio-dark.jpg` | Article card thumbnails |
| Page 5 of 10: Stripchat journal for models | `/news/page/5/` | Journal index | `model-red.jpg`, `coffee.jpg`, `accessories.jpg`, `model-bw.jpg`, `heels.jpg`, `model-sparkle.jpg`, `model-studio.jpg`, `model-pink.jpg`, `desk.jpg` | `model-red-dark.jpg`, `coffee-dark.jpg`, `accessories-dark.jpg`, `model-bw-dark.jpg`, `heels-dark.jpg`, `model-sparkle-dark.jpg`, `model-studio-dark.jpg`, `model-pink-dark.jpg`, `desk-dark.jpg` | Article card thumbnails |
| Page 6 of 10: Stripchat journal for models | `/news/page/6/` | Journal index | `model-red.jpg`, `heels.jpg`, `model-sparkle.jpg`, `model-studio.jpg`, `model-bw.jpg`, `model-pink.jpg`, `desk.jpg`, `coffee.jpg`, `accessories.jpg` | `model-red-dark.jpg`, `heels-dark.jpg`, `model-sparkle-dark.jpg`, `model-studio-dark.jpg`, `model-bw-dark.jpg`, `model-pink-dark.jpg`, `desk-dark.jpg`, `coffee-dark.jpg`, `accessories-dark.jpg` | Article card thumbnails |
| Page 7 of 10: Stripchat journal for models | `/news/page/7/` | Journal index | `model-red.jpg`, `model-bw.jpg`, `model-pink.jpg`, `desk.jpg`, `coffee.jpg`, `accessories.jpg`, `heels.jpg`, `model-sparkle.jpg`, `model-studio.jpg` | `model-red-dark.jpg`, `model-bw-dark.jpg`, `model-pink-dark.jpg`, `desk-dark.jpg`, `coffee-dark.jpg`, `accessories-dark.jpg`, `heels-dark.jpg`, `model-sparkle-dark.jpg`, `model-studio-dark.jpg` | Article card thumbnails |
| Page 8 of 10: Stripchat journal for models | `/news/page/8/` | Journal index | `model-red.jpg`, `model-pink.jpg`, `desk.jpg`, `coffee.jpg`, `accessories.jpg`, `heels.jpg`, `model-sparkle.jpg`, `model-studio.jpg`, `model-bw.jpg` | `model-red-dark.jpg`, `model-pink-dark.jpg`, `desk-dark.jpg`, `coffee-dark.jpg`, `accessories-dark.jpg`, `heels-dark.jpg`, `model-sparkle-dark.jpg`, `model-studio-dark.jpg`, `model-bw-dark.jpg` | Article card thumbnails |
| Page 9 of 10: Stripchat journal for models | `/news/page/9/` | Journal index | `model-red.jpg`, `accessories.jpg`, `heels.jpg`, `model-sparkle.jpg`, `model-studio.jpg`, `model-bw.jpg`, `model-pink.jpg`, `desk.jpg`, `coffee.jpg` | `model-red-dark.jpg`, `accessories-dark.jpg`, `heels-dark.jpg`, `model-sparkle-dark.jpg`, `model-studio-dark.jpg`, `model-bw-dark.jpg`, `model-pink-dark.jpg`, `desk-dark.jpg`, `coffee-dark.jpg` | Article card thumbnails |
| Page 10 of 10: Stripchat journal for models | `/news/page/10/` | Journal index | `model-red.jpg`, `model-studio.jpg`, `model-bw.jpg` | `model-red-dark.jpg`, `model-studio-dark.jpg`, `model-bw-dark.jpg` | Article card thumbnails |
| Stripchat content ideas | `/news/category/content/` | Journal thread | `model-pink.jpg`, `desk.jpg`, `coffee.jpg`, `accessories.jpg`, `heels.jpg`, `model-sparkle.jpg`, `model-studio.jpg`, `model-red.jpg`, `model-bw.jpg` | `model-pink-dark.jpg`, `desk-dark.jpg`, `coffee-dark.jpg`, `accessories-dark.jpg`, `heels-dark.jpg`, `model-sparkle-dark.jpg`, `model-studio-dark.jpg`, `model-red-dark.jpg`, `model-bw-dark.jpg` | Article card thumbnails |
| Page 2 of 2: Stripchat content ideas | `/news/category/content/page/2/` | Journal thread | `accessories.jpg`, `heels.jpg`, `model-sparkle.jpg`, `model-studio.jpg`, `model-red.jpg` | `accessories-dark.jpg`, `heels-dark.jpg`, `model-sparkle-dark.jpg`, `model-studio-dark.jpg`, `model-red-dark.jpg` | Article card thumbnails |
| Stripchat monetisation and tokens | `/news/category/monetisation/` | Journal thread | `model-bw.jpg`, `model-pink.jpg`, `desk.jpg`, `coffee.jpg`, `accessories.jpg`, `heels.jpg`, `model-sparkle.jpg`, `model-studio.jpg`, `model-red.jpg` | `model-bw-dark.jpg`, `model-pink-dark.jpg`, `desk-dark.jpg`, `coffee-dark.jpg`, `accessories-dark.jpg`, `heels-dark.jpg`, `model-sparkle-dark.jpg`, `model-studio-dark.jpg`, `model-red-dark.jpg` | Article card thumbnails |
| Page 2 of 3: Stripchat monetisation and tokens | `/news/category/monetisation/page/2/` | Journal thread | `coffee.jpg`, `accessories.jpg`, `heels.jpg`, `model-sparkle.jpg`, `model-studio.jpg`, `model-red.jpg`, `model-bw.jpg`, `model-pink.jpg`, `desk.jpg` | `coffee-dark.jpg`, `accessories-dark.jpg`, `heels-dark.jpg`, `model-sparkle-dark.jpg`, `model-studio-dark.jpg`, `model-red-dark.jpg`, `model-bw-dark.jpg`, `model-pink-dark.jpg`, `desk-dark.jpg` | Article card thumbnails |
| Page 3 of 3: Stripchat monetisation and tokens | `/news/category/monetisation/page/3/` | Journal thread | `model-sparkle.jpg`, `model-studio.jpg`, `model-red.jpg`, `model-bw.jpg`, `model-pink.jpg`, `desk.jpg`, `coffee.jpg` | `model-sparkle-dark.jpg`, `model-studio-dark.jpg`, `model-red-dark.jpg`, `model-bw-dark.jpg`, `model-pink-dark.jpg`, `desk-dark.jpg`, `coffee-dark.jpg` | Article card thumbnails |
| Stripchat SEO and marketing | `/news/category/seo-and-marketing/` | Journal thread | `accessories.jpg`, `heels.jpg`, `model-sparkle.jpg`, `model-studio.jpg`, `model-red.jpg`, `model-bw.jpg`, `model-pink.jpg`, `desk.jpg`, `coffee.jpg` | `accessories-dark.jpg`, `heels-dark.jpg`, `model-sparkle-dark.jpg`, `model-studio-dark.jpg`, `model-red-dark.jpg`, `model-bw-dark.jpg`, `model-pink-dark.jpg`, `desk-dark.jpg`, `coffee-dark.jpg` | Article card thumbnails |
| Page 2 of 3: Stripchat SEO and marketing | `/news/category/seo-and-marketing/page/2/` | Journal thread | `model-studio.jpg`, `model-red.jpg`, `model-bw.jpg`, `model-pink.jpg`, `desk.jpg`, `coffee.jpg`, `accessories.jpg`, `heels.jpg`, `model-sparkle.jpg` | `model-studio-dark.jpg`, `model-red-dark.jpg`, `model-bw-dark.jpg`, `model-pink-dark.jpg`, `desk-dark.jpg`, `coffee-dark.jpg`, `accessories-dark.jpg`, `heels-dark.jpg`, `model-sparkle-dark.jpg` | Article card thumbnails |
| Page 3 of 3: Stripchat SEO and marketing | `/news/category/seo-and-marketing/page/3/` | Journal thread | `model-pink.jpg`, `desk.jpg`, `coffee.jpg`, `accessories.jpg`, `heels.jpg` | `model-pink-dark.jpg`, `desk-dark.jpg`, `coffee-dark.jpg`, `accessories-dark.jpg`, `heels-dark.jpg` | Article card thumbnails |
| Stripchat tips and tricks | `/news/category/tips-and-tricks/` | Journal thread | `model-sparkle.jpg`, `model-studio.jpg`, `model-red.jpg`, `model-bw.jpg`, `model-pink.jpg`, `desk.jpg`, `coffee.jpg`, `accessories.jpg`, `heels.jpg` | `model-sparkle-dark.jpg`, `model-studio-dark.jpg`, `model-red-dark.jpg`, `model-bw-dark.jpg`, `model-pink-dark.jpg`, `desk-dark.jpg`, `coffee-dark.jpg`, `accessories-dark.jpg`, `heels-dark.jpg` | Article card thumbnails |
| Page 2 of 3: Stripchat tips and tricks | `/news/category/tips-and-tricks/page/2/` | Journal thread | `model-bw.jpg`, `model-pink.jpg`, `desk.jpg`, `coffee.jpg`, `accessories.jpg`, `heels.jpg`, `model-sparkle.jpg`, `model-studio.jpg`, `model-red.jpg` | `model-bw-dark.jpg`, `model-pink-dark.jpg`, `desk-dark.jpg`, `coffee-dark.jpg`, `accessories-dark.jpg`, `heels-dark.jpg`, `model-sparkle-dark.jpg`, `model-studio-dark.jpg`, `model-red-dark.jpg` | Article card thumbnails |
| Page 3 of 3: Stripchat tips and tricks | `/news/category/tips-and-tricks/page/3/` | Journal thread | `coffee.jpg`, `accessories.jpg`, `heels.jpg`, `model-sparkle.jpg`, `model-studio.jpg`, `model-red.jpg`, `model-bw.jpg` | `coffee-dark.jpg`, `accessories-dark.jpg`, `heels-dark.jpg`, `model-sparkle-dark.jpg`, `model-studio-dark.jpg`, `model-red-dark.jpg`, `model-bw-dark.jpg` | Article card thumbnails |
| A 30-minute weekly review for Stripchat models | `/news/a-30-minute-weekly-review-ritual/` | Journal article | `model-studio.jpg` | `model-studio-dark.jpg` | Article lead photograph |
| A beginner's guide to private shows | `/news/a-beginner-s-guide-to-private-shows/` | Journal article | `model-studio.jpg` | `model-studio-dark.jpg` | Article lead photograph |
| Analytics for social: five numbers that matter | `/news/analytics-for-social-five-numbers-that-matter/` | Journal article | `model-red.jpg` | `model-red-dark.jpg` | Article lead photograph |
| Behind-the-scenes content that builds trust | `/news/behind-the-scenes-content-that-builds-trust/` | Journal article | `model-bw.jpg` | `model-bw-dark.jpg` | Article lead photograph |
| Building a 7-day content starter pack | `/news/building-a-7-day-content-starter-pack/` | Journal article | `model-sparkle.jpg` | `model-sparkle-dark.jpg` | Article lead photograph |
| Building a content bank for slow weeks | `/news/building-a-content-bank-for-slow-weeks/` | Journal article | `coffee.jpg` | `coffee-dark.jpg` | Article lead photograph |
| Building a whale-worthy VIP experience | `/news/building-a-whale-worthy-vip-experience/` | Journal article | `coffee.jpg` | `coffee-dark.jpg` | Article lead photograph |
| Building an email list within the rules | `/news/building-an-email-list-within-the-rules/` | Journal article | `model-studio.jpg` | `model-studio-dark.jpg` | Article lead photograph |
| Cheap Stripchat lighting that looks expensive | `/news/a-cheap-lighting-setup-that-looks-expensive/` | Journal article | `model-bw.jpg` | `model-bw-dark.jpg` | Article lead photograph |
| Choosing a searchable Stripchat stage name | `/news/choosing-a-stage-name-that-s-searchable/` | Journal article | `model-bw.jpg` | `model-bw-dark.jpg` | Article lead photograph |
| Clips vs stills: what converts | `/news/clips-vs-stills-what-converts/` | Journal article | `coffee.jpg` | `coffee-dark.jpg` | Article lead photograph |
| Collaborating on content safely | `/news/collaborating-on-content-safely/` | Journal article | `model-studio.jpg` | `model-studio-dark.jpg` | Article lead photograph |
| Content Engine 4: a calendar that lasts | `/news/content-engine-part-4-a-sustainable-posting-calendar/` | Journal article | `heels.jpg` | `heels-dark.jpg` | Article lead photograph |
| Content Engine Part 1: pillars and idea banks | `/news/content-engine-part-1-pillars-and-idea-banks/` | Journal article | `model-red.jpg` | `model-red-dark.jpg` | Article lead photograph |
| Content Engine Part 2: batch shooting for a week | `/news/content-engine-part-2-batch-shooting-for-a-week/` | Journal article | `model-studio.jpg` | `model-studio-dark.jpg` | Article lead photograph |
| Content Engine Part 3: the repurposing matrix | `/news/content-engine-part-3-the-repurposing-matrix/` | Journal article | `model-sparkle.jpg` | `model-sparkle-dark.jpg` | Article lead photograph |
| Cross-posting without looking lazy | `/news/cross-posting-without-looking-lazy/` | Journal article | `accessories.jpg` | `accessories-dark.jpg` | Article lead photograph |
| Cross-promotion etiquette with other models | `/news/cross-promotion-etiquette-with-other-models/` | Journal article | `accessories.jpg` | `accessories-dark.jpg` | Article lead photograph |
| Custom content: pricing your time | `/news/custom-content-pricing-your-time/` | Journal article | `model-pink.jpg` | `model-pink-dark.jpg` | Article lead photograph |
| Discounts that don't devalue you | `/news/discounts-that-don-t-devalue-you/` | Journal article | `heels.jpg` | `heels-dark.jpg` | Article lead photograph |
| First week on Stripchat: approval to first stream | `/news/your-first-week-checklist-from-approval-to-first-stream/` | Journal article | `model-red.jpg` | `model-red-dark.jpg` | Article lead photograph |
| Followers, friends and fans: the difference | `/news/followers-friends-and-fans-the-difference/` | Journal article | `coffee.jpg` | `coffee-dark.jpg` | Article lead photograph |
| Group vs ticket shows: which to run | `/news/group-vs-ticket-shows-which-to-run/` | Journal article | `model-bw.jpg` | `model-bw-dark.jpg` | Article lead photograph |
| Handling leaks of your teasers | `/news/handling-leaks-of-your-teasers/` | Journal article | `model-red.jpg` | `model-red-dark.jpg` | Article lead photograph |
| Hashtags: what works on adult-friendly platforms | `/news/hashtags-what-works-on-adult-friendly-platforms/` | Journal article | `model-red.jpg` | `model-red-dark.jpg` | Article lead photograph |
| How contests actually work (and how to enter) | `/news/how-contests-actually-work-and-how-to-enter/` | Journal article | `desk.jpg` | `desk-dark.jpg` | Article lead photograph |
| How to ask for the follow without begging | `/news/how-to-ask-for-the-follow-without-begging/` | Journal article | `coffee.jpg` | `coffee-dark.jpg` | Article lead photograph |
| How to end a stream so people come back | `/news/how-to-end-a-stream-so-people-come-back/` | Journal article | `model-red.jpg` | `model-red-dark.jpg` | Article lead photograph |
| How to greet lurkers without scaring them off | `/news/how-to-greet-lurkers-without-scaring-them-off/` | Journal article | `heels.jpg` | `heels-dark.jpg` | Article lead photograph |
| How to pick a Stripchat schedule you can keep | `/news/how-to-pick-a-schedule-you-can-actually-keep/` | Journal article | `model-pink.jpg` | `model-pink-dark.jpg` | Article lead photograph |
| How to use the New Model window properly | `/news/how-to-use-the-new-model-window-properly/` | Journal article | `coffee.jpg` | `coffee-dark.jpg` | Article lead photograph |
| Managing big tippers without losing the room | `/news/managing-big-tippers-without-losing-the-room/` | Journal article | `desk.jpg` | `desk-dark.jpg` | Article lead photograph |
| Month one on Stripchat: what to change next | `/news/month-one-what-to-change-next/` | Journal article | `model-sparkle.jpg` | `model-sparkle-dark.jpg` | Article lead photograph |
| Offline tips and Epic goals | `/news/offline-tips-and-epic-goals/` | Journal article | `model-red.jpg` | `model-red-dark.jpg` | Article lead photograph |
| Paid albums: pricing and packaging | `/news/paid-albums-pricing-and-packaging/` | Journal article | `desk.jpg` | `desk-dark.jpg` | Article lead photograph |
| Pricing Psychology 1: anchoring your menu | `/news/pricing-psychology-part-1-anchoring-your-menu/` | Journal article | `coffee.jpg` | `coffee-dark.jpg` | Article lead photograph |
| Pricing Psychology 2: bundles and decoys | `/news/pricing-psychology-part-2-bundles-and-decoys/` | Journal article | `desk.jpg` | `desk-dark.jpg` | Article lead photograph |
| Pricing Psychology 3: goal design | `/news/pricing-psychology-part-3-goal-design-and-reward-framing/` | Journal article | `model-pink.jpg` | `model-pink-dark.jpg` | Article lead photograph |
| Pricing Psychology 4: private pricing | `/news/pricing-psychology-part-4-private-show-pricing-per-minute/` | Journal article | `model-bw.jpg` | `model-bw-dark.jpg` | Article lead photograph |
| Pricing Psychology 5: Fan Club tiers | `/news/pricing-psychology-part-5-fan-club-tier-economics/` | Journal article | `model-red.jpg` | `model-red-dark.jpg` | Article lead photograph |
| Raising prices without losing regulars | `/news/raising-prices-without-losing-regulars/` | Journal article | `model-studio.jpg` | `model-studio-dark.jpg` | Article lead photograph |
| Reading demand signals from chat | `/news/reading-demand-signals-from-chat/` | Journal article | `desk.jpg` | `desk-dark.jpg` | Article lead photograph |
| Reading your Stripchat earnings page | `/news/reading-your-earnings-page-for-the-first-time/` | Journal article | `desk.jpg` | `desk-dark.jpg` | Article lead photograph |
| Reddit for Stripchat models: niche communities | `/news/reddit-finding-your-niche-communities/` | Journal article | `model-pink.jpg` | `model-pink-dark.jpg` | Article lead photograph |
| Referral income: worth it or not | `/news/referral-income-worth-it-or-not/` | Journal article | `model-studio.jpg` | `model-studio-dark.jpg` | Article lead photograph |
| Refresh your profile every quarter | `/news/refresh-your-profile-every-quarter/` | Journal article | `model-studio.jpg` | `model-studio-dark.jpg` | Article lead photograph |
| Scheduling tools for creators | `/news/scheduling-tools-for-creators/` | Journal article | `heels.jpg` | `heels-dark.jpg` | Article lead photograph |
| Seasonal content ideas | `/news/seasonal-content-ideas/` | Journal article | `desk.jpg` | `desk-dark.jpg` | Article lead photograph |
| Seasonal marketing: holidays and events | `/news/seasonal-marketing-holidays-and-events/` | Journal article | `model-sparkle.jpg` | `model-sparkle-dark.jpg` | Article lead photograph |
| Seasonal pricing experiments | `/news/seasonal-pricing-experiments/` | Journal article | `heels.jpg` | `heels-dark.jpg` | Article lead photograph |
| SEO & Marketing 10: collaborations | `/news/seo-marketing-part-10-collaborations-as-a-discovery-channel/` | Journal article | `heels.jpg` | `heels-dark.jpg` | Article lead photograph |
| SEO & Marketing 11: shadowbans | `/news/seo-marketing-part-11-avoiding-shadowban-and-spam-traps/` | Journal article | `accessories.jpg` | `accessories-dark.jpg` | Article lead photograph |
| SEO & Marketing 12: a 90-day plan | `/news/seo-marketing-part-12-the-90-day-seo-action-plan/` | Journal article | `coffee.jpg` | `coffee-dark.jpg` | Article lead photograph |
| SEO & Marketing 1: how discovery works | `/news/seo-marketing-part-1-how-discovery-works-on-stripchat/` | Journal article | `heels.jpg` | `heels-dark.jpg` | Article lead photograph |
| SEO & Marketing 2: keywords viewers search | `/news/seo-marketing-part-2-choosing-keywords-viewers-actually-sear/` | Journal article | `accessories.jpg` | `accessories-dark.jpg` | Article lead photograph |
| SEO & Marketing 3: a bio that converts | `/news/seo-marketing-part-3-writing-a-bio-that-ranks-and-converts/` | Journal article | `coffee.jpg` | `coffee-dark.jpg` | Article lead photograph |
| SEO & Marketing 4: tags and categories | `/news/seo-marketing-part-4-tags-topics-and-categories-done-right/` | Journal article | `desk.jpg` | `desk-dark.jpg` | Article lead photograph |
| SEO & Marketing 5: a link-in-bio that clicks | `/news/seo-marketing-part-5-building-a-link-in-bio-that-clicks/` | Journal article | `model-pink.jpg` | `model-pink-dark.jpg` | Article lead photograph |
| SEO & Marketing 6: platform playbooks | `/news/seo-marketing-part-6-social-platform-playbooks/` | Journal article | `model-bw.jpg` | `model-bw-dark.jpg` | Article lead photograph |
| SEO & Marketing 7: one shoot, ten posts | `/news/seo-marketing-part-7-repurposing-one-shoot-into-ten-posts/` | Journal article | `model-red.jpg` | `model-red-dark.jpg` | Article lead photograph |
| SEO & Marketing 8: calendars that last | `/news/seo-marketing-part-8-content-calendars-that-don-t-burn-you-o/` | Journal article | `model-studio.jpg` | `model-studio-dark.jpg` | Article lead photograph |
| SEO & Marketing 9: measuring what works | `/news/seo-marketing-part-9-measuring-what-marketing-actually-works/` | Journal article | `model-sparkle.jpg` | `model-sparkle-dark.jpg` | Article lead photograph |
| Setting your first Stripchat Goal | `/news/setting-your-first-goal-and-a-realistic-amount/` | Journal article | `desk.jpg` | `desk-dark.jpg` | Article lead photograph |
| Social proof: using milestones honestly | `/news/social-proof-using-milestones-honestly/` | Journal article | `desk.jpg` | `desk-dark.jpg` | Article lead photograph |
| Stripchat gallery checklist: 5 photos and 1 video | `/news/the-gallery-checklist-5-photos-1-video/` | Journal article | `accessories.jpg` | `accessories-dark.jpg` | Article lead photograph |
| Stripchat monetisation review: what to change | `/news/monetisation-review-what-to-change/` | Journal article | `model-bw.jpg` | `model-bw-dark.jpg` | Article lead photograph |
| Stripchat privacy settings to lock before day one | `/news/privacy-settings-to-lock-before-day-one/` | Journal article | `accessories.jpg` | `accessories-dark.jpg` | Article lead photograph |
| Stripchat tip menu mistakes that cost you money | `/news/tip-menu-mistakes-that-quietly-cost-you-money/` | Journal article | `coffee.jpg` | `coffee-dark.jpg` | Article lead photograph |
| StripScore vs StripPoints vs contests | `/news/stripscore-vs-strippoints-vs-contests-what-s-the-difference/` | Journal article | `model-bw.jpg` | `model-bw-dark.jpg` | Article lead photograph |
| Subscription vs one-off: the trade-off | `/news/subscription-vs-one-off-the-trade-off/` | Journal article | `model-sparkle.jpg` | `model-sparkle-dark.jpg` | Article lead photograph |
| Testing one price change at a time | `/news/testing-one-price-change-at-a-time/` | Journal article | `model-red.jpg` | `model-red-dark.jpg` | Article lead photograph |
| The 3-tier menu that fits any niche | `/news/the-3-tier-menu-that-fits-any-niche/` | Journal article | `model-sparkle.jpg` | `model-sparkle-dark.jpg` | Article lead photograph |
| The 5-minute pre-stream test before you go live | `/news/the-5-minute-pre-stream-test-that-prevents-disasters/` | Journal article | `model-sparkle.jpg` | `model-sparkle-dark.jpg` | Article lead photograph |
| The 7 profile fields that move StripScore most | `/news/the-7-profile-fields-that-move-stripscore-most/` | Journal article | `model-bw.jpg` | `model-bw-dark.jpg` | Article lead photograph |
| The 80/20 rule for promo vs value | `/news/the-80-20-rule-for-promo-vs-value/` | Journal article | `accessories.jpg` | `accessories-dark.jpg` | Article lead photograph |
| The anatomy of a high-click profile photo | `/news/the-anatomy-of-a-high-click-profile-photo/` | Journal article | `heels.jpg` | `heels-dark.jpg` | Article lead photograph |
| The economics of a 1,000-token goal | `/news/the-economics-of-a-1-000-token-goal/` | Journal article | `coffee.jpg` | `coffee-dark.jpg` | Article lead photograph |
| The ethics of urgency and scarcity | `/news/the-ethics-of-urgency-and-scarcity/` | Journal article | `coffee.jpg` | `coffee-dark.jpg` | Article lead photograph |
| The hidden cost of free requests | `/news/the-hidden-cost-of-free-requests/` | Journal article | `model-pink.jpg` | `model-pink-dark.jpg` | Article lead photograph |
| The honest truth about month-one income | `/news/the-honest-truth-about-month-one-income/` | Journal article | `model-red.jpg` | `model-red-dark.jpg` | Article lead photograph |
| The long tail: evergreen content | `/news/the-long-tail-evergreen-content-that-keeps-giving/` | Journal article | `heels.jpg` | `heels-dark.jpg` | Article lead photograph |
| The menu audit: cutting dead items | `/news/the-menu-audit-cutting-dead-items/` | Journal article | `model-studio.jpg` | `model-studio-dark.jpg` | Article lead photograph |
| The one-sentence Stripchat bio formula | `/news/the-one-sentence-bio-formula-that-clarifies-your-offer/` | Journal article | `accessories.jpg` | `accessories-dark.jpg` | Article lead photograph |
| The profile refresh checklist | `/news/the-profile-refresh-checklist/` | Journal article | `accessories.jpg` | `accessories-dark.jpg` | Article lead photograph |
| The psychology of round numbers | `/news/the-psychology-of-round-numbers/` | Journal article | `model-sparkle.jpg` | `model-sparkle-dark.jpg` | Article lead photograph |
| The Stripchat teaser-to-profile funnel | `/news/the-teaser-to-profile-funnel/` | Journal article | `model-pink.jpg` | `model-pink-dark.jpg` | Article lead photograph |
| The teaser length that works | `/news/the-teaser-length-that-works/` | Journal article | `model-sparkle.jpg` | `model-sparkle-dark.jpg` | Article lead photograph |
| The three metrics to check after every stream | `/news/the-three-metrics-to-check-after-every-stream/` | Journal article | `model-studio.jpg` | `model-studio-dark.jpg` | Article lead photograph |
| Token-to-cash: pricing with real money | `/news/token-to-cash-pricing-with-real-money/` | Journal article | `model-bw.jpg` | `model-bw-dark.jpg` | Article lead photograph |
| Upselling after a good moment | `/news/upselling-after-a-good-moment/` | Journal article | `accessories.jpg` | `accessories-dark.jpg` | Article lead photograph |
| What revenue per hour really means for your rank | `/news/what-revenue-per-hour-really-means-for-your-rank/` | Journal article | `model-red.jpg` | `model-red-dark.jpg` | Article lead photograph |
| When to post vs when to go live | `/news/when-to-post-vs-when-to-go-live/` | Journal article | `model-sparkle.jpg` | `model-sparkle-dark.jpg` | Article lead photograph |
| When to run a sale (and when not to) | `/news/when-to-run-a-sale-and-when-not-to/` | Journal article | `accessories.jpg` | `accessories-dark.jpg` | Article lead photograph |
| When to say no on Stripchat: boundary scripts | `/news/when-to-say-no-scripts-for-awkward-requests/` | Journal article | `model-sparkle.jpg` | `model-sparkle-dark.jpg` | Article lead photograph |
| Why 'I'm live' posts underperform | `/news/why-i-m-live-posts-underperform/` | Journal article | `desk.jpg` | `desk-dark.jpg` | Article lead photograph |
| Why 'tip for tip' gimmicks fade | `/news/why-tip-for-tip-gimmicks-fade/` | Journal article | `accessories.jpg` | `accessories-dark.jpg` | Article lead photograph |
| Why audio beats camera on Stripchat | `/news/why-audio-matters-more-than-your-camera/` | Journal article | `model-pink.jpg` | `model-pink-dark.jpg` | Article lead photograph |
| Why cheap privates hurt your rating | `/news/why-cheap-privates-hurt-your-rating/` | Journal article | `heels.jpg` | `heels-dark.jpg` | Article lead photograph |
| Why consistency beats virality | `/news/why-consistency-beats-virality/` | Journal article | `model-pink.jpg` | `model-pink-dark.jpg` | Article lead photograph |
| Why multistreaming can hurt your quality | `/news/why-multistreaming-can-hurt-your-quality/` | Journal article | `model-pink.jpg` | `model-pink-dark.jpg` | Article lead photograph |
| Why your first Stripchat stream should be short | `/news/why-your-first-stream-should-be-short-and-what-to-do-in-it/` | Journal article | `model-studio.jpg` | `model-studio-dark.jpg` | Article lead photograph |
| Writing captions that get clicks | `/news/writing-captions-that-get-clicks/` | Journal article | `desk.jpg` | `desk-dark.jpg` | Article lead photograph |
| X/Twitter threads that convert | `/news/x-twitter-threads-that-convert/` | Journal article | `model-bw.jpg` | `model-bw-dark.jpg` | Article lead photograph |
| Your first chargeback scare: what to know | `/news/your-first-chargeback-scare-what-to-know/` | Journal article | `heels.jpg` | `heels-dark.jpg` | Article lead photograph |
| Your first collaboration: how to prepare | `/news/your-first-collaboration-how-to-prepare/` | Journal article | `model-bw.jpg` | `model-bw-dark.jpg` | Article lead photograph |
| Your first Stripchat Fan Club tier | `/news/your-first-fan-club-tier-what-to-include/` | Journal article | `heels.jpg` | `heels-dark.jpg` | Article lead photograph |
| Your revenue mix target for month three | `/news/your-revenue-mix-target-for-month-three/` | Journal article | `model-pink.jpg` | `model-pink-dark.jpg` | Article lead photograph |
| Your visual identity across platforms | `/news/your-visual-identity-across-platforms/` | Journal article | `model-pink.jpg` | `model-pink-dark.jpg` | Article lead photograph |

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
