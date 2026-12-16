# Newsletters on Mandy's House

How to add an email newsletter to a static GitHub Pages site, and which providers are
worth using for this audience.

Last checked: 8 December 2026; analytics context updated 16 December 2026. Quotas, prices
and content policies change — re-check before you commit.

---

## The problem

GitHub Pages serves static files, so a newsletter needs a third party that stores the
list and sends the mail. That is the same shape as the contact form, but the stakes are
higher for two reasons.

**1. Content policy is the deciding factor.** This site is about sex work. Most
mainstream email tools ban "adult content", and some ban links to adult platforms. Even a
non-explicit, safety-first newsletter about Stripchat can be judged as adult entertainment
by an automated review. A provider with a strict policy is a suspension waiting to happen,
and a suspended account takes the subscriber list with it.

**2. A mailing list is personal data.** Under UK GDPR and EU GDPR you need a lawful basis,
a clear sign-up, a confirmation step, an easy unsubscribe, and a way to delete a person's
data. The site also promises no cookies and no ad tracking, and most newsletter tools add
an invisible open-tracking pixel and rewrite every link for click tracking. That is a
tracking technology, even if it is not a cookie.

So the requirements are narrower than "the biggest brand".

---

## What this project actually needs

1. **A content policy that does not ban the subject.** Non-explicit education should be
   allowed, and links to the site's own guides should not be treated as porn.
2. **A sign-up form that works without JavaScript.** A normal HTML `POST`, like the
   contact form.
3. **Double opt-in.** The subscriber confirms by email. It proves consent and cuts spam
   complaints.
4. **Open and click tracking that can be turned off.** Or, if it cannot, a privacy page
   that says so plainly.
5. **Custom HTML email templates.** The template in `email/newsletter-template.html` is
   not useful if the provider only allows its own drag-and-drop editor.
6. **Exportable subscribers.** You must be able to leave with the list as a CSV.
7. **Free, or close to it.** This site has no revenue.
8. **A UK/EU data story that a reader can understand.**

---

## The short list

The "Adult content" column is the one that matters. "Banned" means the provider's own
acceptable-use policy or terms prohibit sexually explicit content, or adult-adjacent
services, in a way that puts this newsletter at risk.

| Provider | Free tier | Adult content | Tracking off | Plain HTML form | Custom HTML | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| **Buttondown** | First **100 subscribers** | **Not banned.** Policy bans violence, impersonation and IP infringement only | **Yes — no data collected by default** | Yes | Yes (HTML, Markdown, API) | Privacy-first, custom domain, RSS-to-email, CLI. Small independent company; paid after 100 |
| **Substack** | Free to publish | Allowed with age gating (check current Content Guidelines) | No — opens tracked, platform analytics | Platform form only | Limited (editor, not a raw template) | Platform branding, recommendation network, 10% of paid subscriptions. Not single-origin |
| **Mailchimp** | **250 contacts**, max 500 emails/month or 250/day | **Banned:** "pornography/sexually explicit"; adult entertainment under extra scrutiny | No | Yes | Create on free; send custom-coded templates on paid | The brand everyone suggests, and the wrong fit here |
| **Beehiiv** | Up to **2,500 subscribers**, unlimited sends | **Banned:** explicitly names "adult webcam streams" and links to adult platforms | No | Yes | Yes | Generous free tier, but the policy rules this site out |
| **Kit** (ConvertKit) | Free tier exists (check limits) | **Banned:** "obscene, pornographic, sexually explicit" | No | Yes | Yes | Popular with creators; not for this subject |
| **MailerLite** | Free tier exists (check limits) | Mainstream policy; check before committing | No | Yes | Yes | Heavily tracked marketing site; verify the AUP |
| **Ghost** (self-hosted) | Software free | You decide | Configurable | Yes | Yes | Your SMTP provider still has an AUP; you run the server |
| **Listmonk** (self-hosted) | Free, open source | You decide | Configurable | Yes | Yes | Content-neutral software; needs an SMTP provider or your own MTA |

Verified from the providers' own pages on 8 December 2026: the Mailchimp free limits and
AUP, the Beehiiv limits and AUP, the Buttondown limits, features and content policy, the
Kit terms, and the Substack terms. Treat every other cell as "check the current page".

---

## Recommendation

### Start here: Buttondown

