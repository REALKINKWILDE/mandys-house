---
title: "OpSec as a system"
track: safety
pathway: online
stage: advanced
order: 3
subtitle: "Turning good habits into something that survives a bad day."
description: "Turn good habits into a system: four compartments, data minimisation, least privilege, a failure test and a one-page incident runbook."
reading_time: 9
layout: guide-safety
related:
  - accounts-devices-trail
  - doxxing-harassment-and-leaks
  - legal-privacy-safety
  - chat-moderation
date: 2026-12-17
reviewed: 2026-12-17
next_review: 2027-04-17
---
The first two guides in this pathway handle specific problems: set the locks, then manage the incident. This guide is about the structure underneath. The arrangement of identities, devices, money and people decides how much damage one mistake can cause.

Operational security (OpSec) here does not mean espionage. OpSec means four questions you can answer quickly:

- **What do I keep?** (data minimisation)
- **Who can reach it?** (access)
- **What happens if one thing fails?** (damage)
- **What do I do in the first hour?** (runbook)

If you can answer all four without pausing, the system works.

## The four compartments

Separating the stage identity from the legal identity is most of the work. Do it in four places, because a failure in one affects the others.

| Compartment | What lives there | What must never cross |
| --- | --- | --- |
| Identity | Stage name, stage email, stage socials | Real name, employer, family, address |
| Device | Work machine or profile, browser, storage | Personal logins, personal photo library |
| Network | Home connection, virtual private network (VPN), phone plan | Location posted in real time |
| Money | Payout account, business records | Personal current account, shared cards |

You do not need all four to be perfect. You need each one to be deliberate. A model with a personal laptop, a dedicated browser profile, a stage email and a separate payout account is better protected. A model with an expensive second phone and one shared inbox is not.

Start with the [steps to secure the accounts and devices underneath]({{ '/guides/staying-safe/online/accounts-devices-trail/' | relative_url }}).

### Identity

- Choose a stage name that does not collide with your real name or an old username. Search for it before you commit.
- Use the same facts in the stage email, stage handle and stage bio. A stranger should not link two personas.
- **Never** add a personal photo, a real first name in a caption or a landmark that gives your location and date.
- Check old accounts. A forum profile from years ago can carry your real name and a photo.

### Device

- Use a work device or work profile with its own logins.
- Turn on disk encryption, a screen lock and encrypted backups.
- Keep a separate photo library for work content. A phone handed to a friend should not show the wrong camera roll.

### Network

- A home connection is fine. The risk is not the connection but what you say about it. Post your location only after you leave.
- A virtual private network (VPN) changes your apparent location. A VPN is not anonymity. A VPN cannot help if you name your city in chat.
- Phone plans, delivery apps and ride receipts all carry an address. Treat them as part of the identity compartment.
- Do not announce a hotel, a gym or a cafe while you are still there.

### Money

- Use a separate account for platform income, even a basic one. A separate account makes tax and disputes much simpler.
- Keep payout records. Stripchat's Help Centre explains how to download a payout report from Payments History.
- The [guide to payouts and sustainable work]({{ '/guides/starter/money-payouts-burnout/' | relative_url }}) covers the practical side.
- Never let a third party hold the only login to the account that receives your money.

## Data minimisation: the less you keep, the less can leak

Every extra copy of a file is another place it can escape from.

- **Do not keep raw footage longer than you need.** Set a retention window, such as 30 or 90 days, and delete on a schedule.
- **Do not store identity documents in a phone gallery.** If you must keep a copy, keep it encrypted and separate.
- **Close old accounts.** A forum account you created at 19 with your real name is part of your exposure.
- **Check what your platform profile reveals:** galleries, old posts and follower lists.
- **Do not collect personal details you do not need.**
- **Delete, then verify.** A file deleted in one place can still exist in a backup.

If you connect My.Club to your Stripchat account, My.Club creates a separate login and keeps its own verification and payout details. Read [My.Club verification and setup]({{ '/guides/myclub/myclub-verification-setup/' | relative_url }}) and [how to connect My.Club to a Stripchat account]({{ '/guides/myclub/connect-myclub-to-stripchat/' | relative_url }}) before you link the two.

## Least privilege for the people around you

An editor, moderator, assistant, studio staff member or partner who helps with messages is an access decision. Most models never make that decision consciously.

- **Never share your password.** Not with a studio, a virtual assistant or a partner. Where the platform offers role-based or delegated access, use that instead.
- **Give the narrowest access that does the job.** A moderator needs chat tools, not your payout settings.
- **Remove access when the work ends.** A friendly split still needs new logins.
- **A confidentiality agreement creates consequences after a breach. An agreement does not prevent a breach.** Do not share anything you would hate to see published because someone signed a document.
- **Keep the recovery path.** You must be able to open your own email and reset your own password without asking another person.

## Warning signs of too much access

- A manager asks for your email password or a two-factor authentication (2FA) code.
- A partner offers to "hold" your login for you.
- Someone asks to be added as Account Holder or to receive your payouts.
- A person asks for your identity document outside Stripchat's document process.
- A helper wants full control of your account for a share of income.
- You cannot log in without asking someone else first.
- A third person has the password to your payout email.

Speed and secrecy are the two signs to watch.

## Scripts for access conversations

Use these lines when someone asks for more access than the job needs.

- Studio or manager: I do not share my password or 2FA codes. Send me the task and I will complete it in my account.
- Assistant or moderator: Your access is for chat moderation only. You do not need my email, payout settings or documents.
- Payout request: Payments go to the Account Holder. I will send the payout report instead.
- Exit: My access ends on 31 December 2026, and I keep my account email. Please confirm that in writing.
- Urgent contract: I will read this and reply on Friday.

