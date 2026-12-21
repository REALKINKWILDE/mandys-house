# Photography sources and licensing

Mandy’s House uses **30 lifestyle image stems** — 10 core stems for the home page, About,
profile, guidebook, hubs and roundups, plus 20 journal stems for the articles and their card
grids. Each stem has a separate **light** photograph and **dark** photograph. The site serves
local copies only: no image is hotlinked or loaded from a third-party CDN. This file records
where every photograph came from, its licence, the search term that found it and how it was
checked.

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
  Jekyll `_includes/picture.html` include references locally. The 10 core stems and 20
  journal stems are listed in the credits register below.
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

All 60 source photographs were cleared for commercial use, cropping and modification and
need no visible on-site attribution. Photographers are credited below as a courtesy.

- **56 photographs:** Burst by Shopify, Burst Some Rights Reserved — free for commercial
  and non-commercial use, adaptation and cropping allowed, no attribution required, no
  resale of unaltered photos as stock. Terms:
  <https://www.shopify.com/stock-photos/legal/terms> · licence:
  <https://www.shopify.com/stock-photos/licenses/shopify-some-rights-reserved>.
- **3 photographs:** Burst by Shopify, CC0 — free commercial use, no attribution required.
  Licence: <https://www.shopify.com/stock-photos/licenses/creative-commons>.
- **1 photograph:** ISO Republic CC0, “Hacker at Desk” by Tookapic — free commercial use,
  no attribution required. Terms: <https://isorepublic.com/license/>.

Stock models are models, not Mandy’s House clients, staff or readers; captions do not imply
endorsement or a testimonial.

## Credits register

Accessed and checked 18 December 2026. Rows are grouped by stem: 10 core stems first, then
the 20 journal stems.

