# Contributing to Mandy's House

Thanks for helping. This site gives safety-first, plain-English guides to new
Stripchat models. Every change must keep it accurate, accessible, and free of
trackers.

## Before you open an issue

Check the [guides](https://mandys.house/guides/) first.
The answer may already be published.

Use the issue form that fits your report:

| Form           | Use it for                                                           |
| -------------- | -------------------------------------------------------------------- |
| Bug report     | A page is broken, missing, or behaves badly.                         |
| Improvement    | A change to looks, reading, speed, or navigation.                    |
| Content change | A wrong fact, unclear wording, typo, broken link, or safety problem. |

Blank issues are turned off, so every report arrives with a label and enough
detail to act on.

## Issue labels

The issue forms apply the first label automatically. The triage workflow
(`.github/workflows/triage.yml`) adds `needs-triage` to every new issue and adds
`platform-fact` or `safety` when the content-change form reports those kinds.

| Label           | Applied by                                      |
| --------------- | ----------------------------------------------- |
| `bug`           | Bug report form                                 |
| `enhancement`   | Improvement form                                |
| `content`       | Content change form                             |
| `needs-triage`  | Triage workflow, always                         |
| `platform-fact` | Triage workflow, Outdated platform fact report  |
| `safety`        | Triage workflow, Safety concern report          |

These six labels must exist in the repository settings. All are present today;
if the repository is recreated, create them before enabling the triage workflow,
otherwise `gh issue edit` will fail when it tries to add them.

## Code of Conduct

Everyone who takes part agrees to the [Code of Conduct](CODE_OF_CONDUCT.md).
It is short and written in plain English. Safety comes before everything else.

## Content rules

- **Plain English.** Short sentences, 25 words or fewer. One idea per sentence.
  The full rules are in `.agents/skills/stripchat/references/plain-english.md`.
- **No AI slop.** Avoid the banned words and filler listed in
  `.agents/skills/stripchat/references/deslop.md`.
- **Source platform facts.** Payout amounts, rules, fees, features, and screen
  paths must cite the official Stripchat page and the date you checked it.
- **No tracking.** The site loads no third-party fonts, scripts, ads, or
  analytics. Any change that adds a third-party request will fail the build.

## Pull requests

Run the full check from `mandys-house/` before you push:

```sh
npm run check
```

This runs formatting, JavaScript, CSS, Markdown, and prose linting, then builds
the site and audits links, ids, Liquid output, and sitemaps. The deploy
workflow runs the same gate, and it must pass before anything goes live.

The pull request template repeats the checklist. Fill it in.
