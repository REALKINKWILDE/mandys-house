# Stripchat platform facts: source-backed reference

**Checked:** 2026-12-03. The details below were checked against official Stripchat Support Center content. Platform help articles may be stale, incomplete, or changed without notice; refresh the local archive and re-check the live source and signed-in model dashboard before publication. These are platform descriptions, not independent verification or guarantees.

## Verified official sources

- [Token value for models](https://support.stripchat.com/hc/en-us/articles/4410734353553-How-much-is-a-Stripchat-token-price-value-and-cost-for-models): Help Center says 1 token is $0.05 for a model.
- [Payout percentage explanation](https://support.stripchat.com/hc/en-us/articles/4410727786769-How-much-does-Stripchat-pay-payout-percentage-explained): describes an average above 55% of user spending and explains why package size changes the percentage while model token value remains $0.05. Do not reduce this to a universal share.
- [StripScore](https://support.stripchat.com/hc/en-us/articles/5789747683857-What-s-StripScore-and-how-to-boost-it): platform says StripScore reflects multiple factors, including revenue (roughly 50–80% according to its page), profile, stream quality, settings, Tip Menu, goals/topics, galleries, and private-show ratings. This is an opaque platform ranking description, not independent evidence of how much any specific action will affect ranking.
- [New Model Promotion](https://support.stripchat.com/hc/en-us/articles/39752852575121-What-is-a-promo-period-for-new-models): current help page says up to 30 days and 80 streaming hours, ending at whichever limit is reached first. Do not encourage overwork to use all hours.
- [Payout options, frequency and minimums](https://support.stripchat.com/hc/en-us/articles/4410727897873-Stripchat-payment-methods-and-options-frequency-and-minimum-amounts): payouts are processed every Tuesday, and International Wire every other Tuesday. A change to payment settings made on Monday or Tuesday cancels that week's payout. Minimum, fee and delivery time vary by method and provider; check the current page and your Payment Settings before relying on any figure.
- [Payout timing by providers](https://support.stripchat.com/hc/en-us/articles/4410734341137-Payout-timing-by-providers): delivery estimates vary by provider and can take business days; don't describe all payouts as instant.
- [How to make money / earning methods](https://support.stripchat.com/hc/en-us/articles/4410734356753-How-to-make-money-on-Stripchat-ways-to-earn): feature list. Check individual features for current terms and capabilities.
- [Tip Menu](https://support.stripchat.com/hc/en-us/articles/4410727800977-What-is-the-Tip-Menu): describes priced activities and says the model is obliged to perform an activity after receiving its Tip Menu payment. List only activities the performer is willing and able to fulfill; verify current support/refund options if a request cannot be fulfilled.
- [Non-token payments](https://support.stripchat.com/hc/en-us/articles/4410734337809-Getting-paid-in-other-ways-than-tokens): the Help Center says accepting payments other than tokens for platform activity is prohibited. Cite this as a platform rule, not merely general advice.
- [Tax filing](https://support.stripchat.com/hc/en-us/articles/4410734330257-Filing-tax-returns): says models are responsible for declaring earnings and filing their tax forms. Local duties vary; direct readers to official local guidance or a qualified adviser.
- [Technical / model platform guide](https://support.stripchat.com/hc/en-us/articles/15307096703889-How-does-Stripchat-work-guide-for-models-and-studios): includes technical advice, but its figures differ within the page. Check the current setup documentation; distinguish minimum requirements from recommendations and avoid calling 1080p mandatory without a direct current source.
- [Country and region blocking](https://support.stripchat.com/hc/en-us/articles/4410734359953-GEO-blocking-blocking-your-account-from-being-seen-in-specific-countries): geo-blocking is a limited visibility control and may affect traffic. VPNs and content copying mean it cannot guarantee anonymity.
- [Two-factor authentication](https://support.stripchat.com/hc/en-us/articles/4410727813137-Two-factor-authentication-how-to-set-it-up): help page for account security; check current UI steps before reproducing them.
- [Stripchat Community Guidelines](https://support.stripchat.com/hc/en-us/articles/4410728017553-Stripchat-Community-Guidelines): this is now the single published rule document — the older "Rules for Models" page is not separately published in the current snapshot. It covers verification, permitted content, spam and off-platform advertising, tip menu and goal obligations, account access, and enforcement. Check this exact page before describing prohibited content, participant verification, recordings, or enforcement.

## Safe statements and caveats

- Token value × tokens received is a gross platform calculation, not a forecast, net income, or tax calculation.
- Revenue per hour appears in Stripchat's own StripScore description; this does not substantiate claims that shorter/intense streams outperform longer streams. Avoid extrapolating or presenting an alleged algorithm hack.
- Official promotion details should be phrased as the platform currently describes them and rechecked before publication.
- Payout providers, minimums, fees, timing, and country eligibility are account-specific or changeable. Use Payment Settings and current payout articles rather than static generalized figures.
- A platform feature or rule described by a Stripchat help article should be attributed to Stripchat, not represented as independently validated or universally applicable law.

## Refresh workflow

Run `python3 scrape_stripchat_support.py` from the project root to refresh `stripchat-academy/support-center/`. The script uses the public Zendesk Help Center API, saves article Markdown with canonical source URLs and retrieval timestamps, and updates `index.json` and `README.md`. Review the generated diff, especially changed rules, payout tables, and articles marked unpublished or missing. Do not use a local snapshot as a substitute for checking current rules.
