---
title: "OpSec as a system"
track: safety
pathway: online
stage: advanced
order: 3
subtitle: "Turning good habits into something that survives a bad day."
description: "Turn good habits into a system: four compartments, data minimisation, least privilege, a failure test and a one-page incident runbook."
reading_time: 6
layout: guide-safety
related:
  - accounts-devices-trail
  - legal-privacy-safety
  - chat-moderation
date: 2026-12-15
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
| Network | Home connection, VPN, phone plan | Location posted in real time |
| Money | Payout account, business records | Personal current account, shared cards |

You do not need all four to be perfect. You need each one to be deliberate. A model with a personal laptop, a dedicated browser profile, a stage email and a separate payout account is better protected. An expensive second phone with one inbox protects less.

### Identity

- Choose a stage name that does not collide with your real name or an old username. Search for it before you commit.
- Use the same facts in the stage email, stage handle and stage bio, so a stranger cannot link two personas.
- **Never** add a personal photo, a real first name in a caption, or a landmark that gives your location and date.

### Device

- Use a work device or work profile with its own logins.
- Turn on disk encryption, a screen lock and encrypted backups.
- Keep a separate photo library for work content, so a phone handed to a friend does not show the wrong camera roll.
- Do not use "remember me" on shared hardware.

### Network

- A home connection is fine. The risk is not the connection but what you say about it. Post your location only after you leave.
- A virtual private network (VPN) changes your apparent location. A VPN is not anonymity. A VPN cannot help if you name your city in chat, and a determined person has other signals.
- Phone plans, delivery apps and ride receipts all carry an address. Treat them as part of the identity compartment.

### Money

- Use a separate account for platform income, even a basic one. A separate account makes tax and disputes much simpler.
- Keep payout records. Stripchat publishes a payout report download. The [earnings guide]({{ site.baseurl }}/guides/starter/money-payouts-burnout/) covers the practical side.
- Never let a third party hold the only login to the account that receives your money.

## Data minimisation: the less you keep, the less can leak

Every extra copy of a file is another place it can escape from.

- **Do not keep raw footage longer than you need.** Set a retention window, such as 30 days or 90 days, and delete on a schedule.
- **Do not store identity documents in a phone gallery.** If you must keep a copy, keep it encrypted and separate.
- **Close old accounts.** A forum account you created at 19 with your real name is part of your exposure.
- **Check what your platform profile reveals:** galleries, old posts, follower lists.
- **Delete, then verify.** A file deleted in one place can still exist in a backup.

## Least privilege for the people around you

An editor, moderator, assistant, studio staff member or partner who helps with messages is an access decision. Most models never make that decision consciously.

- **Never share your password.** Not with a studio, a virtual assistant or a partner. Where the platform offers role-based or delegated access, use that instead. Where it does not, keep the account yours and let people work through you.
- **Give the narrowest access that does the job.** A moderator needs chat tools, not your payout settings.
- **Remove access when the work ends.** A friendly split still needs new logins.
- **A confidentiality agreement creates consequences after a breach. An agreement does not prevent a breach.** Do not share anything you would be devastated to see published because someone signed a document.

### Studios and agencies

A studio can be a good arrangement. A studio also changes who controls the account. Stripchat's documentation is specific: an account created by a studio belongs to the studio, and Customer Support cannot detach it. The studio has to detach it. You can detach an account that was independent before it was linked through support. There is a separate route if the studio has been permanently blocked.

Before you sign anything:

- **Keep your own email** on the account if the platform allows it, and your own copies of documents.
- **Know who the Account Holder is.** Stripchat's documentation says the Account Holder is the lead model present in every broadcast. On independent accounts, the Account Holder is the person who receives payments. A group account has only one Account Holder, and the account cannot simply swap the holder later.
- **Ask what happens on exit**, in writing, before you need the answer.
- **Get independent advice** if the contract is long or the money is large. This is general information, not legal advice.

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
- **Which reports to file:** platform report, DMCA request, host abuse form, search removal.
- **Who handles what** if someone helps you, and who has authority to post publicly.
- **A stop rule:** no permanent decision in the first 48 hours.

Run one practice session. Sit down and say the scenario aloud: "A recording from last Tuesday is on a video site and someone messaged my sister." Walk each step. You will find the gaps in 10 minutes, and finding a gap then is cheaper than finding it at 03:00.

## What a system cannot fix

- The system cannot stop a determined person with real resources.
- A system cannot undo a screenshot.
- No system makes a platform's moderation faster.
- No system makes you feel safe on a day when you do not.

The system can make the common case a contained inconvenience. A curious stranger, an angry viewer or a careless mistake should not become a catastrophe. The realistic target is a contained inconvenience, and the afternoon spent preparing is worth it.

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

- Stripchat Help Centre — [What is Account Holder?](https://support.stripchat.com/hc/en-us/articles/26434531269521-What-is-Account-Holder) (payments and group accounts; checked 3 December 2026).
- Stripchat Help Centre — [How to detach my model account from a Studio?](https://support.stripchat.com/hc/en-us/articles/12674203404305-How-to-detach-my-model-account-from-a-Studio) (ownership and detachment; checked 3 December 2026).
- Stripchat Help Centre — [How to detach my model account from a blocked Studio](https://support.stripchat.com/hc/en-us/articles/12674007413137-How-to-detach-my-model-account-from-a-blocked-Studio) (checked 3 December 2026).
- Stripchat Help Centre — [How to download your payout report](https://support.stripchat.com/hc/en-us/articles/4410734106769-How-to-download-your-payout-report) (checked 3 December 2026).
- Stripchat Help Centre — [Two-factor authentication: how to set it up](https://support.stripchat.com/hc/en-us/articles/4410727813137-Two-factor-authentication-how-to-set-it-up) (checked 3 December 2026).

**Next:** the [in-person pathway]({{ site.baseurl }}/guides/staying-safe/in-person/) applies the same thinking to people who are physically in the room.
