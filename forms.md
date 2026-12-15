# Forms on Mandy's House

How to make the contact form work on GitHub Pages, and which providers are worth using
for this specific site.

Last checked: 4 December 2026. Quotas and prices change — re-check before you commit.

---

## The problem

GitHub Pages serves static files. It cannot run a script when someone submits a form, so
there is no way to receive the submission on the site itself. Every option below is
therefore **a third party that accepts a normal HTML `POST` and forwards it to you**.

That has consequences worth stating plainly, because this site claims "no tracking":

- The provider sees the message content, the submitter's email and their IP address.
- The provider is a data processor. The privacy policy has to say so.
- The form must keep working with JavaScript disabled. Anything that only works as a JS
  widget is out.

---

## What this project actually needs

The form already exists in `_includes/contact-form.html` and posts four fields:

| Field | Name | Notes |
| --- | --- | --- |
| Name | `name` | required |
| Email | `{{ site.data.contact.email_field }}` | configurable, so the reply-to field can match whichever provider you pick |
| Topic | `topic` | a `<select>` with four fixed options |
| Message | `message` | required |

It is hidden until `endpoint` is set in `_data/contact.yml`:

```yaml
# _data/contact.yml (current values)
placeholder: false
email: "info@mandys.house"
endpoint: ""            # ← set this to switch the form on
email_field: "email"
response_time: "Usually within a few days"
```

The contact address is live (`placeholder: false`) and shown as `info@mandys.house`.
Only the form section itself is hidden, because `endpoint` is empty.

So the requirements are narrow:

1. Accepts an arbitrary `POST` with those field names — no fixed schema.
2. Works without JavaScript.
3. Forwards the reply-to address so you can answer directly.
4. Lets the visitor end up on **our** thank-you page, not the provider's.
5. Accessible: no CAPTCHA that fails WCAG 2.2 AAA.
6. Free, or close to it. This site has no revenue.
7. Does not inject a tracking script or an iframe.

---

## The short list

| Provider | Free tier | Custom thank-you page | Honeypot on free | Plain HTML POST | Dashboard | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| **Web3Forms** | 250 submissions/mo | **Yes** | **Yes** (`botcheck`) | Yes | Optional | Access key is public by design; GDPR-friendly claims; 3-year default retention, configurable down to 7 days |
| **Formspree** | 50 submissions/mo | No — paid | Built-in `_gotcha` | Yes | Yes | Best spam filtering (Formshield ML), best docs; Personal is $10/mo billed yearly ($15 monthly) for 200/mo and a custom redirect |
| **Basin** | Free tier exists | Yes | Yes | Yes | Yes | Solid static-site specialist; check current limits |
| **Getform** | Free tier exists | Yes | Yes | Yes | Yes | Similar shape to Formspree; check current limits |
| **Formcarry** | Free tier exists | Yes | Yes | Yes | Yes | Straightforward, EU-friendly positioning; check current limits |
| **Formsubmit.co** | Free, no account | Yes | Yes | Yes | No | Sends straight to your inbox after a one-time activation email. No dashboard, no submission archive. Single small operator — judge the reliability risk yourself |
| **Cloudflare Worker + Resend** | Free tiers on both | Yes (you build it) | Yes (you write it) | Yes | No | Full control, no form-specific third party, but you are running code |

Verified numbers are for Web3Forms and Formspree, read from their pricing pages. The
others are listed because they are the usual alternatives — check their limits before
choosing.

---

## Recommendation

### Start here: Web3Forms

It wins on the two things this site cares about most.

**It is free at the scale this site will ever see.** 250 submissions a month, against a
contact page that will get a handful. Formspree's free tier is 50 and, more importantly,
**will not let you redirect to your own thank-you page** — visitors get a Formspree-branded
"thanks" screen instead. On a site that refuses ads and affiliate links, that branding is
the wrong note. Formspree unlocks the redirect at $10/mo billed yearly.

**The honeypot and the redirect are both on the free tier**, which is not true of the
others in the same way. That means no CAPTCHA is needed at all, which is the only outcome
that keeps the form AAA-accessible.

The trade-offs, stated honestly:

- The access key sits in the HTML. It is an alias for your email address, not a secret.
  Spam risk is real but small at this traffic level; the honeypot handles bots, and
  "Trusted Domains" (paid) adds a second lock later if you ever need it.
- Servers are on AWS, so submissions leave the EU. Say so in the privacy policy.
- There is no rich dashboard on the free tier. You get email.

### If you want a dashboard and a known brand: Formspree

Well documented, good spam filtering, and a real submission archive (30 days on free).
Pay the $10/mo Personal tier if you go this way — otherwise you cannot send people to our
own thank-you page, and the archive is only a month deep.

### If you want no third party at all: Cloudflare Worker

Cloudflare Workers and Resend (or Postmark) both have free tiers that comfortably cover a
contact form. You write about forty lines of code to validate the body and send an email.
You get no dashboard, no spam filtering beyond what you implement, and a deploy pipeline to
maintain — but no form provider in the data path beyond the email API.

This is the right answer only if you enjoy maintaining it.

---

## What to avoid, and why

**Netlify Forms.** The single most common suggestion, and it will not work here. It only
processes forms on sites hosted by Netlify. On GitHub Pages the form submits and nothing
happens.

