---
layout: page
title: "Stripchat glossary for models"
subtitle: "The platform terms used on this site, in plain English."
description: "Stripchat terminology explained in plain English: tokens, StripScore, StripPoints, private shows, Fan Club, show activities, chargebacks and more."
date: 2026-12-17
permalink: /resources/glossary/
eyebrow: "Reference"
wide: true
prose_class: prose--wide
toc: true
next_steps:
  - label: "The tip menu templates"
    url: "/resources/tip-menu-templates/"
    note: "Four menus priced in tokens, with the pricing ladder spelled out."
  - label: "The first-week checklist"
    url: "/resources/first-week/"
    note: "A printable day-by-day list for the week you get approved."
  - label: "Questions new models ask"
    url: "/resources/faq/"
    note: "Short answers on money, safety, equipment and getting seen."
---
Platform vocabulary is half the barrier when you are new. This is the working definition we
use throughout the guides. Where something is platform-specific and changeable, we say so —
Stripchat's own Help Centre is always the final word.

<div class="resources-tools" data-glossary-toolbar>
  <div class="resources-tools__search">
    <label class="sr-only" for="glossary-search">Search the glossary</label>
    <input
      id="glossary-search"
      type="search"
      name="q"
      placeholder="Search terms, for example chargeback"
      autocomplete="off"
      data-glossary-search
    >
  </div>
  <div
    class="resources-tools__filters"
    role="group"
    aria-label="Filter terms by first letter"
    data-glossary-letters
  >
    <button type="button" class="chip is-active" data-glossary-letter="all" aria-pressed="true">
      All
    </button>
    {%- assign glossary_alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ" | split: "" -%}
    {%- for glossary_letter in glossary_alphabet -%}
      <button
        type="button"
        class="chip"
        data-glossary-letter="{{ glossary_letter }}"
        aria-pressed="false"
      >
        {{ glossary_letter }}
      </button>
    {%- endfor -%}
  </div>
  <p class="resources-tools__status" role="status" aria-live="polite" data-glossary-status></p>
</div>

## Money and scoring

<dl class="glossary">
  <dt id="token">Token</dt>
  <dd>The virtual currency viewers spend. Stripchat states that <strong>1 token = USD 0.05 to
  the model</strong>. Every price you set is really a token price, so convert before you
  decide whether a number sounds worth it. The
  <a href="{{ '/tools/token-calculator/' | relative_url }}">token calculator</a> converts any
  token count, and the
  <a href="{{ '/guides/starter/how-stripchat-works/' | relative_url }}">how Stripchat works guide</a>
  walks through what that means for earnings.</dd>

  <dt id="stripscore">StripScore</dt>
  <dd>Your ongoing ranking score. Stripchat describes it as depending on several factors
  and says a higher score improves your chances of better placement. Its article gives
  revenue a rough 50–80% share, with profile and broadcast quality making up the rest.
  Treat that as the platform's description, not a formula or a promise. The
  <a href="{{ '/guides/starter/understanding-stripscore/' | relative_url }}">StripScore guide</a> covers what moves it.</dd>

  <dt id="strippoints">StripPoints</dt>
  <dd>A separate leaderboard currency tied to contests and standings over time. It is
  <em>not</em> your StripScore and it does not directly buy placement.</dd>

  <dt id="revenue-per-hour">Revenue per hour</dt>
  <dd>Exactly what it sounds like: tokens earned divided by hours broadcast. It is the
  StripScore input you can change most directly, so we recommend measuring it with the
  <a href="{{ '/tools/revenue-per-hour/' | relative_url }}">revenue per hour calculator</a>.</dd>

  <dt id="payout-threshold">Payout threshold</dt>
  <dd>The minimum balance you must reach before Stripchat schedules a payout. Thresholds and
  schedules vary by method and region. Check Payment Settings rather than trusting a forum
  post, and see the
  <a href="{{ '/resources/payout-methods/' | relative_url }}">payout methods reference</a>
  for each method.</dd>

  <dt id="chargeback">Chargeback</dt>
  <dd>When a viewer's bank reverses a payment. Stripchat says models are fully protected
  from chargebacks, but it reserves the right to deduct tokens in cases of fraud or an
  unresolved complaint about a show that was promised and not delivered. At scale it is a
  compliance problem as well as a money one.
  <a href="{{ '/guides/starter/tokens-pricing-tip-menu/' | relative_url }}">Clear menu terms</a>, honest descriptions and consistent behaviour are your
  defence.</dd>

  <dt id="offline-tips">Offline tips</dt>
  <dd>Tips that arrive while you are not broadcasting. They are real income and they do not
  cost you any stream hours.</dd>

  <dt id="referral">Referral</dt>
  <dd>A programme where you earn 20% when a referred fan buys tokens, plus a one-time
  reward when a referred non-studio model earns at least USD 200 and gets a payout (you must
  also be a non-studio model). Referral links may not be posted in your room chat or on
  your profile.</dd>
</dl>

## Shows and offers

<dl class="glossary">
  <dt id="tip-menu">Tip Menu</dt>
  <dd>A priced list of actions viewers can buy in your room. Stripchat's
  <a href="https://support.stripchat.com/hc/en-us/articles/4410728017553-Stripchat-Community-Guidelines">Community Guidelines</a>
  say that by listing an item you agree in advance to perform it whenever it is paid for,
  and that not performing an item from your Tip Menu is a violation (checked 17 December
  2026). List only what you are happy to perform and could deliver on a bad day. The best
  items say what happens, not just what it costs — "spin the wheel (30 tk)" is clearer than
  "wheel — 30 tk". The
  <a href="{{ '/resources/tip-menu-templates/' | relative_url }}">Tip Menu templates</a> show
  six example menus priced in tokens, and the
  <a href="{{ '/tools/tip-menu-builder/' | relative_url }}">Tip Menu builder</a> loads the
  four tiered menus into an editable list.</dd>

  <dt id="goal">Goal</dt>
  <dd>A visible target viewers can tip toward. It gives a room a shared purpose and makes
  small tips feel like progress. Up to 5 Goals can be queued before a stream. A completed
  Goal you do not perform is a violation, and editing a Goal just before it completes counts
  as misleading. The
  <a href="{{ '/resources/goal-progression-templates/' | relative_url }}">Goal progression templates</a>
  have printable ladders.</dd>

  <dt id="epic-goal">Epic Goal</dt>
  <dd>A longer-running goal that can keep accumulating, including while you are offline.
  Stripchat says an Epic Goal starts at 2,000 tokens, stays visible while you are offline,
  and counts only tokens sent from the Epic Goal section. The begging rule exempts Epic
  Goals, so a named project is allowed there.</dd>

  <dt id="private-show">Private show</dt>
  <dd>One viewer paying by the minute at your per-minute rate. Spies can watch if you
  allow spying. Your private-show rating is a factor
  in your score, so a rushed cheap private can cost more than it earns. The
  <a href="{{ '/resources/private-shows-and-cam2cam/' | relative_url }}">private show reference</a>
  compares Private, Exclusive Private, Spy and Cam2Cam.</dd>

  <dt id="private-show-rating">Private show rating</dt>
  <dd>A rating viewers give to your Private shows. Stripchat says it becomes visible
  once at least 10 people have rated you. A viewer must spend at least 2 minutes in a
  Private show to rate it. A rating between 4 and 5 can place you in the Best for
  Privates category, using votes from the past 6 months. It is also a StripScore
  factor. The
  <a href="{{ '/guides/starter/tokens-pricing-tip-menu/' | relative_url }}">pricing guide</a>
  covers how to earn one honestly.</dd>

  <dt id="exclusive-private">Exclusive Private</dt>
  <dd>One-to-one paid time at 8 to 150 tokens per minute. It can include extra activities
  you define and a Cam2Cam option, and no one can spy on it. The
  <a href="{{ '/guides/starter/tokens-pricing-tip-menu/' | relative_url }}">pricing guide</a>
  lists the limits.</dd>

  <dt id="cam2cam">Cam2Cam</dt>
  <dd>A private show where the viewer turns on a camera and microphone so you see and hear
  each other. Stripchat's range is 8 to 250 tokens per minute, and no one can spy on it.
  Recording a Cam2Cam show needs the consent of every participant.</dd>

  <dt id="minimum-duration">Minimum duration</dt>
  <dd>A floor you set in the Pricing panel for a Private or Exclusive Private show. If the
  viewer leaves early, they still pay for the agreed minutes; if you stop early, they pay
  only for the minutes used. It does not apply when there is a technical problem.</dd>

  <dt id="personal-offers">Personal Offers</dt>
  <dd>A Stripchat feature that offers a discount to viewers who have visited on 2
  consecutive days and have never bought tokens. It gives one 30% discount on a first
  Private or Exclusive Private show. Switch it on in My Details; the viewer sees it for 7
  days and has 10 minutes to accept once it is opened. The
  <a href="{{ '/guides/advanced/lifecycle-conversion/' | relative_url }}">viewer stages guide</a>
  covers when it appears.</dd>

  <dt id="record-show">Record Show</dt>
  <dd>The switch in My Show Controls that lets viewers record your public show at a price
  per minute you set. A camera icon marks who is recording. The same switch covers Private
  and Exclusive Private recording, so a Private or Exclusive Private show can be recorded when
  it is on, and in an Exclusive Private show only the viewer keeps a copy. The public
  recording stops for everyone when a Private starts, nobody can download a recording to a
  device, and the top quality is 720p. The
  <a href="{{ '/resources/recordings-and-consent/' | relative_url }}">recordings and consent
  reference</a> covers the switch, the limits and consent.</dd>

  <dt id="extensions">Extensions</dt>
  <dd>Installable room tools in the Extensions Library on the broadcasting page. They include
  the Welcome Bot, Tip Reaction Bot, Announcement Bot, Wheel of Fortune, Polls, Reactions and
  the Battleship game. Stripchat describes them as engagement tools, not a guarantee of
  higher earnings. The
  <a href="{{ '/guides/intermediate/interactive-toys-and-extensions/' | relative_url }}">extensions guide</a>
  covers the settings.</dd>

  <dt id="full-toy-control">Full Toy Control</dt>
  <dd>An option in the Lovense toy settings that lets one viewer move a slider to change
  the intensity of your toy. Stripchat says viewers see it in the Lovense Toy tab, in
  public and Private shows, beside the low, medium and high levels. A queue can form
  when 2 viewers pay at the same time. The
  <a href="{{ '/guides/intermediate/interactive-toys-and-extensions/' | relative_url }}">interactive toys guide</a>
  covers the limits.</dd>

  <dt id="tip-menu-preset">Tip Menu preset</dt>
  <dd>A saved Tip Menu kept in your Tip Menu panel. Stripchat lets you save up to 5 presets
  and edit them at any time, so one menu can be used again without rebuilding the list. Use
  the <a href="{{ '/tools/tip-menu-builder/' | relative_url }}">Tip Menu builder</a> to draft
  one.</dd>

  <dt id="spy-show">Spy show <span id="spy-mode">(also called spy mode)</span></dt>
  <dd>Other viewers watching a private show without chatting, if you allow it. Stripchat
  lets users spy free for the first 15 seconds, then decide whether to pay to continue;
  spying users cannot write to you. You set a per-minute spy price, and using spy mode
  while away from the camera can get you blocked.</dd>

  <dt id="group-show">Group show</dt>
  <dd>A private-style show for several paying viewers at once, billed per minute.</dd>

  <dt id="ticket-show">Ticket show</dt>
  <dd>A show with a fixed entry price rather than a per-minute rate.</dd>

  <dt id="fan-club">Fan Club</dt>
  <dd>A subscription with up to three tiers you define. It is a way to build recurring
  revenue on the platform. The
  <a href="{{ '/guides/intermediate/fanclub-recurring-revenue/' | relative_url }}">Fan Club guide</a> covers tiers you can deliver every month.</dd>

  <dt id="content-album">Content album</dt>
  <dd>Paid photo or video collections you price yourself and sell as a set.</dd>

  <dt id="upsell-ladder">Upsell ladder</dt>
  <dd>A deliberate sequence of offers at rising price points — from a 5-token reaction to
  a private — each with clear value. The alternative is one price and hope. The
  <a href="{{ '/guides/intermediate/offer-architecture/' | relative_url }}">upsell ladder guide</a> builds one step at a time.</dd>
</dl>

## Discovery

<dl class="glossary">
  <dt id="topic">Topic</dt>
  <dd>A short statement of what your room is about. It is visible to viewers and used by the
  platform, so it is worth writing properly rather than leaving blank.</dd>

  <dt id="tag">Tag</dt>
  <dd>A keyword attached to your profile or broadcast that helps viewers find you. Use the
  ones that accurately describe your show; misleading tags hurt retention.</dd>

  <dt id="interests">Interests</dt>
  <dd>Profile categories a viewer can search by, set at My Profile &gt; My Information &gt;
  Interests. Choose the ones that describe you and the show you run, because a viewer who
  searches by a tag expects to find it.</dd>

  <dt id="custom-tags">Custom Tags</dt>
  <dd>Short labels you enter before a stream to describe that night's show. Stripchat allows
  up to 7 tags of up to 25 characters each, using letters, numbers and spaces. They are not
  translated. The
  <a href="{{ '/guides/starter/build-your-profile/' | relative_url }}">profile guide</a>
  covers the rules.</dd>

  <dt id="stream-specifics">Stream Specifics</dt>
  <dd>The panel on the broadcasting page, under My Details, where you apply for a special
  category and select an approved one before a stream. Most applications need a short sample
  video of the real show. The
  <a href="{{ '/guides/intermediate/seasonal-and-special-categories/' | relative_url }}">special categories guide</a>
  walks through the application.</dd>

  <dt id="show-activities">Show activities <span id="willingness-filters">(Willingness filters)</span></dt>
  <dd>The two fields in My Show's Controls on the broadcasting page: <strong>In public shows
  I do</strong> and <strong>In Private shows I also do</strong>. The first lists activities you
  perform in all types of shows. The second lists activities you perform only in Private or
  Exclusive Private shows, and you can add your own custom activities there. Viewers can
  filter rooms by these activities; the browse filter group is called Willingness. Stripchat
  says the activities you select also appear in your Private menu, where a viewer can request
  them. List only what you really offer, and keep private-only items off the public list. The
  <a href="{{ '/guides/starter/build-your-profile/' | relative_url }}">profile guide</a>
  covers the fields and how they differ from Interests, Custom Tags and Stream Specifics.</dd>

  <dt id="flirting-mode">Flirting Mode</dt>
  <dd>Stripchat's non-nude mode for public shows, switched on at My Profile &gt; Flirting
  Mode. Nudity and sexual activity move to the paid and private parts of your profile. Your
  room is placed in the Flirting category, and Stripchat says stream quality should be at
  least 720p. The
  <a href="{{ '/guides/intermediate/non-nude-and-flirting-mode/' | relative_url }}">non-nude guide</a>
  lists the public show rules.</dd>

  <dt id="vtuber">VTuber</dt>
  <dd>A special category for streams that use an animated 2D or 3D avatar instead of a
  face. Stripchat requires facial and motion tracking, a distinct personality, voice or
  story, a themed background and a short stream-specific video. The video shows you
  without the character and then switches it on. Still images and static overlays are
  rejected, and streaming without the character in this category is prohibited. The
  <a href="{{ '/guides/intermediate/seasonal-and-special-categories/' | relative_url }}">special categories guide</a>
  covers the application.</dd>

  <dt id="new-model-window">New Model window</dt>
  <dd>Stripchat's promotion for new models: up to 30 days and 80 streaming hours, ending
  when either limit is reached. It gives a “NEW” badge and placement in the New Models
  category. It is not a reason to overwork — the promotion is context, not a target. The
  <a href="{{ '/guides/starter/getting-discovered/' | relative_url }}">discovery guide</a> covers how to use it deliberately.</dd>

  <dt id="contest">Contest</dt>
  <dd>Short competitions, including a 3-Hour Contest every three hours and a Monthly
  Contest based on StripPoints. The 3-Hour ranking uses tokens earned and unique paying
  viewers in that window; offline tips and tokens from monetized content do not count.</dd>

  <dt id="boost-time">Boost Time</dt>
  <dd>A Stripchat event that doubles StripPoints. Stripchat publishes separate links for
  girls, men, couples and trans performers. It changes the numbers, so note it when you
  review a test or a contest window.</dd>

  <dt id="king">King</dt>
  <dd>Stripchat's label for the highest tipper in 12 hours of broadcasting in your room. You
  set the minimum tokens it takes to become King, from 0 to 500 tokens or a custom amount,
  and you can change that setting only while you are offline. The Tip Reaction Bot can thank
  each new King.</dd>

  <dt id="knights">Knights</dt>
  <dd>Trusted Ultimate users you appoint to mute another user for 24 hours. Stripchat limits
  you to 25 and asks you to get consent first. You appoint them from the chat user card.</dd>

  <dt id="blocked-words">Blocked Words and Phrases</dt>
  <dd>A filter of up to 300 words or phrases, in any language, that hides those messages from
  you and from the rest of the room. The sender still sees their own text. Set it in Settings
  and Privacy.</dd>

  <dt id="lurker">Lurker</dt>
  <dd>A viewer who watches without chatting or spending. Greet them; some become
  regulars.</dd>

  <dt id="regular">Regular</dt>
  <dd>A viewer who returns on a rhythm. Retention work compounds, which is why regulars
  matter. The
  <a href="{{ '/guides/starter/retention-community/' | relative_url }}">retention guide</a> turns that into a routine.</dd>
</dl>

## Chat and moderation

<dl class="glossary">
  <dt id="hide-grey-users-messages">Hide Grey users' messages</dt>
  <dd>A chat setting that hides messages from Grey users from your view. Other viewers
  still see the messages. You can undo it in the chat settings at any time. Stripchat
  warns that enabling it may reduce chat activity and interaction in your room. The
  <a href="{{ '/guides/intermediate/disabled-and-chronically-ill-models/' | relative_url }}">disabled and chronically ill models guide</a>
  covers quiet-room settings.</dd>

  <dt id="message-translation">Message Translation</dt>
  <dd>A setting in Settings and Privacy that turns the messages you receive in public
  and private chats into your chosen language. A small symbol appears beside each
  message; click it to see the translation. Stripchat says users cannot translate
  messages from you, so keep your replies short and clear. The
  <a href="{{ '/guides/intermediate/disabled-and-chronically-ill-models/' | relative_url }}">disabled and chronically ill models guide</a>
  and the
  <a href="{{ '/guides/intermediate/persona-brand-positioning/' | relative_url }}">persona guide</a>
  cover it.</dd>

  <dt id="who-can-chat">Who can chat</dt>
  <dd>A panel in My Show Controls where you choose who can type in your room: users who
  have bought tokens or subscriptions, or registered users with verified email addresses.
  Stripchat recommends the verified-email option. If Hide Grey users' messages is on, it
  turns off when you limit chat to users who have bought tokens. The
  <a href="{{ '/guides/intermediate/chat-moderation/' | relative_url }}">chat moderation guide</a>
  covers the settings.</dd>

  <dt id="silencing-guests">Silencing Guests</dt>
  <dd>A gentler option than a ban for unpleasant guests, set under Who can chat. Stripchat
  warns that it may reduce traffic in your room, and suggests banning or muting a
  specific rude user instead. The
  <a href="{{ '/guides/intermediate/chat-moderation/' | relative_url }}">chat moderation guide</a>
  covers the controls.</dd>
</dl>

## Safety and legal

<dl class="glossary">
  <dt id="age-verification">Age verification</dt>
  <dd>The ID and identity checks required before you can broadcast or be paid. Do it once,
  carefully, with documents that match your payment details.</dd>

  <dt id="kyc">KYC</dt>
  <dd>"Know your customer" — the identity and anti-money-laundering checks payment
  providers run. It is why your payout name must match your ID.</dd>

  <dt id="geoblock">Geo-blocking</dt>
  <dd>Blocking your stream in specific countries or regions, usually to keep it away from
  where you live or where your family is. The
  <a href="{{ '/guides/starter/legal-privacy-safety/' | relative_url }}">privacy guide</a> covers what a block can and cannot hide.</dd>

  <dt id="doxxing">Doxxing</dt>
  <dd>Linking your work identity to your real name, address or family. The main reason to
  separate emails, phone numbers, payment accounts and photos from your civilian life. The
  <a href="{{ '/guides/staying-safe/online/doxxing-harassment-and-leaks/' | relative_url }}">doxxing and leaks guide</a> walks through the first 48 hours.</dd>

  <dt id="dmca">DMCA</dt>
  <dd>The copyright takedown process. It matters to you in two directions: protecting your
  own content from reposting, and not using other people's music or footage without
  permission. The
  <a href="{{ '/resources/takedown-and-leaks/' | relative_url }}">takedown and leak response pack</a>
  has a first-hour checklist and request fields.</dd>

  <dt id="model-release">Model release</dt>
  <dd>A signed consent form from anyone else who appears on camera. No release, no
  broadcast: ignoring it can break the platform rules and leave you without a consent record.
  The
  <a href="{{ '/guides/starter/streaming-with-other-people/' | relative_url }}">streaming with other people guide</a> covers releases and guest limits.</dd>

  <dt id="account-holder">Account Holder</dt>
  <dd>The first approved person on a Stripchat account. Stripchat sets the role
  automatically and does not change it later. On a group account the Account Holder must be
  on camera during every stream; on an independent account, Stripchat pays only the Account
  Holder. The
  <a href="{{ '/guides/starter/streaming-with-other-people/' | relative_url }}">accounts guide</a>
  covers the rules.</dd>

  <dt id="current-show-persons">Current Show Persons</dt>
  <dd>The panel on the My Details tab in the broadcast preview where you list who is
  streaming with you. You select the same people in the confirmation panel after you click
  START SHOW. On a group account, a missing Account Holder is a rule breach.</dd>

  <dt id="studio-account">Studio account</dt>
  <dd>A Stripchat account attached to a studio. An account created by a studio belongs to the
  studio, and only the studio can detach it. Stripchat pays the studio, and the studio pays
  the models. The
  <a href="{{ '/guides/advanced/studio-agency-operations/' | relative_url }}">studio guide</a>
  lists what to check before you join one.</dd>
</dl>

## My.Club

<dl class="glossary">
  <dt id="membership">Membership</dt>
  <dd>The paid subscription that lets a fan join a My.Club creator's club. Creators keep 80%
  of membership fees, tips and content sold through messages; check the current terms for
  other features.</dd>

  <dt id="request-menu">Request Menu</dt>
  <dd>My.Club's menu of made-to-order items, such as a custom photo set or video, each with a
  scope, a price and a delivery period. A purchased request is refunded automatically if you
  miss the period. It is not a Stripchat Tip Menu. The
  <a href="{{ '/guides/myclub/myclub-earning-features/' | relative_url }}">My.Club earning features guide</a>
  covers the settings.</dd>

  <dt id="dream-goal">Dream Goal</dt>
  <dd>A My.Club goal feature. My.Club's rules ban asking users to cover personal expenses and
  name the Dream Goal as the exception, for a project such as a car, a house or a trip.</dd>

  <dt id="digital-twin">Digital Twin</dt>
  <dd>My.Club's AI copy of a creator's profile. It answers fan messages and offers media for
  sale, using the notes, voice recording and photos the creator supplies. The creator can
  switch it off. The
  <a href="{{ '/guides/myclub/myclub-digital-twin/' | relative_url }}">Digital Twin guide</a>
  covers setup.</dd>
</dl>

## Tech

<dl class="glossary">
  <dt id="bitrate">Bitrate</dt>
  <dd>How much data per second your stream uses. Too high for your upload speed causes
  stuttering; too low looks soft. Stability beats resolution. The
  <a href="{{ '/guides/intermediate/stream-production/' | relative_url }}">stream setup guide</a> covers how to set it.</dd>

  <dt id="upload-bandwidth">Upload bandwidth</dt>
  <dd>The speed you can send data at, which is what streaming actually uses. Wired
  connections are more stable than WiFi, and stability is what viewers notice.</dd>

  <dt id="obs">OBS</dt>
  <dd>Open Broadcaster Software — free software for multi-source, scene-based broadcasts.
  Optional, but it is how you get overlays, scenes and better encoding. The
  <a href="{{ '/guides/starter/equipment-tech-setup/' | relative_url }}">cam setup guide</a> covers when you actually need it.</dd>

  <dt id="stream-key">Stream key</dt>
  <dd>The private token that authorises your encoder to broadcast to your account. Treat it
  like a password; if it leaks, reset it.</dd>

  <dt id="latency">Latency</dt>
  <dd>The delay between an action and viewers seeing it. Lower latency makes tips feel
  responsive, which matters for interactive shows.</dd>

  <dt id="plasma-streaming">Phone streaming (Plasma Streaming)</dt>
  <dd>Stripchat's mobile app for broadcasting, which Stripchat describes as external
  streaming software like OBS. Stripchat recommends an iPhone 12 or newer on iOS 18 or later,
  or an Android device on Android 10 or above. The
  <a href="{{ '/guides/starter/equipment-tech-setup/' | relative_url }}">cam setup guide</a>
  covers when a phone is enough.</dd>
</dl>

<p class="callout"><strong>One caveat.</strong> Platform terms, thresholds and feature
names change. If a definition here conflicts with Stripchat's current documentation, the
documentation wins — and please <a href="{{ '/contact/' | relative_url }}">tell us</a> so we
can fix it.</p>

## Sources

Stripchat Help Centre articles, each checked 17 December 2026 unless a later date is shown:

- [How much is a Stripchat token price: value and cost for models](https://support.stripchat.com/hc/en-us/articles/4410734353553-How-much-is-a-Stripchat-token-price-value-and-cost-for-models) (USD 0.05 per token for models; checked 17 December 2026).
- [How much does Stripchat pay: payout percentage explained](https://support.stripchat.com/hc/en-us/articles/4410727786769-How-much-does-Stripchat-pay-payout-percentage-explained) (average above 55% of user spending; checked 17 December 2026).
- [What's StripScore and how to boost it?](https://support.stripchat.com/hc/en-us/articles/5789747683857-What-s-StripScore-and-how-to-boost-it) (revenue accounts for roughly 50–80% of the score; checked 17 December 2026).
- [Stripchat affiliate program and referral system](https://support.stripchat.com/hc/en-us/articles/4410734349585-Stripchat-affiliate-program-and-referral-system) (20% of fan token purchases; the one-time reward; links may not be posted in room chat or on your profile; checked 17 December 2026).
- [What is the Tip Menu](https://support.stripchat.com/hc/en-us/articles/4410727800977-What-is-the-Tip-Menu) (up to 5 saved presets; you are obliged to perform an activity once tipped for it; checked 17 December 2026).
- [Stripchat Community Guidelines](https://support.stripchat.com/hc/en-us/articles/4410728017553-Stripchat-Community-Guidelines) (menus, goals and agreed shows; checked 17 December 2026).
- [What are Goal and Topic and how to set them up](https://support.stripchat.com/hc/en-us/articles/4410734367889-What-are-Goal-and-Topic-and-how-to-set-them-up) (up to 5 Goals queued; Topic; checked 17 December 2026).
- [What is Epic goal?](https://support.stripchat.com/hc/en-us/articles/4410734429073-What-is-Epic-goal) (from 2,000 tokens; visible while you are offline; checked 17 December 2026).
- [Stripchat recording: how to capture private shows](https://support.stripchat.com/hc/en-us/articles/4410734188305-Stripchat-recording-how-to-capture-private-shows) (the Record Show switch covers Private and Exclusive Private; 720p; viewer copy in an Exclusive Private; no download to a device; checked 29 December 2026).
- [How to allow users to record your public shows?](https://support.stripchat.com/hc/en-us/articles/4410740160785-How-to-allow-users-to-record-your-public-shows) (the Record Show switch; checked 17 December 2026).
- [What's Private show rating and how to get it?](https://support.stripchat.com/hc/en-us/articles/5790081409681-What-s-Private-show-rating-and-how-to-get-it) (visible after 10 ratings; 4 to 5; past 6 months; checked 17 December 2026).
- [What is Stripchat Private show?](https://support.stripchat.com/hc/en-us/articles/4410740312721-What-is-Stripchat-Private-show) (spies; checked 17 December 2026).
- [What is an Exclusive Private show?](https://support.stripchat.com/hc/en-us/articles/4410740151057-What-is-an-Exclusive-Private-show) (no spies; Cam2Cam option; checked 17 December 2026).
- [What is Stripchat c2c (Cam2Cam) show?](https://support.stripchat.com/hc/en-us/articles/4410727983121-What-is-Stripchat-c2c-Cam2Cam-show) (8 to 250 tokens per minute; checked 17 December 2026).
- [What is the Spy show?](https://support.stripchat.com/hc/en-us/articles/4410740305809-What-is-the-Spy-show) (15 seconds free; 4 to 60 tokens per minute; checked 17 December 2026).
- [What is Stripchat Spy mode and how to use it?](https://support.stripchat.com/hc/en-us/articles/4410734311441-What-is-Stripchat-Spy-mode-and-how-to-use-it) (block for being away from the camera; checked 17 December 2026).
- [What is minimum duration?](https://support.stripchat.com/hc/en-us/articles/4410734303377-What-is-minimum-duration) (checked 17 December 2026).
- [How to use Personal Offers](https://support.stripchat.com/hc/en-us/articles/32545004774289-How-to-use-Personal-Offers) (2 consecutive days; 30% discount; 7 days to accept; checked 17 December 2026).
- [Flirting Mode Rules](https://support.stripchat.com/hc/en-us/articles/8290754598673-Flirting-Mode-Rules) (checked 17 December 2026).
- [VTubers Category Streaming Rules](https://support.stripchat.com/hc/en-us/articles/40462076360081-VTubers-Category-Streaming-Rules) (checked 17 December 2026).
- [Custom Tags: How to Use Them](https://support.stripchat.com/hc/en-us/articles/48255893485457-Custom-Tags-How-to-Use-Them) (up to 7 tags of 25 characters; checked 17 December 2026).
- [What are Stream Specifics?](https://support.stripchat.com/hc/en-us/articles/4410734287889-What-are-Stream-Specifics) (checked 17 December 2026).
- [Basic Tour for Models](https://support.stripchat.com/hc/en-us/articles/15436960188817-Basic-Tour-for-Models) (My Show's Controls; "In public shows I do" and "In Private shows I also do"; activities appear in the Private menu; checked 29 December 2026).
- [How to get more traffic and become a successful Model](https://support.stripchat.com/hc/en-us/articles/4410727857041-How-to-get-more-traffic-and-become-a-successful-Model) (selecting activities in the two show-activity fields; checked 29 December 2026).
- [What is a promo period for new models?](https://support.stripchat.com/hc/en-us/articles/39752852575121-What-is-a-promo-period-for-new-models) (up to 30 days and 80 streaming hours; checked 17 December 2026).
- [Model Contests](https://support.stripchat.com/hc/en-us/articles/4410727853585-Model-Contests) (3-Hour Contest; Monthly Contest; checked 17 December 2026).
- [Kings and top tippers in your room](https://support.stripchat.com/hc/en-us/articles/4410734421393-Kings-and-top-tippers-in-your-room) (0 to 500 tokens; changed while offline; checked 17 December 2026).
- [Knights](https://support.stripchat.com/hc/en-us/articles/4410727867537-Knights) (up to 25; consent first; checked 17 December 2026).
- [How to filter words and phrases in your chat](https://support.stripchat.com/hc/en-us/articles/4410727680657-How-to-filter-words-and-phrases-in-your-chat) (up to 300 words or phrases; checked 17 December 2026).
- [How to auto-translate messages in public and private chats?](https://support.stripchat.com/hc/en-us/articles/6709088572177-How-to-auto-translate-messages-in-public-and-private-chats) (checked 17 December 2026).
- [Restricting the chat to specific users](https://support.stripchat.com/hc/en-us/articles/4410727792657-Restricting-the-chat-to-specific-users) (who can chat; checked 17 December 2026).
- [Hiding Grey users' messages](https://support.stripchat.com/hc/en-us/articles/4410727797777-Hiding-Grey-users-messages) (may reduce chat activity; checked 17 December 2026).
- [Silencing Guests](https://support.stripchat.com/hc/en-us/articles/4410727816209-Silencing-Guests) (checked 17 December 2026).
- [What is Account Holder?](https://support.stripchat.com/hc/en-us/articles/26434531269521-What-is-Account-Holder) (checked 17 December 2026).
- [How to set up Plasma Streaming](https://support.stripchat.com/hc/en-us/articles/37851042194833-How-to-set-up-Plasma-Streaming) (device recommendations; checked 17 December 2026).

My.Club Help Centre articles, each checked 17 December 2026:

- [How much of the money I earn do I get to keep?](https://help.my.club/hc/en-us/articles/4405385899409-How-much-of-the-money-I-earn-do-I-get-to-keep) (80% of membership fees, tips and content sold through messages; checked 17 December 2026).
- [Can I offer extra content?](https://help.my.club/hc/en-us/articles/10722889660433-Can-I-offer-extra-content) (Request Menu; checked 17 December 2026).
- [My Club rules](https://help.my.club/hc/en-us/articles/4407820465425-My-Club-rules) (the Dream Goal exception; checked 17 December 2026).
- [What is Digital Twin?](https://help.my.club/hc/en-us/articles/23071487851409-What-is-Digital-Twin) (checked 17 December 2026).