It wins on the two things this site cannot compromise on.

**The content policy does not ban the subject.** Buttondown's terms list three
prohibitions — violence against a protected group, malicious impersonation, and
intellectual-property infringement. There is no adult-content clause. That is not a
guarantee, but it is a very different starting point from Mailchimp or Beehiiv.

**It is privacy-first by default.** Buttondown says it does not collect data about you or
your subscribers unless you switch analytics on. That fits a site that already uses
Umami analytics with no cookies and refuses ad tracking. You can still turn analytics on
later, but the default is the honest one.

It also fits the mechanics: a plain HTML sign-up form, double opt-in, a custom domain, an
exportable list, Markdown or HTML, an RSS-to-email add-on (useful for the daily journal),
and a first-party API and CLI. The free tier covers the first 100 subscribers; paid plans
scale with the list.

The trade-offs, stated honestly:

- It is a small, independent company. That is why it is cheap and privacy-first, and also
  a reliability risk. Export the list regularly.
- It is not a growth machine. There is no recommendation network or built-in ad market.
  For this site, that is a feature.
- Paid plans start after 100 subscribers. Check the current slider before you plan.
- Merge tags and template support are documented but less famous than Mailchimp's. Test
  the first send in a real inbox.

### If you need a platform and explicit-content tolerance: Substack

Substack's terms do not ban adult content outright, and the platform supports marking a
publication as explicit. It is free to publish, and it handles payments if you ever add a
paid tier.

But it is a platform, not a tool. Readers subscribe on Substack, the publication carries
Substack branding, opens are tracked, and the recommendation network is part of the
product. You also cannot drop in the HTML template below; you write in their editor. Use
it only if reach or monetisation matters more than the single-origin privacy promise.

### If you want no provider policy at all: self-hosted Ghost or Listmonk

Ghost and Listmonk are software you run. The content policy is yours. But your SMTP
provider — Mailgun, Amazon SES, Postmark — still has an acceptable-use policy, and most of
them restrict adult content too. To escape that you would run your own mail server, which
means deliverability work, IP reputation, abuse handling and a server to keep patched.

This is the right answer only if you enjoy maintaining infrastructure.

### Do not use Mailchimp

It is the default suggestion, and it is the worst fit here. The free tier is now **250
contacts** with a maximum of **500 emails a month (250 a day)**. More importantly, its
acceptable-use policy bans "pornography/sexually explicit content" and puts "adult
entertainment/novelty items" under additional scrutiny. A newsletter about working safely
on Stripchat is exactly the kind of account that gets reviewed and, sometimes, suspended.
The custom-coded template feature is also only sendable on a paid plan.

---

## Wiring it up

### 1. Add a sign-up form that works without JavaScript

Buttondown's embed form is a normal HTML `POST`, so it works with scripting off:

```html
<form
  action="https://buttondown.com/api/emails/embed-subscribe/YOUR_USERNAME"
  method="post"
>
  <label for="bd-email">Email address</label>
  <input id="bd-email" type="email" name="email" autocomplete="email" required>
  <input type="hidden" name="embed" value="1">
  <button type="submit">Subscribe</button>
</form>
```

Check the current endpoint in Buttondown's docs before you paste it. Keep the label real,
keep the button at least 44px tall, and do not add a CAPTCHA.

### 2. Turn on double opt-in

In Buttondown, enable the confirmation email. A subscriber is not on the list until they
click the link. That is the consent record, and it is what makes the list defensible under
GDPR.

### 3. Add the privacy disclosure

The privacy page currently describes the site's analytics (which sets no cookies) and says
there is no newsletter. That second part stops being true the moment you switch this on.
Add a section under "What I collect" after the analytics paragraphs:

> **Newsletter.** If you subscribe, [provider] stores your email address so it can send
> you the newsletter. I use it only to send the newsletter; I do not add you to any other
> list or share it. Every email has a one-click unsubscribe link. [Provider]'s privacy
> policy is at [link].

If the provider tracks opens or clicks, say so, and say how a reader can avoid it (for
example, by blocking remote images). If you use Buttondown with analytics off, say that
too — it is a selling point.

Also update the front-matter description and the sentence in "What I collect" on
`/privacy/` that says there is no newsletter signup.

### 4. Add the sign-up page