| Stem | Theme | Photographer | Source title and page | Licence | Search tag / source tags | Used on |
|---|---|---|---|---|---|---|
| `heels` | Light | Sarah Pflug | [Woman Recording Podcast At Mic](https://www.shopify.com/stock-photos/photos/woman-recording-podcast-at-mic) | Burst Some Rights Reserved | `podcast` · Woman, Smile, Blonde, Leader, Talking, Business, Recording, Headphones | Home hero; About gallery; profile gallery |
| `heels` | Dark | Shopify Photos | [High Fashion With Neon](https://www.shopify.com/stock-photos/photos/high-fashion-with-neon) | Burst Some Rights Reserved | `neon portrait` · Neon, Woman, White, Model, Cross, Fashion, Fur Coat, Young Woman, Black Woman | Home hero; About gallery; profile gallery |
| `model-pink` | Light | THERESE REYES | [Woman Works At Her Desk With A Laptop](https://www.shopify.com/stock-photos/photos/woman-works-at-her-desk-with-a-laptop) | Burst Some Rights Reserved | `woman home office` · Women, Laptop, Computer, Keyboard, Technology, Office, Desk, Home Office, Business, Young adult | Home strip; guidebook cover; starter hub |
| `model-pink` | Dark | THERESE REYES | [Woman Works On Bright Computer Screens](https://burst.shopify.com/stock-photos/photos/woman-works-on-bright-computer-screens) | Burst Some Rights Reserved | `woman computer dark` · Women, Computer, Keyboard, Technology, Home Office, Business, Office, Desk, Young adult | Home strip; guidebook cover; starter hub |
| `model-bw` | Light | Sarah Pflug | [Woman Adjusting Headphones At Mic](https://www.shopify.com/stock-photos/photos/woman-adjusting-headphones-at-mic) | Burst Some Rights Reserved | `podcast` · Women, Business, Professional, Microphone, Business woman, Sound, Headphones | Home strip; guides index hero |
| `model-bw` | Dark | Laura BC | [Dark Portrait Of Woman With Her Eyes Closed](https://burst.shopify.com/stock-photos/photos/dark-portrait-of-woman-with-her-eyes-closed) | Burst Some Rights Reserved | `dark portrait` · Women, Hands, Fashion, Portraits, Emotion, Dark, Young adult, Mental Health | Home strip; guides index hero |
| `accessories` | Light | Henry Geddes | [Getting Ready In Style Flatlay](https://www.shopify.com/stock-photos/photos/getting-ready-in-style-flatlay) | Burst Some Rights Reserved | `getting ready` · Accessories, Makeup, Beauty, Cosmetics, Morning | Home strip; About gallery; profile gallery |
| `accessories` | Dark | Avelino Calvar Martinez | [Black Tilted Microphone And A Computer Keyboard](https://burst.shopify.com/stock-photos/photos/black-tilted-microphone-and-a-computer-keyboard) | Burst Some Rights Reserved | `podcast` · Technology, Computer, Keyboard, Microphone, Backgrounds | Home strip; About gallery; profile gallery |
| `model-red` | Light | Farah | [Smiling Photographer](https://www.shopify.com/stock-photos/photos/smiling-photographer) | Burst Some Rights Reserved | `camera woman` · Camera, Person, Fashion, Photo Shoot, Photographer | Home strip; About hero band; safety hub; advanced hub; news hub hero |
| `model-red` | Dark | Shopify Photos | [Red On Red Fashion](https://burst.shopify.com/stock-photos/photos/red-on-red-fashion) | Burst Some Rights Reserved | `red light` · Women, Fashion, Red, Light, Models, Young adult | Home strip; About hero band; safety hub; advanced hub; news hub hero |
| `heels-wide` | Light | Matthew Henry | [In Home Camera Set Up](https://www.shopify.com/stock-photos/photos/in-home-camera-set-up) | Burst Some Rights Reserved | `photo shoot` · Camera, Wallpapers | Home strip wide |
| `heels-wide` | Dark | Matthew Henry | [Laptop Keyboard Illuminated In Red](https://burst.shopify.com/stock-photos/photos/laptop-keyboard-illuminated-in-red) | Burst Some Rights Reserved | `laptop keyboard` · Laptop, Computer, Keyboard, Technology, Business, Office, Light, Electronics | Home strip wide |
| `model-studio` | Light | Laura BC | [Women Smiles As She Works From Home On Her Laptop](https://www.shopify.com/stock-photos/photos/women-smiles-as-she-works-from-home-on-her-laptop) | Burst Some Rights Reserved | `woman home office` · Women, Business, Professional, Calendar, Laptop, Computer, Keyboard, Technology, Office, Desk, Home Office, Happy, Smile, Young adult, Home decor | Home spread; About hero portrait; intermediate hub |
| `model-studio` | Dark | THERESE REYES | [Woman Sits In Front Of A Computer And Talks Into A Microphone](https://burst.shopify.com/stock-photos/photos/woman-sits-in-front-of-a-computer-and-talks-into-a-microphone) | Burst Some Rights Reserved | `recording studio` · Women, Home Office, Business, Office, Microphone, Meetings, Presentation, Young adult | Home spread; About hero portrait; intermediate hub |
| `model-sparkle` | Light | Shopify Photos | [Model Poses With Neon Reflection](https://www.shopify.com/stock-photos/photos/model-poses-with-neon-reflection) | Burst Some Rights Reserved | `neon portrait` · Pose, Neon, Woman, Model, Fashion, Glasses, Portrait, Young Woman | My.Club hub; guidebook cover |
| `model-sparkle` | Dark | Samantha Hurley | [A Model Smiles Through A Shower Of Confetti](https://burst.shopify.com/stock-photos/photos/a-model-smiles-through-a-shower-of-confetti) | Burst Some Rights Reserved | `disco` · Fashion, Yellow, Celebrate, Models, Parties | My.Club hub; guidebook cover |
| `coffee` | Light | Farah | [Laptop On A The White Desk Of A Home Office](https://www.shopify.com/stock-photos/photos/laptop-on-a-the-white-desk-of-a-home-office) | Burst Some Rights Reserved | `home office desk` · Laptop, Computer, Keyboard, Office, Desk, Home Office, Business, Home decor, Tablets | About gallery; profile gallery; roundups hub |
| `coffee` | Dark | Tomáš Hustoles | [Flatlay Of Coffee And Computer On Wooden Surface](https://burst.shopify.com/stock-photos/photos/flatlay-of-coffee-and-computer-on-wooden-surface) | Burst Some Rights Reserved | `coffee laptop` · Tea, Laptop, Computer, Keyboard, Office, Desk, Home Office, Business, Flatlay | About gallery; profile gallery; roundups hub |
| `desk` | Light | Farah | [A Clean Desk Setup For Success](https://www.shopify.com/stock-photos/photos/a-clean-desk-setup-for-success) | Burst Some Rights Reserved | `desk setup` · Planning, Office, Desk, Home Office, Business | Profile hero; About people card |
| `desk` | Dark | Tomáš Hustoles | [Home Office Lit By Computer Monitors](https://burst.shopify.com/stock-photos/photos/home-office-lit-by-computer-monitors) | Burst Some Rights Reserved | `woman desk lamp` · Tea, Laptop, Computer, Keyboard, Office, Desk, Home Office, Business, Flatlay | Profile hero; About people card |
| `article-01` | Light | Avelino Calvar Martinez | [Man Sits In Front Of A Black Microphone And His Laptop](https://www.shopify.com/stock-photos/photos/man-sits-in-front-of-a-black-microphone-and-his-laptop) | Burst Some Rights Reserved | `podcast` · He, Him, Male, Audio, Laptop, Podcast, European | Journal articles and card grids (see page index below) |
| `article-01` | Dark | Avelino Calvar Martinez | [Microphone On A Stand And Laptop In Monochrome](https://www.shopify.com/stock-photos/photos/microphone-on-a-stand-and-laptop-in-monochrome) | Burst Some Rights Reserved | `recording studio` · Laptop, Computer, Keyboard, Microphone | Journal articles and card grids (see page index below) |
| `article-02` | Light | Matthew Henry | [Desk Office Workspace Flatlay](https://www.shopify.com/stock-photos/photos/desk-office-workspace-flatlay) | Burst Some Rights Reserved | `home office` · Work, Office, Startup, Flatlay, Business, Computer, Workspace | Journal articles and card grids (see page index below) |
| `article-02` | Dark | Ryan Bruce | [Headphones In An Orange Glow](https://www.shopify.com/stock-photos/photos/headphones-in-an-orange-glow) | Burst Some Rights Reserved | `woman headphones dark` · Sound, Music, Headphones | Journal articles and card grids (see page index below) |
| `article-03` | Light | Shopify Photos | [Business Woman With Laptop](https://www.shopify.com/stock-photos/photos/business-woman-with-laptop) | Burst Some Rights Reserved | `woman laptop` · Work, Woman, Style, Laptop, Fashion, Business, Workspace, Working From Home | Journal articles and card grids (see page index below) |
| `article-03` | Dark | Matthew Henry | [Laptop Glowing In The Dark](https://www.shopify.com/stock-photos/photos/laptop-glowing-in-the-dark) | Burst Some Rights Reserved | `laptop keyboard` · Laptop, Computer, Keyboard, Technology, Business, Office, Light, Electronics | Journal articles and card grids (see page index below) |
| `article-04` | Light | Avelino Calvar Martinez | [A Black Microphone Lays On Yellow Backdrop](https://www.shopify.com/stock-photos/photos/a-black-microphone-lays-on-yellow-backdrop) | Burst Some Rights Reserved | `podcast` · Mic, Tech, Pattern, Podcast, Recording, Technology, Microphone | Journal articles and card grids (see page index below) |
| `article-04` | Dark | Matthew Henry | [Colors On A Backlit Keyboard](https://www.shopify.com/stock-photos/photos/colors-on-a-backlit-keyboard) | Burst Some Rights Reserved | `laptop keyboard` · Laptop, Computer, Keyboard, Technology, Business, Office, Light, Electronics | Journal articles and card grids (see page index below) |
| `article-05` | Light | Matthew Henry | [Red Haired Woman Getting Red Lips](https://www.shopify.com/stock-photos/photos/red-haired-woman-getting-red-lips) | Burst Some Rights Reserved | `makeup artist` · Lips, Lashes, Makeup, Lipstick, Cosmetics, Makeup Artist | Journal articles and card grids (see page index below) |
| `article-05` | Dark | Leo Menk James | [Dark Close Up Of A DJ Booth](https://www.shopify.com/stock-photos/photos/dark-close-up-of-a-dj-booth) | Burst Some Rights Reserved | `blue light` · Hands, Technology, Sound, Computer, Keyboard, Music, Dark, DJ | Journal articles and card grids (see page index below) |
| `article-06` | Light | Sarah Pflug | [Woman Works On Computer At Home](https://www.shopify.com/stock-photos/photos/woman-works-on-computer-at-home) | Burst Some Rights Reserved | `woman laptop` · Woman, Couch, Laptop, Home Decor, Homeoffice, Work From Home | Journal articles and card grids (see page index below) |
| `article-06` | Dark | Tomáš Hustoles | [Game Console Controller Illuminated](https://www.shopify.com/stock-photos/photos/game-console-controller-illuminated) | Burst Some Rights Reserved | `gaming` · Technology, Light, Sports, Toys, Home decor, Games | Journal articles and card grids (see page index below) |
| `article-07` | Light | Sarah Pflug | [Influencer Fashion Pose](https://www.shopify.com/stock-photos/photos/influencer-fashion-pose) | Burst Some Rights Reserved | `influencer` · Pink, Woman, Red Hair, Womens Fashion | Journal articles and card grids (see page index below) |
| `article-07` | Dark | Scott Webb | [Woman With Blue Lights](https://www.shopify.com/stock-photos/photos/woman-with-blue-lights) | Burst CC0 | `woman mirror lights` · Women, Glasses, Future | Journal articles and card grids (see page index below) |
| `article-08` | Light | Laura BC | [Female Photographer Holds Up Her Camera](https://www.shopify.com/stock-photos/photos/female-photographer-holds-up-her-camera) | Burst Some Rights Reserved | `camera woman` · She, Lens, Woman, Smirk, Adult, Camera, Female, Spanish, Portrait | Journal articles and card grids (see page index below) |
| `article-08` | Dark | Tookapic | [Hacker at Desk](https://isorepublic.com/photo/hacker-at-desk/) | ISO Republic CC0 | `night desk` · Black, Designer, Desk, Developer, Hack, Hacker, Hacking, Internet, man, night, Online, Web-Design, work, working | Journal articles and card grids (see page index below) |
| `article-09` | Light | Laura BC | [Woman Holds Her Cellphone Horizontally To Take A Selfie](https://www.shopify.com/stock-photos/photos/woman-holds-her-cellphone-horizontally-to-take-a-selfie) | Burst Some Rights Reserved | `selfie` · She, Pose, Adult, Smile, Woman, Selfie | Journal articles and card grids (see page index below) |
| `article-09` | Dark | Avelino Calvar Martinez | [A Black Mounted Metal Microphone Against Red](https://www.shopify.com/stock-photos/photos/a-black-mounted-metal-microphone-against-red) | Burst Some Rights Reserved | `podcast` · Technology, Pattern, Microphone, Backgrounds | Journal articles and card grids (see page index below) |
| `article-10` | Light | Matthew Henry | [Freelancer Working At Desk](https://www.shopify.com/stock-photos/photos/freelancer-working-at-desk) | Burst Some Rights Reserved | `man laptop` · Man, Pen, Blue, Work, Desk, Plant, Window, Laptop, Typing, Profile, Computer | Journal articles and card grids (see page index below) |
| `article-10` | Dark | Matthew Henry | [Working At Night](https://www.shopify.com/stock-photos/photos/working-at-night) | Burst CC0 | `night desk` · Laptop, Computer, Keyboard, Technology, Office, Desk, Writing, Globe, Light, Night, Startup, Home Office, Business | Journal articles and card grids (see page index below) |
| `article-11` | Light | Avelino Calvar Martinez | [Woman Wears Headphones With One Hand Up Smiling](https://www.shopify.com/stock-photos/photos/woman-wears-headphones-with-one-hand-up-smiling) | Burst Some Rights Reserved | `woman headphones` · Women, Music, Sound, Headphones, Happy, Smile, Young adult | Journal articles and card grids (see page index below) |
| `article-11` | Dark | Sarah Pflug | [On The Air Microphone And Hand](https://burst.shopify.com/stock-photos/photos/on-the-air-microphone-and-hand) | Burst Some Rights Reserved | `microphone` · Hands, Vintage, Microphone | Journal articles and card grids (see page index below) |
| `article-12` | Light | Sarah Pflug | [Modern Woman At Laptop Working](https://www.shopify.com/stock-photos/photos/modern-woman-at-laptop-working) | Burst Some Rights Reserved | `typing` · Women, Business, Professional, Laptop, Computer, Keyboard, Office, Happy, Smile | Journal articles and card grids (see page index below) |
| `article-12` | Dark | Avelino Calvar Martinez | [Bearded Man Standing Behind A Black Microphone](https://burst.shopify.com/stock-photos/photos/bearded-man-standing-behind-a-black-microphone) | Burst Some Rights Reserved | `microphone woman` · Men, Microphone, Young adult | Journal articles and card grids (see page index below) |
| `article-13` | Light | Rohann Agalawatte | [Photographer Working At His Desk](https://www.shopify.com/stock-photos/photos/photographer-working-at-his-desk) | Burst Some Rights Reserved | `creative office` · Camera, Computer, Keyboard, Technology, Office, Desk, Business, Photographer, Graphic Designer, Creative, Home Office, Work | Journal articles and card grids (see page index below) |
| `article-13` | Dark | Samantha Hurley | [Photographer And Model In Neon Light](https://burst.shopify.com/stock-photos/photos/photographer-and-model-in-neon-light) | Burst Some Rights Reserved | `creative lighting` · Fashion, Camera, Photographer, Models, Neon | Journal articles and card grids (see page index below) |
| `article-14` | Light | Shopify Photos | [Striped Blouse Fashion](https://www.shopify.com/stock-photos/photos/striped-blouse-fashion) | Burst Some Rights Reserved | `fashion pose` · Women, Fashion, Red, Models, Young adult | Journal articles and card grids (see page index below) |
| `article-14` | Dark | Matthew Henry | [Illuminated Laptop In The Dark](https://burst.shopify.com/stock-photos/photos/illuminated-laptop-in-the-dark) | Burst Some Rights Reserved | `gaming keyboard` · Laptop, Computer, Keyboard, Technology, Business, Office, Light, Electronics | Journal articles and card grids (see page index below) |
| `article-15` | Light | Shopify Photos | [Tattooed Makeup Artist At Work](https://www.shopify.com/stock-photos/photos/tattooed-makeup-artist-at-work) | Burst Some Rights Reserved | `makeup table` · Makeup, Beauty, Cosmetics, Skincare, Lipstick, Skin, Lips | Journal articles and card grids (see page index below) |
| `article-15` | Dark | Brodie | [Dark DJ Set](https://burst.shopify.com/stock-photos/photos/dark-dj-set) | Burst Some Rights Reserved | `dj` · Music, DJ | Journal articles and card grids (see page index below) |
| `article-16` | Light | Sarah Pflug | [Woman Smiles For Camera In This Decorated Room](https://www.shopify.com/stock-photos/photos/woman-smiles-for-camera-in-this-decorated-room) | Burst Some Rights Reserved | `fashion pose` · Women, Fashion, Models | Journal articles and card grids (see page index below) |
| `article-16` | Dark | Adrien Olichon | [A Man In A Small Makeshift Cinema](https://burst.shopify.com/stock-photos/photos/a-man-in-a-small-makeshift-cinema) | Burst Some Rights Reserved | `screen` · Men, Movie, Dark | Journal articles and card grids (see page index below) |
| `article-17` | Light | Brodie | [Woman Takes Photo In Front Of Door](https://www.shopify.com/stock-photos/photos/woman-takes-photo-in-front-of-door) | Burst Some Rights Reserved | `jewelry` · Women, Jewelry, Camera, Walls, Door | Journal articles and card grids (see page index below) |
| `article-17` | Dark | Tomáš Hustoles | [Studying Alone](https://burst.shopify.com/stock-photos/photos/studying-alone) | Burst Some Rights Reserved | `lamp` · Plants, Light, Dark | Journal articles and card grids (see page index below) |
| `article-18` | Light | Thom Bradley | [DSLR With Microphone On City Ledge](https://www.shopify.com/stock-photos/photos/dslr-with-microphone-on-city-ledge) | Burst Some Rights Reserved | `video camera` · Skyline, Camera, Architecture, City, Urban Life, Photographer, Microphone, Factory | Journal articles and card grids (see page index below) |
| `article-18` | Dark | Tomáš Hustoles | [A Black Headset Surrounded By Fog In Blue Light](https://burst.shopify.com/stock-photos/photos/a-black-headset-surrounded-by-fog-in-blue-light) | Burst Some Rights Reserved | `blue light` · Technology, Blue, Earth, Toys, Light, Smoke, Recreation, Future | Journal articles and card grids (see page index below) |
| `article-19` | Light | Farah | [Photo Of A White And Beige Home Office](https://www.shopify.com/stock-photos/photos/photo-of-a-white-and-beige-home-office) | Burst Some Rights Reserved | `creative office` · Laptop, Computer, Keyboard, Technology, Office, Desk, Home Office, Business, Home decor | Journal articles and card grids (see page index below) |
| `article-19` | Dark | Rahul Pandit | [Person In Thought In Pink And Blue Light](https://burst.shopify.com/stock-photos/photos/person-in-thought-in-pink-and-blue-light) | Burst Some Rights Reserved | `blue light` · Hands, Portraits, Emotion | Journal articles and card grids (see page index below) |
| `article-20` | Light | Farah | [A Person Looks Into A Mirror Rubbing In Face Cream](https://www.shopify.com/stock-photos/photos/a-person-looks-into-a-mirror-rubbing-in-face-cream) | Burst Some Rights Reserved | `mirror` · Makeup, Beauty, Cosmetics, Skincare, Plants, Mirror, Face | Journal articles and card grids (see page index below) |
| `article-20` | Dark | Katherine Barcsay | [Performer On Stage In Theater Lights](https://burst.shopify.com/stock-photos/photos/performer-on-stage-in-theater-lights) | Burst CC0 | `led lights` · Costumes, Dress | Journal articles and card grids (see page index below) |

## Pages and images used

Every published page that renders one of the content photographs above is listed here. The
table covers the 30 lifestyle stems only; the site logo, favicons, app icons and Open Graph
card are interface or sharing assets rather than page photography.

- **143 pages** display at least one lifestyle photograph: 1 home page, 2 About pages, 1
  guidebook, 1 guides index, 5 guide hubs, 1 roundups index, 21 journal index or thread
  pages and 111 journal articles.
- **Core stems:** the 10 core stems serve the home page, About, profile, guidebook, hubs and
  roundups. Reuse here is intentional: the same hub portrait appears on its hub and on a
  related card or gallery.
- **Journal stems:** the 20 journal stems (`article-01`–`article-20`) serve the 108 journal
  articles and every journal card grid. Each journal stem is used by 5–7 articles instead of
  the previous 12, and no page shows the same stem twice.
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
| Stripchat journal for models | `/news/` | Journal index | `model-red.jpg`, `article-09.jpg`, `article-08.jpg`, `article-07.jpg`, `article-06.jpg`, `article-05.jpg`, `article-04.jpg`, `article-03.jpg`, `article-02.jpg`, `article-01.jpg`, `article-20.jpg`, `article-19.jpg`, `article-18.jpg` | `model-red-dark.jpg`, `article-09-dark.jpg`, `article-08-dark.jpg`, `article-07-dark.jpg`, `article-06-dark.jpg`, `article-05-dark.jpg`, `article-04-dark.jpg`, `article-03-dark.jpg`, `article-02-dark.jpg`, `article-01-dark.jpg`, `article-20-dark.jpg`, `article-19-dark.jpg`, `article-18-dark.jpg` | Hero, lead story and article card thumbnails |
| Page 2 of 10: Stripchat journal for models | `/news/page/2/` | Journal index | `model-red.jpg`, `article-17.jpg`, `article-16.jpg`, `article-15.jpg`, `article-14.jpg`, `article-13.jpg`, `article-02.jpg`, `article-12.jpg`, `article-11.jpg`, `article-10.jpg`, `article-09.jpg`, `article-08.jpg`, `article-07.jpg` | `model-red-dark.jpg`, `article-17-dark.jpg`, `article-16-dark.jpg`, `article-15-dark.jpg`, `article-14-dark.jpg`, `article-13-dark.jpg`, `article-02-dark.jpg`, `article-12-dark.jpg`, `article-11-dark.jpg`, `article-10-dark.jpg`, `article-09-dark.jpg`, `article-08-dark.jpg`, `article-07-dark.jpg` | Article card thumbnails |
| Page 3 of 10: Stripchat journal for models | `/news/page/3/` | Journal index | `model-red.jpg`, `article-06.jpg`, `article-05.jpg`, `article-04.jpg`, `article-03.jpg`, `article-02.jpg`, `article-01.jpg`, `article-20.jpg`, `article-19.jpg`, `article-18.jpg`, `article-17.jpg`, `article-16.jpg`, `article-15.jpg` | `model-red-dark.jpg`, `article-06-dark.jpg`, `article-05-dark.jpg`, `article-04-dark.jpg`, `article-03-dark.jpg`, `article-02-dark.jpg`, `article-01-dark.jpg`, `article-20-dark.jpg`, `article-19-dark.jpg`, `article-18-dark.jpg`, `article-17-dark.jpg`, `article-16-dark.jpg`, `article-15-dark.jpg` | Article card thumbnails |
| Page 4 of 10: Stripchat journal for models | `/news/page/4/` | Journal index | `model-red.jpg`, `article-14.jpg`, `article-13.jpg`, `article-12.jpg`, `article-11.jpg`, `article-10.jpg`, `article-09.jpg`, `article-08.jpg`, `article-07.jpg`, `article-06.jpg`, `article-05.jpg`, `article-04.jpg`, `article-03.jpg` | `model-red-dark.jpg`, `article-14-dark.jpg`, `article-13-dark.jpg`, `article-12-dark.jpg`, `article-11-dark.jpg`, `article-10-dark.jpg`, `article-09-dark.jpg`, `article-08-dark.jpg`, `article-07-dark.jpg`, `article-06-dark.jpg`, `article-05-dark.jpg`, `article-04-dark.jpg`, `article-03-dark.jpg` | Article card thumbnails |
| Page 5 of 10: Stripchat journal for models | `/news/page/5/` | Journal index | `model-red.jpg`, `article-02.jpg`, `article-01.jpg`, `article-20.jpg`, `article-19.jpg`, `article-18.jpg`, `article-17.jpg`, `article-16.jpg`, `article-15.jpg`, `article-14.jpg`, `article-13.jpg`, `article-12.jpg` | `model-red-dark.jpg`, `article-02-dark.jpg`, `article-01-dark.jpg`, `article-20-dark.jpg`, `article-19-dark.jpg`, `article-18-dark.jpg`, `article-17-dark.jpg`, `article-16-dark.jpg`, `article-15-dark.jpg`, `article-14-dark.jpg`, `article-13-dark.jpg`, `article-12-dark.jpg` | Article card thumbnails |
| Page 6 of 10: Stripchat journal for models | `/news/page/6/` | Journal index | `model-red.jpg`, `article-11.jpg`, `article-10.jpg`, `article-09.jpg`, `article-08.jpg`, `article-07.jpg`, `article-06.jpg`, `article-05.jpg`, `article-04.jpg`, `article-03.jpg`, `article-02.jpg`, `article-01.jpg`, `article-20.jpg` | `model-red-dark.jpg`, `article-11-dark.jpg`, `article-10-dark.jpg`, `article-09-dark.jpg`, `article-08-dark.jpg`, `article-07-dark.jpg`, `article-06-dark.jpg`, `article-05-dark.jpg`, `article-04-dark.jpg`, `article-03-dark.jpg`, `article-02-dark.jpg`, `article-01-dark.jpg`, `article-20-dark.jpg` | Article card thumbnails |
| Page 7 of 10: Stripchat journal for models | `/news/page/7/` | Journal index | `model-red.jpg`, `article-19.jpg`, `article-18.jpg`, `article-17.jpg`, `article-16.jpg`, `article-15.jpg`, `article-14.jpg`, `article-13.jpg`, `article-02.jpg`, `article-12.jpg`, `article-11.jpg`, `article-10.jpg`, `article-09.jpg` | `model-red-dark.jpg`, `article-19-dark.jpg`, `article-18-dark.jpg`, `article-17-dark.jpg`, `article-16-dark.jpg`, `article-15-dark.jpg`, `article-14-dark.jpg`, `article-13-dark.jpg`, `article-02-dark.jpg`, `article-12-dark.jpg`, `article-11-dark.jpg`, `article-10-dark.jpg`, `article-09-dark.jpg` | Article card thumbnails |
| Page 8 of 10: Stripchat journal for models | `/news/page/8/` | Journal index | `model-red.jpg`, `article-08.jpg`, `article-07.jpg`, `article-06.jpg`, `article-05.jpg`, `article-04.jpg`, `article-03.jpg`, `article-02.jpg`, `article-01.jpg`, `article-20.jpg`, `article-19.jpg`, `article-18.jpg`, `article-17.jpg` | `model-red-dark.jpg`, `article-08-dark.jpg`, `article-07-dark.jpg`, `article-06-dark.jpg`, `article-05-dark.jpg`, `article-04-dark.jpg`, `article-03-dark.jpg`, `article-02-dark.jpg`, `article-01-dark.jpg`, `article-20-dark.jpg`, `article-19-dark.jpg`, `article-18-dark.jpg`, `article-17-dark.jpg` | Article card thumbnails |
| Page 9 of 10: Stripchat journal for models | `/news/page/9/` | Journal index | `model-red.jpg`, `article-16.jpg`, `article-15.jpg`, `article-14.jpg`, `article-13.jpg`, `article-12.jpg`, `article-11.jpg`, `article-10.jpg`, `article-09.jpg`, `article-08.jpg`, `article-07.jpg`, `article-06.jpg`, `article-05.jpg` | `model-red-dark.jpg`, `article-16-dark.jpg`, `article-15-dark.jpg`, `article-14-dark.jpg`, `article-13-dark.jpg`, `article-12-dark.jpg`, `article-11-dark.jpg`, `article-10-dark.jpg`, `article-09-dark.jpg`, `article-08-dark.jpg`, `article-07-dark.jpg`, `article-06-dark.jpg`, `article-05-dark.jpg` | Article card thumbnails |
| Page 10 of 10: Stripchat journal for models | `/news/page/10/` | Journal index | `model-red.jpg`, `article-04.jpg`, `article-03.jpg`, `article-02.jpg` | `model-red-dark.jpg`, `article-04-dark.jpg`, `article-03-dark.jpg`, `article-02-dark.jpg` | Article card thumbnails |
| Stripchat content ideas | `/news/category/content/` | Journal thread | `article-09.jpg`, `article-08.jpg`, `article-07.jpg`, `article-06.jpg`, `article-05.jpg`, `article-04.jpg`, `article-03.jpg`, `article-02.jpg`, `article-01.jpg`, `article-20.jpg`, `article-19.jpg`, `article-18.jpg` | `article-09-dark.jpg`, `article-08-dark.jpg`, `article-07-dark.jpg`, `article-06-dark.jpg`, `article-05-dark.jpg`, `article-04-dark.jpg`, `article-03-dark.jpg`, `article-02-dark.jpg`, `article-01-dark.jpg`, `article-20-dark.jpg`, `article-19-dark.jpg`, `article-18-dark.jpg` | Article card thumbnails |
| Page 2 of 2: Stripchat content ideas | `/news/category/content/page/2/` | Journal thread | `article-17.jpg`, `article-16.jpg`, `article-15.jpg`, `article-14.jpg`, `article-13.jpg` | `article-17-dark.jpg`, `article-16-dark.jpg`, `article-15-dark.jpg`, `article-14-dark.jpg`, `article-13-dark.jpg` | Article card thumbnails |
| Stripchat monetisation and tokens | `/news/category/monetisation/` | Journal thread | `article-12.jpg`, `article-11.jpg`, `article-10.jpg`, `article-09.jpg`, `article-08.jpg`, `article-07.jpg`, `article-06.jpg`, `article-05.jpg`, `article-04.jpg`, `article-03.jpg`, `article-02.jpg`, `article-01.jpg` | `article-12-dark.jpg`, `article-11-dark.jpg`, `article-10-dark.jpg`, `article-09-dark.jpg`, `article-08-dark.jpg`, `article-07-dark.jpg`, `article-06-dark.jpg`, `article-05-dark.jpg`, `article-04-dark.jpg`, `article-03-dark.jpg`, `article-02-dark.jpg`, `article-01-dark.jpg` | Article card thumbnails |
| Page 2 of 3: Stripchat monetisation and tokens | `/news/category/monetisation/page/2/` | Journal thread | `article-20.jpg`, `article-19.jpg`, `article-18.jpg`, `article-17.jpg`, `article-16.jpg`, `article-15.jpg`, `article-14.jpg`, `article-13.jpg`, `article-12.jpg`, `article-11.jpg`, `article-10.jpg`, `article-09.jpg` | `article-20-dark.jpg`, `article-19-dark.jpg`, `article-18-dark.jpg`, `article-17-dark.jpg`, `article-16-dark.jpg`, `article-15-dark.jpg`, `article-14-dark.jpg`, `article-13-dark.jpg`, `article-12-dark.jpg`, `article-11-dark.jpg`, `article-10-dark.jpg`, `article-09-dark.jpg` | Article card thumbnails |
| Page 3 of 3: Stripchat monetisation and tokens | `/news/category/monetisation/page/3/` | Journal thread | `article-08.jpg`, `article-07.jpg`, `article-06.jpg`, `article-05.jpg`, `article-04.jpg`, `article-03.jpg`, `article-02.jpg` | `article-08-dark.jpg`, `article-07-dark.jpg`, `article-06-dark.jpg`, `article-05-dark.jpg`, `article-04-dark.jpg`, `article-03-dark.jpg`, `article-02-dark.jpg` | Article card thumbnails |
| Stripchat SEO and marketing | `/news/category/seo-and-marketing/` | Journal thread | `article-01.jpg`, `article-20.jpg`, `article-19.jpg`, `article-18.jpg`, `article-17.jpg`, `article-16.jpg`, `article-15.jpg`, `article-14.jpg`, `article-13.jpg`, `article-12.jpg`, `article-11.jpg`, `article-10.jpg` | `article-01-dark.jpg`, `article-20-dark.jpg`, `article-19-dark.jpg`, `article-18-dark.jpg`, `article-17-dark.jpg`, `article-16-dark.jpg`, `article-15-dark.jpg`, `article-14-dark.jpg`, `article-13-dark.jpg`, `article-12-dark.jpg`, `article-11-dark.jpg`, `article-10-dark.jpg` | Article card thumbnails |
| Page 2 of 3: Stripchat SEO and marketing | `/news/category/seo-and-marketing/page/2/` | Journal thread | `article-09.jpg`, `article-08.jpg`, `article-07.jpg`, `article-06.jpg`, `article-05.jpg`, `article-04.jpg`, `article-03.jpg`, `article-02.jpg`, `article-01.jpg`, `article-20.jpg`, `article-19.jpg`, `article-18.jpg` | `article-09-dark.jpg`, `article-08-dark.jpg`, `article-07-dark.jpg`, `article-06-dark.jpg`, `article-05-dark.jpg`, `article-04-dark.jpg`, `article-03-dark.jpg`, `article-02-dark.jpg`, `article-01-dark.jpg`, `article-20-dark.jpg`, `article-19-dark.jpg`, `article-18-dark.jpg` | Article card thumbnails |
| Page 3 of 3: Stripchat SEO and marketing | `/news/category/seo-and-marketing/page/3/` | Journal thread | `article-17.jpg`, `article-16.jpg`, `article-15.jpg`, `article-14.jpg`, `article-13.jpg` | `article-17-dark.jpg`, `article-16-dark.jpg`, `article-15-dark.jpg`, `article-14-dark.jpg`, `article-13-dark.jpg` | Article card thumbnails |
| Stripchat tips and tricks | `/news/category/tips-and-tricks/` | Journal thread | `article-12.jpg`, `article-11.jpg`, `article-10.jpg`, `article-09.jpg`, `article-08.jpg`, `article-07.jpg`, `article-06.jpg`, `article-05.jpg`, `article-04.jpg`, `article-03.jpg`, `article-02.jpg`, `article-01.jpg` | `article-12-dark.jpg`, `article-11-dark.jpg`, `article-10-dark.jpg`, `article-09-dark.jpg`, `article-08-dark.jpg`, `article-07-dark.jpg`, `article-06-dark.jpg`, `article-05-dark.jpg`, `article-04-dark.jpg`, `article-03-dark.jpg`, `article-02-dark.jpg`, `article-01-dark.jpg` | Article card thumbnails |
| Page 2 of 3: Stripchat tips and tricks | `/news/category/tips-and-tricks/page/2/` | Journal thread | `article-20.jpg`, `article-19.jpg`, `article-18.jpg`, `article-17.jpg`, `article-16.jpg`, `article-15.jpg`, `article-14.jpg`, `article-13.jpg`, `article-12.jpg`, `article-11.jpg`, `article-10.jpg`, `article-09.jpg` | `article-20-dark.jpg`, `article-19-dark.jpg`, `article-18-dark.jpg`, `article-17-dark.jpg`, `article-16-dark.jpg`, `article-15-dark.jpg`, `article-14-dark.jpg`, `article-13-dark.jpg`, `article-12-dark.jpg`, `article-11-dark.jpg`, `article-10-dark.jpg`, `article-09-dark.jpg` | Article card thumbnails |
| Page 3 of 3: Stripchat tips and tricks | `/news/category/tips-and-tricks/page/3/` | Journal thread | `article-08.jpg`, `article-07.jpg`, `article-06.jpg`, `article-05.jpg`, `article-04.jpg`, `article-03.jpg`, `article-02.jpg` | `article-08-dark.jpg`, `article-07-dark.jpg`, `article-06-dark.jpg`, `article-05-dark.jpg`, `article-04-dark.jpg`, `article-03-dark.jpg`, `article-02-dark.jpg` | Article card thumbnails |
| A 30-minute weekly review for Stripchat models | `/news/a-30-minute-weekly-review-ritual/` | Journal article | `article-11.jpg` | `article-11-dark.jpg` | Article lead photograph |
| A beginner's guide to private shows | `/news/a-beginner-s-guide-to-private-shows/` | Journal article | `article-13.jpg` | `article-13-dark.jpg` | Article lead photograph |
| Analytics for social: five numbers that matter | `/news/analytics-for-social-five-numbers-that-matter/` | Journal article | `article-17.jpg` | `article-17-dark.jpg` | Article lead photograph |
| Behind-the-scenes content that builds trust | `/news/behind-the-scenes-content-that-builds-trust/` | Journal article | `article-01.jpg` | `article-01-dark.jpg` | Article lead photograph |
| Building a 7-day content starter pack | `/news/building-a-7-day-content-starter-pack/` | Journal article | `article-03.jpg` | `article-03-dark.jpg` | Article lead photograph |
| Building a content bank for slow weeks | `/news/building-a-content-bank-for-slow-weeks/` | Journal article | `article-07.jpg` | `article-07-dark.jpg` | Article lead photograph |
| Building a whale-worthy VIP experience | `/news/building-a-whale-worthy-vip-experience/` | Journal article | `article-20.jpg` | `article-20-dark.jpg` | Article lead photograph |
| Building an email list within the rules | `/news/building-an-email-list-within-the-rules/` | Journal article | `article-09.jpg` | `article-09-dark.jpg` | Article lead photograph |
| Cheap Stripchat lighting that looks expensive | `/news/a-cheap-lighting-setup-that-looks-expensive/` | Journal article | `article-20.jpg` | `article-20-dark.jpg` | Article lead photograph |
| Choosing a searchable Stripchat stage name | `/news/choosing-a-stage-name-that-s-searchable/` | Journal article | `article-07.jpg` | `article-07-dark.jpg` | Article lead photograph |
| Clips vs stills: what converts | `/news/clips-vs-stills-what-converts/` | Journal article | `article-18.jpg` | `article-18-dark.jpg` | Article lead photograph |
| Collaborating on content safely | `/news/collaborating-on-content-safely/` | Journal article | `article-03.jpg` | `article-03-dark.jpg` | Article lead photograph |
| Content Engine 4: a calendar that lasts | `/news/content-engine-part-4-a-sustainable-posting-calendar/` | Journal article | `article-16.jpg` | `article-16-dark.jpg` | Article lead photograph |
| Content Engine Part 1: pillars and idea banks | `/news/content-engine-part-1-pillars-and-idea-banks/` | Journal article | `article-13.jpg` | `article-13-dark.jpg` | Article lead photograph |
| Content Engine Part 2: batch shooting for a week | `/news/content-engine-part-2-batch-shooting-for-a-week/` | Journal article | `article-14.jpg` | `article-14-dark.jpg` | Article lead photograph |
| Content Engine Part 3: the repurposing matrix | `/news/content-engine-part-3-the-repurposing-matrix/` | Journal article | `article-15.jpg` | `article-15-dark.jpg` | Article lead photograph |
| Cross-posting without looking lazy | `/news/cross-posting-without-looking-lazy/` | Journal article | `article-06.jpg` | `article-06-dark.jpg` | Article lead photograph |
| Cross-promotion etiquette with other models | `/news/cross-promotion-etiquette-with-other-models/` | Journal article | `article-12.jpg` | `article-12-dark.jpg` | Article lead photograph |
| Custom content: pricing your time | `/news/custom-content-pricing-your-time/` | Journal article | `article-13.jpg` | `article-13-dark.jpg` | Article lead photograph |
| Discounts that don't devalue you | `/news/discounts-that-don-t-devalue-you/` | Journal article | `article-18.jpg` | `article-18-dark.jpg` | Article lead photograph |
| First week on Stripchat: approval to first stream | `/news/your-first-week-checklist-from-approval-to-first-stream/` | Journal article | `article-03.jpg` | `article-03-dark.jpg` | Article lead photograph |
| Followers, friends and fans: the difference | `/news/followers-friends-and-fans-the-difference/` | Journal article | `article-06.jpg` | `article-06-dark.jpg` | Article lead photograph |
| Group vs ticket shows: which to run | `/news/group-vs-ticket-shows-which-to-run/` | Journal article | `article-14.jpg` | `article-14-dark.jpg` | Article lead photograph |
| Handling leaks of your teasers | `/news/handling-leaks-of-your-teasers/` | Journal article | `article-02.jpg` | `article-02-dark.jpg` | Article lead photograph |
| Hashtags: what works on adult-friendly platforms | `/news/hashtags-what-works-on-adult-friendly-platforms/` | Journal article | `article-08.jpg` | `article-08-dark.jpg` | Article lead photograph |
| How contests actually work (and how to enter) | `/news/how-contests-actually-work-and-how-to-enter/` | Journal article | `article-07.jpg` | `article-07-dark.jpg` | Article lead photograph |
| How to ask for the follow without begging | `/news/how-to-ask-for-the-follow-without-begging/` | Journal article | `article-13.jpg` | `article-13-dark.jpg` | Article lead photograph |
| How to end a stream so people come back | `/news/how-to-end-a-stream-so-people-come-back/` | Journal article | `article-01.jpg` | `article-01-dark.jpg` | Article lead photograph |
| How to greet lurkers without scaring them off | `/news/how-to-greet-lurkers-without-scaring-them-off/` | Journal article | `article-06.jpg` | `article-06-dark.jpg` | Article lead photograph |
| How to pick a Stripchat schedule you can keep | `/news/how-to-pick-a-schedule-you-can-actually-keep/` | Journal article | `article-10.jpg` | `article-10-dark.jpg` | Article lead photograph |
| How to use the New Model window properly | `/news/how-to-use-the-new-model-window-properly/` | Journal article | `article-17.jpg` | `article-17-dark.jpg` | Article lead photograph |
| Managing big tippers without losing the room | `/news/managing-big-tippers-without-losing-the-room/` | Journal article | `article-01.jpg` | `article-01-dark.jpg` | Article lead photograph |
| Month one on Stripchat: what to change next | `/news/month-one-what-to-change-next/` | Journal article | `article-12.jpg` | `article-12-dark.jpg` | Article lead photograph |
| Offline tips and Epic goals | `/news/offline-tips-and-epic-goals/` | Journal article | `article-15.jpg` | `article-15-dark.jpg` | Article lead photograph |
| Paid albums: pricing and packaging | `/news/paid-albums-pricing-and-packaging/` | Journal article | `article-12.jpg` | `article-12-dark.jpg` | Article lead photograph |
| Pricing Psychology 1: anchoring your menu | `/news/pricing-psychology-part-1-anchoring-your-menu/` | Journal article | `article-02.jpg` | `article-02-dark.jpg` | Article lead photograph |
| Pricing Psychology 2: bundles and decoys | `/news/pricing-psychology-part-2-bundles-and-decoys/` | Journal article | `article-03.jpg` | `article-03-dark.jpg` | Article lead photograph |
| Pricing Psychology 3: goal design | `/news/pricing-psychology-part-3-goal-design-and-reward-framing/` | Journal article | `article-04.jpg` | `article-04-dark.jpg` | Article lead photograph |
| Pricing Psychology 4: private pricing | `/news/pricing-psychology-part-4-private-show-pricing-per-minute/` | Journal article | `article-05.jpg` | `article-05-dark.jpg` | Article lead photograph |
| Pricing Psychology 5: Fan Club tiers | `/news/pricing-psychology-part-5-fan-club-tier-economics/` | Journal article | `article-06.jpg` | `article-06-dark.jpg` | Article lead photograph |
| Raising prices without losing regulars | `/news/raising-prices-without-losing-regulars/` | Journal article | `article-07.jpg` | `article-07-dark.jpg` | Article lead photograph |
| Reading demand signals from chat | `/news/reading-demand-signals-from-chat/` | Journal article | `article-10.jpg` | `article-10-dark.jpg` | Article lead photograph |
| Reading your Stripchat earnings page | `/news/reading-your-earnings-page-for-the-first-time/` | Journal article | `article-18.jpg` | `article-18-dark.jpg` | Article lead photograph |
| Reddit for Stripchat models: niche communities | `/news/reddit-finding-your-niche-communities/` | Journal article | `article-15.jpg` | `article-15-dark.jpg` | Article lead photograph |
| Referral income: worth it or not | `/news/referral-income-worth-it-or-not/` | Journal article | `article-16.jpg` | `article-16-dark.jpg` | Article lead photograph |
| Refresh your profile every quarter | `/news/refresh-your-profile-every-quarter/` | Journal article | `article-18.jpg` | `article-18-dark.jpg` | Article lead photograph |
| Scheduling tools for creators | `/news/scheduling-tools-for-creators/` | Journal article | `article-05.jpg` | `article-05-dark.jpg` | Article lead photograph |
| Seasonal content ideas | `/news/seasonal-content-ideas/` | Journal article | `article-08.jpg` | `article-08-dark.jpg` | Article lead photograph |
| Seasonal marketing: holidays and events | `/news/seasonal-marketing-holidays-and-events/` | Journal article | `article-19.jpg` | `article-19-dark.jpg` | Article lead photograph |
| Seasonal pricing experiments | `/news/seasonal-pricing-experiments/` | Journal article | `article-07.jpg` | `article-07-dark.jpg` | Article lead photograph |
| SEO & Marketing 10: collaborations | `/news/seo-marketing-part-10-collaborations-as-a-discovery-channel/` | Journal article | `article-02.jpg` | `article-02-dark.jpg` | Article lead photograph |
| SEO & Marketing 11: shadowbans | `/news/seo-marketing-part-11-avoiding-shadowban-and-spam-traps/` | Journal article | `article-03.jpg` | `article-03-dark.jpg` | Article lead photograph |
| SEO & Marketing 12: a 90-day plan | `/news/seo-marketing-part-12-the-90-day-seo-action-plan/` | Journal article | `article-04.jpg` | `article-04-dark.jpg` | Article lead photograph |
| SEO & Marketing 1: how discovery works | `/news/seo-marketing-part-1-how-discovery-works-on-stripchat/` | Journal article | `article-13.jpg` | `article-13-dark.jpg` | Article lead photograph |
| SEO & Marketing 2: keywords viewers search | `/news/seo-marketing-part-2-choosing-keywords-viewers-actually-sear/` | Journal article | `article-14.jpg` | `article-14-dark.jpg` | Article lead photograph |
| SEO & Marketing 3: a bio that converts | `/news/seo-marketing-part-3-writing-a-bio-that-ranks-and-converts/` | Journal article | `article-15.jpg` | `article-15-dark.jpg` | Article lead photograph |
| SEO & Marketing 4: tags and categories | `/news/seo-marketing-part-4-tags-topics-and-categories-done-right/` | Journal article | `article-16.jpg` | `article-16-dark.jpg` | Article lead photograph |
| SEO & Marketing 5: a link-in-bio that clicks | `/news/seo-marketing-part-5-building-a-link-in-bio-that-clicks/` | Journal article | `article-17.jpg` | `article-17-dark.jpg` | Article lead photograph |
| SEO & Marketing 6: platform playbooks | `/news/seo-marketing-part-6-social-platform-playbooks/` | Journal article | `article-18.jpg` | `article-18-dark.jpg` | Article lead photograph |
| SEO & Marketing 7: one shoot, ten posts | `/news/seo-marketing-part-7-repurposing-one-shoot-into-ten-posts/` | Journal article | `article-19.jpg` | `article-19-dark.jpg` | Article lead photograph |
| SEO & Marketing 8: calendars that last | `/news/seo-marketing-part-8-content-calendars-that-don-t-burn-you-o/` | Journal article | `article-20.jpg` | `article-20-dark.jpg` | Article lead photograph |
| SEO & Marketing 9: measuring what works | `/news/seo-marketing-part-9-measuring-what-marketing-actually-works/` | Journal article | `article-01.jpg` | `article-01-dark.jpg` | Article lead photograph |
| Setting your first Stripchat Goal | `/news/setting-your-first-goal-and-a-realistic-amount/` | Journal article | `article-09.jpg` | `article-09-dark.jpg` | Article lead photograph |
| Social proof: using milestones honestly | `/news/social-proof-using-milestones-honestly/` | Journal article | `article-14.jpg` | `article-14-dark.jpg` | Article lead photograph |
| Stripchat gallery checklist: 5 photos and 1 video | `/news/the-gallery-checklist-5-photos-1-video/` | Journal article | `article-16.jpg` | `article-16-dark.jpg` | Article lead photograph |
| Stripchat monetisation review: what to change | `/news/monetisation-review-what-to-change/` | Journal article | `article-12.jpg` | `article-12-dark.jpg` | Article lead photograph |
| Stripchat privacy settings to lock before day one | `/news/privacy-settings-to-lock-before-day-one/` | Journal article | `article-05.jpg` | `article-05-dark.jpg` | Article lead photograph |
| Stripchat tip menu mistakes that cost you money | `/news/tip-menu-mistakes-that-quietly-cost-you-money/` | Journal article | `article-08.jpg` | `article-08-dark.jpg` | Article lead photograph |
| StripScore vs StripPoints vs contests | `/news/stripscore-vs-strippoints-vs-contests-what-s-the-difference/` | Journal article | `article-11.jpg` | `article-11-dark.jpg` | Article lead photograph |
| Subscription vs one-off: the trade-off | `/news/subscription-vs-one-off-the-trade-off/` | Journal article | `article-06.jpg` | `article-06-dark.jpg` | Article lead photograph |
| Testing one price change at a time | `/news/testing-one-price-change-at-a-time/` | Journal article | `article-04.jpg` | `article-04-dark.jpg` | Article lead photograph |
| The 3-tier menu that fits any niche | `/news/the-3-tier-menu-that-fits-any-niche/` | Journal article | `article-08.jpg` | `article-08-dark.jpg` | Article lead photograph |
| The 5-minute pre-stream test before you go live | `/news/the-5-minute-pre-stream-test-that-prevents-disasters/` | Journal article | `article-05.jpg` | `article-05-dark.jpg` | Article lead photograph |
| The 7 profile fields that move StripScore most | `/news/the-7-profile-fields-that-move-stripscore-most/` | Journal article | `article-02.jpg` | `article-02-dark.jpg` | Article lead photograph |
| The 80/20 rule for promo vs value | `/news/the-80-20-rule-for-promo-vs-value/` | Journal article | `article-17.jpg` | `article-17-dark.jpg` | Article lead photograph |
| The anatomy of a high-click profile photo | `/news/the-anatomy-of-a-high-click-profile-photo/` | Journal article | `article-11.jpg` | `article-11-dark.jpg` | Article lead photograph |
| The economics of a 1,000-token goal | `/news/the-economics-of-a-1-000-token-goal/` | Journal article | `article-11.jpg` | `article-11-dark.jpg` | Article lead photograph |
| The ethics of urgency and scarcity | `/news/the-ethics-of-urgency-and-scarcity/` | Journal article | `article-09.jpg` | `article-09-dark.jpg` | Article lead photograph |
| The hidden cost of free requests | `/news/the-hidden-cost-of-free-requests/` | Journal article | `article-02.jpg` | `article-02-dark.jpg` | Article lead photograph |
| The honest truth about month-one income | `/news/the-honest-truth-about-month-one-income/` | Journal article | `article-10.jpg` | `article-10-dark.jpg` | Article lead photograph |
| The long tail: evergreen content | `/news/the-long-tail-evergreen-content-that-keeps-giving/` | Journal article | `article-20.jpg` | `article-20-dark.jpg` | Article lead photograph |
| The menu audit: cutting dead items | `/news/the-menu-audit-cutting-dead-items/` | Journal article | `article-05.jpg` | `article-05-dark.jpg` | Article lead photograph |
| The one-sentence Stripchat bio formula | `/news/the-one-sentence-bio-formula-that-clarifies-your-offer/` | Journal article | `article-07.jpg` | `article-07-dark.jpg` | Article lead photograph |
| The profile refresh checklist | `/news/the-profile-refresh-checklist/` | Journal article | `article-01.jpg` | `article-01-dark.jpg` | Article lead photograph |
| The psychology of round numbers | `/news/the-psychology-of-round-numbers/` | Journal article | `article-17.jpg` | `article-17-dark.jpg` | Article lead photograph |
| The Stripchat teaser-to-profile funnel | `/news/the-teaser-to-profile-funnel/` | Journal article | `article-06.jpg` | `article-06-dark.jpg` | Article lead photograph |
| The teaser length that works | `/news/the-teaser-length-that-works/` | Journal article | `article-04.jpg` | `article-04-dark.jpg` | Article lead photograph |
| The three metrics to check after every stream | `/news/the-three-metrics-to-check-after-every-stream/` | Journal article | `article-02.jpg` | `article-02-dark.jpg` | Article lead photograph |
| Token-to-cash: pricing with real money | `/news/token-to-cash-pricing-with-real-money/` | Journal article | `article-03.jpg` | `article-03-dark.jpg` | Article lead photograph |
| Upselling after a good moment | `/news/upselling-after-a-good-moment/` | Journal article | `article-10.jpg` | `article-10-dark.jpg` | Article lead photograph |
| What revenue per hour really means for your rank | `/news/what-revenue-per-hour-really-means-for-your-rank/` | Journal article | `article-12.jpg` | `article-12-dark.jpg` | Article lead photograph |
| When to post vs when to go live | `/news/when-to-post-vs-when-to-go-live/` | Journal article | `article-10.jpg` | `article-10-dark.jpg` | Article lead photograph |
| When to run a sale (and when not to) | `/news/when-to-run-a-sale-and-when-not-to/` | Journal article | `article-19.jpg` | `article-19-dark.jpg` | Article lead photograph |
| When to say no on Stripchat: boundary scripts | `/news/when-to-say-no-scripts-for-awkward-requests/` | Journal article | `article-14.jpg` | `article-14-dark.jpg` | Article lead photograph |
| Why 'I'm live' posts underperform | `/news/why-i-m-live-posts-underperform/` | Journal article | `article-05.jpg` | `article-05-dark.jpg` | Article lead photograph |
| Why 'tip for tip' gimmicks fade | `/news/why-tip-for-tip-gimmicks-fade/` | Journal article | `article-08.jpg` | `article-08-dark.jpg` | Article lead photograph |
| Why audio beats camera on Stripchat | `/news/why-audio-matters-more-than-your-camera/` | Journal article | `article-19.jpg` | `article-19-dark.jpg` | Article lead photograph |
| Why cheap privates hurt your rating | `/news/why-cheap-privates-hurt-your-rating/` | Journal article | `article-09.jpg` | `article-09-dark.jpg` | Article lead photograph |
| Why consistency beats virality | `/news/why-consistency-beats-virality/` | Journal article | `article-09.jpg` | `article-09-dark.jpg` | Article lead photograph |
| Why multistreaming can hurt your quality | `/news/why-multistreaming-can-hurt-your-quality/` | Journal article | `article-08.jpg` | `article-08-dark.jpg` | Article lead photograph |
| Why your first Stripchat stream should be short | `/news/why-your-first-stream-should-be-short-and-what-to-do-in-it/` | Journal article | `article-04.jpg` | `article-04-dark.jpg` | Article lead photograph |
| Writing captions that get clicks | `/news/writing-captions-that-get-clicks/` | Journal article | `article-19.jpg` | `article-19-dark.jpg` | Article lead photograph |
| X/Twitter threads that convert | `/news/x-twitter-threads-that-convert/` | Journal article | `article-16.jpg` | `article-16-dark.jpg` | Article lead photograph |
| Your first chargeback scare: what to know | `/news/your-first-chargeback-scare-what-to-know/` | Journal article | `article-04.jpg` | `article-04-dark.jpg` | Article lead photograph |
| Your first collaboration: how to prepare | `/news/your-first-collaboration-how-to-prepare/` | Journal article | `article-09.jpg` | `article-09-dark.jpg` | Article lead photograph |
| Your first Stripchat Fan Club tier | `/news/your-first-fan-club-tier-what-to-include/` | Journal article | `article-15.jpg` | `article-15-dark.jpg` | Article lead photograph |
| Your revenue mix target for month three | `/news/your-revenue-mix-target-for-month-three/` | Journal article | `article-11.jpg` | `article-11-dark.jpg` | Article lead photograph |
| Your visual identity across platforms | `/news/your-visual-identity-across-platforms/` | Journal article | `article-20.jpg` | `article-20-dark.jpg` | Article lead photograph |
| Fan-made clips (with consent) | `/news/fan-made-clips-with-consent/` | Journal article | `article-12.jpg` | `article-12-dark.jpg` | Article lead photograph |
| The 3-post test for a new platform | `/news/the-3-post-test-for-a-new-platform/` | Journal article | `article-10.jpg` | `article-10-dark.jpg` | Article lead photograph |
| Turning stream highlights into assets | `/news/turning-stream-highlights-into-assets/` | Journal article | `article-11.jpg` | `article-11-dark.jpg` | Article lead photograph |

## Quality checks

- 60 source photographs across 30 stems, all distinct between light and dark and across
  stems: 56 Burst Some Rights Reserved, 3 Burst CC0, 1 ISO Republic CC0.
- Full visual review of the downloaded originals and all four generated crops per stem
  (desktop/mobile × light/dark). Focal overrides keep faces and key subject visible in the
  mobile crops where attention cropping is not enough; they live in
  `_build/build_images.mjs`.
- Journal reuse reduced from 12 articles per stem to 5–6, with no repeated stem on any
  single page (journal index, thread, or article).
- All images are non-nude, adult, fully non-explicit stock photography. No watermarks,
  stock-site credits or prominent third-party logos appear in the shipped frames.
- Generated files: 30 stems × 4 frames × 3 formats = 360 local files in
  `mandys-house/assets/images/lifestyle/`. No external image URLs are used in templates.
