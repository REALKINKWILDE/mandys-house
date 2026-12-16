# Contributing to Mandy's House

Thanks for helping. This site gives safety-first, plain-English guides to new
Stripchat models. Every change must keep it accurate, accessible, and free of
ad trackers and cookies.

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
  paths must cite the official Stripchat page and the date you checked it. My.Club pathway
  guides cite official My.Club pages the same way; the two platforms' rules are separate.
- **No ad tracking.** The site loads no third-party fonts, ads, cookies, or ad trackers.
  The single reviewed exception is the production-gated Umami Cloud analytics script,
  which sets no cookies. It is allowlisted in `mandys-house/_build/check_links.py` and
  permitted by the CSP in `mandys-house/_includes/head.html`. Any other third-party
  request fails the build. The
  CSP enforces the same boundary in visitors' browsers, so changing allowed origins is a
  security decision, not a routine edit. Any analytics change must also update the privacy
  policy and the public copy that describes it.

## Pull requests

`main` is protected: direct pushes are rejected and a pull request is required. Both
required checks — **Format and lint** and **Build and audit** — must pass on an up-to-date
branch before merging; admin bypass is disabled and force pushes and deletions are blocked.
Create a branch, push it, open a PR, and merge once CI is green:

```sh
git switch -c fix/my-change
git add .
git commit -m "Describe the change"
git push -u origin HEAD
gh pr create --fill
```

Run the full check from `mandys-house/` before you push:

```sh
npm run check
npm run content:check
```

`npm run check` runs formatting, JavaScript, CSS, Markdown, and prose linting, then builds
the site and audits links, ids, Liquid output, and sitemaps. CI also runs
`npm audit --audit-level=high` and the content drift check. Only merges to `main` deploy;
Dependabot alerts and security updates, secret scanning, and push protection are enabled on
the repository.

The pull request template repeats the checklist. Fill it in.