**Google Forms.** Embeds an iframe, loads Google's scripts, and puts a Google privacy story
between a model and a contact form on a site about staying anonymous. Wrong on every axis.

**Typeform / Jotform / any hosted form page.** A JS-rendered widget on someone else's
domain. Heavy, tracked, and it breaks the no-JavaScript rule.

**reCAPTCHA.** Fails AAA. Use the honeypot, and if you ever need more, Cloudflare Turnstile
has a genuinely accessible mode — not reCAPTCHA.

**A `mailto:` link as the primary route.** It is already there as a fallback in the contact
card, and it should stay there. As the only route it exposes the address to scrapers and
does nothing on a machine with no mail client configured.

---

## Wiring it up

Four changes, all small.

### 1. Point the config at the endpoint

```yaml
# _data/contact.yml
placeholder: false
email: "info@mandys.house"
endpoint: "https://api.web3forms.com/submit"
email_field: "email"
```

`placeholder: false` reveals the address in the contact card. That is already the live
setting for `info@mandys.house`; adding `endpoint` is the switch that turns the form on.

### 2. Add the provider's hidden fields, generically

Web3Forms needs an `access_key` and takes a `redirect`. Rather than hard-code it, let the
data file carry any hidden fields:

```yaml
# _data/contact.yml
hidden:
  access_key: "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
  redirect: "https://mandys.house/thanks/"
```

…and in `_includes/contact-form.html`, immediately inside `<form>`:

```liquid
{%- for field in c.hidden %}
  <input type="hidden" name="{{ field[0] }}" value="{{ field[1] }}">
{%- endfor %}
```

`redirect` must be absolute — most providers reject relative paths here.

### 3. Add a honeypot

The one field a bot will fill and a person will not. It must be hidden from sight and from
assistive tech, but must still be submitted (a `disabled` input is not):

```html
<div hidden aria-hidden="true">
  <label for="cf-website">Leave this field empty</label>
  <input id="cf-website" name="botcheck" type="checkbox" tabindex="-1" autocomplete="off">
</div>
```

`botcheck` is Web3Forms' field name. Formspree uses `_gotcha`; Formsubmit.co is happy with
anything as long as you set it in their config.

### 4. Add the thank-you page

`thanks/index.md`, with the same `layout: page`, `sitemap: false`, and a short message. Keep
it out of the sitemap — it is a destination, not a page anyone should land on from search.

---

## Accessibility notes

- Every input keeps a real `<label for>`. The honeypot's label is inside the hidden block,
  which is correct — it exists for the few tools that still parse it.
- Do not add a CAPTCHA. The combination of honeypot plus provider-side filtering has been
  enough for every site at this traffic level for years.
- If a submission fails because of JavaScript, nothing breaks: the form is a plain `POST`,
  so the browser navigates to the provider and then to `redirect`. The error path is the
  provider's own error page — test it once and, if it is ugly, accept it; it is rare.
- Turn on `required` and `type="email"` (already there) so the browser does the first pass
  of validation without scripting.

---

## Privacy disclosure

The privacy page currently says the site collects nothing. That stays true of the site, but
it is no longer true of the form once you add a provider. Add a paragraph to
`privacy/index.md` under "What I collect":

> **Messages you send.** The contact form is processed by [provider], which receives the
> message, the email address you give for a reply, and your IP address. It is used to
> deliver the message to me and for nothing else. I keep it until the conversation is
> resolved. [Provider]'s own privacy policy is at [link].

That is the minimum. If you pick Web3Forms, also mention the retention window (default
three years, configurable down to seven days — set it short).

---

## Testing checklist

Before switching `placeholder` to `false`:

- [ ] Submit the form with JavaScript disabled. You land on `/thanks/`.
- [ ] Submit with JavaScript on. Same destination.
- [ ] The email arrives, with the reply-to set to the address the visitor typed.
- [ ] The reply-to actually replies — hit reply and check the address in the To: field.
- [ ] Tick the honeypot by hand (temporarily unhide it). The submission is silently
      discarded and no email arrives.
- [ ] Submit with an empty message and a name of `test`. The provider accepts it; make sure
      you agree with the validation it does.
- [ ] Run axe over `/contact/` at 390 and 1440, light and dark. Expect zero violations.
- [ ] Check the form at 390px on a phone: labels above fields, 44px targets, the select
      still usable.
- [ ] Send one real message from an address you control and reply to it end to end.

A quick manual POST, without touching the page:

```sh
curl -s -X POST https://api.web3forms.com/submit \
  -H 'Content-Type: application/json' \
  -d '{"access_key":"YOUR_KEY","name":"Test","email":"you@example.com","message":"hello"}'
```

---

## Costs, summary

| Path | Monthly cost | Handling | Effort |
| --- | --- | --- | --- |
| Web3Forms free | £0 | 250 submissions | 10 minutes |
| Formspree Personal | $10 (billed yearly) | 200 submissions, dashboard, own redirect | 10 minutes |
| Formsubmit.co | £0 | No dashboard, activation email | 5 minutes |
| Cloudflare Worker + Resend | £0 at this volume | You own it | An afternoon, plus upkeep |

At the traffic this site will see for its first year, **Web3Forms on the free tier plus a
honeypot is the right call**. Move to Formspree Personal if you start wanting the archive,
and only build a Worker if a form provider in the data path becomes unacceptable.