Create `newsletter/index.md` with the form, one short promise ("One email a week. No ads.
Unsubscribe in one click."), and a link to the privacy page. Add it to the footer's "Site"
column and, if you want, the mobile "Elsewhere" group.

### 5. Add the email template

`email/newsletter-template.html` is ready to adapt. It is a 600px, table-based,
inline-CSS template with an Outlook VML button, a mobile breakpoint and a best-effort dark
mode. It uses no images and no web fonts, so it reads with images blocked and does not
load a third-party asset.

Replace the `{{ … }}` placeholders with your provider's merge tags. Common mappings:

| Placeholder | Mailchimp | Buttondown |
| --- | --- | --- |
| `{{ first_name }}` | `*|FNAME|*` | Check the current docs |
| `{{ unsubscribe_url }}` | `*|UNSUB|*` | `{{ unsubscribe_url }}` |
| `{{ preferences_url }}` | `*|UPDATE_PROFILE|*` | Check the current docs |
| `{{ preview_text }}` | `*|MC_PREVIEW_TEXT|*` | Check the current docs |
| `{{ postal_address }}` | `*|LIST:ADDRESS|*` | Set in account settings |
| `{{ year }}` | `*|CURRENT_YEAR|*` | Check the current docs |

The template does not use `first_name` by default; the table lists it in case you want to
add a greeting. If a provider does not support a tag, hard-code the value rather than ship
a literal `{{ … }}` to subscribers.

---

## Content policy reality check

- **Non-explicit is not the same as allowed.** Providers judge the account, not a single
  sentence. Keep the newsletter educational: no explicit images, no graphic descriptions,
  no promotional copy for adult platforms. Link to your own guides, which are already
  written to that standard.
- **Keep the list portable.** Export a CSV after every send, or at least monthly. A
  suspension should cost you a week of growth, not the audience.
- **Never import a bought list.** Use double opt-in and say where the address came from.
- **Do not use the newsletter for explicit content.** The site's writing standard already
  avoids it; keep the email to the same bar.

---

## Testing checklist

Before you announce the newsletter:

- [ ] Submit the form with JavaScript disabled. You reach the confirmation page.
- [ ] The confirmation email arrives; clicking it adds the subscriber.
- [ ] Unsubscribe works in one click, without a login.
- [ ] The email renders in Gmail (web, iOS, Android), Apple Mail, Outlook 2016/2019
      desktop, Outlook.com and one mobile client.
- [ ] With images blocked, the email is still readable and the button still works.
- [ ] Dark mode is legible where the client supports it.
- [ ] Every link is absolute and points at the live site.
- [ ] Run axe over `/newsletter/` at 390 and 1440, light and dark. Expect zero violations.
- [ ] Export the list, then re-import it into a test account to prove there is no lock-in.

---

## Costs, summary

| Path | Monthly cost | Effort | Main risk |
| --- | --- | --- | --- |
| Buttondown free (up to 100) | £0 | 15 minutes | Small provider; export regularly |
| Buttondown paid | Paid per subscriber; check the slider | 15 minutes | Same |
| Substack | £0 (10% of paid subscriptions) | 30 minutes | Platform lock-in and tracking |
| Self-hosted Ghost or Listmonk | Server + SMTP | A day, plus upkeep | Deliverability and maintenance |
| Mailchimp free | £0 | 15 minutes | 250-contact cap and adult-content policy |

At the scale this site will see in its first year, **Buttondown on the free tier, with
double opt-in and analytics off, is the right call**. Move to a paid tier when you pass
100 subscribers, and keep the CSV export habit.

---

## Sources checked

- Mailchimp pricing and acceptable-use policy (AUP updated 26 September 2025):
  <https://mailchimp.com/pricing/marketing/> and
  <https://mailchimp.com/legal/acceptable_use/>
- Buttondown pricing, features and terms:
  <https://buttondown.com/pricing>, <https://buttondown.com/features> and
  <https://buttondown.com/legal/terms>
- Beehiiv pricing and acceptable-use policy:
  <https://www.beehiiv.com/pricing> and <https://www.beehiiv.com/aup>
- Kit terms of service: <https://kit.com/terms>
- Substack terms of use: <https://substack.com/tos>
- Ghost: <https://ghost.org/pricing/>
- Listmonk: <https://listmonk.app/>