If a platform role exists for the task, use it. If no role exists, keep the account yours.

### Studios and agencies

A studio can be a good arrangement. A studio also changes who controls the account. Stripchat's Help Centre is specific: an account created by a studio belongs to the studio, and Customer Support cannot detach it. The studio must detach it. You can detach an account that was independent before it was linked through support. There is a separate route if the studio has been blocked permanently. The [studio and agency guide]({{ '/guides/advanced/studio-agency-operations/' | relative_url }}) and [working with a studio or agency safely]({{ '/guides/staying-safe/online/working-with-a-studio-or-agency-safely/' | relative_url }}) set out detachment, transfers, documents and payouts in more detail.

Before you sign anything:

- **Keep your own email** on the account if the platform allows it, and your own copies of documents.
- **Know who the Account Holder is.** Stripchat's Help Centre says the Account Holder is the lead model present in every broadcast. On independent accounts, the Account Holder receives all payments. Each account has one Account Holder, and the account cannot simply swap the holder later.
- **Ask what happens on exit**, in writing, before you need the answer.
- **Get independent advice** if the contract is long or the money is large. This is general information, not legal advice.
- **Check the Studio Rules** if a studio controls your space or schedule. The official rules cover age verification, coercion, working conditions and reporting.

## Test one failure at a time

For each compartment, ask: if this one thing were exposed tomorrow, what would happen?

- If losing your stage email would expose your real inbox, the compartments are not separate.
- If one leaked photo would reveal your address, the room reveals too much.
- If one person leaving could take your income, the money side is too concentrated.
- If one password reset could lock you out permanently, the recovery path is broken.

You cannot remove risk. You can make each failure survivable.

## The incident runbook

Write this page before you need it. Keep one page, somewhere offline.

- **Who to tell first:** one name and one number.
- **What to change, in order:** email password, platform password, check payout details, sign out sessions.
- **Where evidence goes:** a folder, and a note of what normal looks like in payout settings.
- **Which reports to file:** platform report, copyright takedown request, host abuse form, search removal.
- **Who handles what** if someone helps you, and who has authority to post publicly.
- **A stop rule:** no permanent decision in the first 48 hours.

Example one-page runbook:

1. Call: [name] at [number].
2. Change: email password, then Stripchat password, then check payout settings, then sign out all sessions.
3. Evidence: folder "incident 2026-12-12" with screenshots, links and times in Coordinated Universal Time (UTC).
4. Reports: chat message report, account report, copyright takedown request, host abuse form, search removal.
5. Public voice: only [name] may post. No permanent decision before [date].

Run one practice session. Sit down and say the scenario aloud: "A recording from last Tuesday is on a video site and someone messaged my sister." Walk each step. You will find the gaps in 10 minutes. Finding a gap then is cheaper than finding it at 03:00.

Read [how to run the first 48 hours after a leak]({{ '/guides/staying-safe/online/doxxing-harassment-and-leaks/' | relative_url }}) alongside your runbook.

## What a system cannot fix

No system stops a determined person, undoes a screenshot or makes platform moderation faster. The [limits of privacy controls]({{ '/guides/starter/legal-privacy-safety/' | relative_url }}) guide covers the country block, the VPN bypass and re-uploads.

You can still [keep personal details out of chat]({{ '/guides/intermediate/chat-moderation/' | relative_url }}) on every stream.

The system can make the common case a contained inconvenience. A curious stranger or a careless mistake should not become a catastrophe. The afternoon spent preparing is worth it.

## Checklist

- [ ] Four compartments named, and each one deliberate.
- [ ] Stage name and email checked for collisions with my real identity.
- [ ] Work profile or device with its own logins.
- [ ] Encrypted backups; no unencrypted work content.
- [ ] Separate account for platform income.
- [ ] Retention window decided, and a deletion habit.
- [ ] Nobody else holds my account password.
- [ ] If in a studio: know who the Account Holder is and what exit looks like.
- [ ] Failure test run on each compartment.
- [ ] One-page runbook written and stored offline.
- [ ] One practice session done, gaps noted.

## Sources

- Stripchat Help Centre — [What is Account Holder?](https://support.stripchat.com/hc/en-us/articles/26434531269521-What-is-Account-Holder) (lead model, payments, one holder; checked 17 December 2026).
- Stripchat Help Centre — [How to detach my model account from a Studio?](https://support.stripchat.com/hc/en-us/articles/12674203404305-How-to-detach-my-model-account-from-a-Studio) (ownership and detachment; checked 17 December 2026).
- Stripchat Help Centre — [How to detach my model account from a blocked Studio](https://support.stripchat.com/hc/en-us/articles/12674007413137-How-to-detach-my-model-account-from-a-blocked-Studio) (checked 17 December 2026).
- Stripchat Help Centre — [How to download your payout report](https://support.stripchat.com/hc/en-us/articles/4410734106769-How-to-download-your-payout-report) (checked 17 December 2026).
- Stripchat Help Centre — [Studio Rules](https://support.stripchat.com/hc/en-us/articles/19410761348113-Studio-Rules) (age verification, coercion, workplace conditions; checked 17 December 2026).
- Stripchat Help Centre — [Stripchat Community Guidelines](https://support.stripchat.com/hc/en-us/articles/4410728017553-Stripchat-Community-Guidelines) (account access and Account Holder; checked 17 December 2026).
- Stripchat Help Centre — [Two-factor authentication: how to set it up](https://support.stripchat.com/hc/en-us/articles/4410727813137-Two-factor-authentication-how-to-set-it-up) (checked 17 December 2026).
