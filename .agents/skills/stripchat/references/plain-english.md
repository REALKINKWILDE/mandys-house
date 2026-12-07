# Plain English that survives translation

Every word on Mandy's House is read by people who may not speak English as a
first language. Many will run the page through Chrome Translate, DeepL, or a
phone keyboard's built-in translation. That is the target reader, and the copy
must be written for them from the first draft — not simplified afterwards.

The rules below come from published plain-language standards rather than taste:
the European Commission's *How to Write Clearly* (written for EU translators),
ISO 24495-1 (plain language), GOV.UK content design guidance, Simple English
Wikipedia's writing rules, and WCAG 3.1.5 Reading Level. They agree on the same
handful of things.

## What we are aiming for

| Measure | Target | Why |
| --- | --- | --- |
| Average sentence length | **12–15 words** | Machine translation degrades sharply past ~20 |
| Longest sentence in a section | **25 words** | Beyond this, meaning gets lost |
| Reading level | **CEFR A2–B1**, reading age 11–13 | Understood by a B1 reader; translates cleanly |
| Flesch reading ease | **60 or higher** | The checker reports this per file |
| Paragraph length | **1–3 sentences** | Long paragraphs hide the main point |
| One idea per sentence | Always | Two ideas in one sentence become two clauses a translator must reorder |

These are averages for instructional prose. A legal note or a quoted policy can
run longer; do not let that pull the rest of the page up with it.

## The rules

### 1. One idea per sentence

Split at every "and", "but", "which", "although" or dash where the two halves
could stand alone.

- ✗ Your first stream is usually quiet and that is normal, but if nobody joins
  after twenty minutes you can change your topic rather than waiting.
- ✓ Your first stream is usually quiet. That is normal. If nobody joins after
  twenty minutes, change your topic. Do not keep waiting.

### 2. Active voice, with a named actor

Passive sentences hide who does the thing, and many languages cannot express
them the same way.

- ✗ The payout is processed on the 15th, and the request must be submitted by
  the 10th.
- ✓ Stripchat processes the payout on the 15th. You must submit the request by
  the 10th.

### 3. Subject, then verb, then object

English tolerates long subjects. Most languages do not. Put the person or thing
at the front.

- ✗ The settings you need to change before your first broadcast are in the
  Privacy tab.
- ✓ You can change these settings in the Privacy tab before your first
  broadcast.

### 4. Use the same word for the same thing

This is the single biggest translation gain. Do not rotate synonyms for style —
a translator cannot know that "tip menu", "price list" and "menu" are the same
object, and will translate them as three different things.

- One term per concept, every time: **Tip Menu**, **private show**, **token**,
  **Fan Club**, **StripScore**, **payout**.
- Never use a pronoun to avoid repeating a noun. "It" and "this" are the two
  most common mistranslations in English source text.
- The site glossary (`/resources/glossary/`) is the authority. If a new term is
  needed, add it there first.

### 5. No idioms, phrasal verbs, or figurative language

Phrasal verbs and idioms have no word-for-word equivalent. They are the fastest
way to produce nonsense in another language.

| Do not write | Write |
| --- | --- |
| get going, get started | start |
| find out | learn, check |
| look into | check, investigate |
| set up | prepare (or "create", for an account) |
| give up | stop |
| keep up with | follow |
| carry out | do |
| bring up | mention |
| put off | delay |
| sort out | fix |
| run out of | use all of |
| come up | happen |
| go through | read, check |
| on top of that | also |
| keep an eye on | watch |
| at the end of the day | finally |
| in the long run | over time |
| a steep learning curve | difficult at first |
| off the record | not recorded |
| cover your tracks | remove the traces |
| once and for all | permanently |

### 6. No vague pronouns

If a sentence starts with "This", "It" or "That", name the thing instead.

- ✗ Screen recording is on by default in some regions. This can cause problems.
- ✗ Screen recording is on by default in some regions. That is why you should
  check it.
- ✓ Screen recording is on by default in some regions. Screen recording can
  cause problems, so check the setting first.

### 7. Avoid noun stacks and nominalisations

English builds meaning by stacking nouns. Most languages need prepositions, and
translators guess. Turn the stack back into a verb.

- ✗ account verification document upload requirement
- ✓ the documents you must upload to verify your account
- ✗ pricing strategy implementation
- ✓ how to set your prices

Likewise: "make a decision" → "decide"; "provide assistance" → "help";
"perform an analysis" → "analyse".

### 8. Do not open with a participle clause

"Having set up your account, you can…" and "Once verified, the model…" are
classic English constructions that translate badly and produce dangling
subjects.

- ✗ Having verified your account, broadcasting can start.
- ✓ After you verify your account, you can start broadcasting.

### 9. Say what kind of obligation it is

For safety and policy content this matters more than style. "Should", "may",
"can" and "must" collapse into one word in many languages.

- **must** — a platform rule or a legal requirement.
- **we recommend** / **it is safer to** — our advice.
- **you can** — a permitted option.
- Never leave the reader to infer which one you mean.

### 10. Expand abbreviations, drop Latin

- First use in a page: "age verification (proving you are 18 or older)".
- No `e.g.`, `i.e.`, `etc.`, `via`, `vs.`, `approx.` — write "for example",
  "that is", "and so on", "through", "compared with", "about".
- No `and/or`. Write "A or B, or both" — or pick one.
- No slashes as connectors (`privacy/safety`).

### 11. Write numbers, dates and money unambiguously

- Dates: **12 March 2026**. Never `03/12/26`.
- Times: **14:30** with the timezone named.
- Money: **USD 50**, **GBP 20** — the code beside the number, not a symbol alone.
- Ranges: **3 to 5 days**, not `3-5` where it could read as a minus.
- Use numerals for anything a reader must act on ("3 steps", "20 minutes"),
  including below ten. Numerals survive translation; spelled-out numbers do not.

### 12. Front-load the point

Put the instruction or the answer in the first clause. Readers scan, and
translators preserve order.

- ✗ If you have not yet verified your age, and you are in a region where
  verification is required, you will not be able to broadcast.
- ✓ You cannot broadcast until you verify your age, if your region requires it.

## Translation hazards

| Hazard | Why it breaks | Do this |
| --- | --- | --- |
| Contractions (`it's`, `you'll`, `we're`) | Homophones with different possessives; some languages have none | Write them out in instructions and safety rules at least: "it is", "you will". Conversational asides may keep them |
| Sarcasm, irony, dry humour | Does not survive; reads as a factual claim | State the fact plainly |
| Cultural references (TV, brands, holidays) | Unknown outside the source culture | Describe it, or drop it |
| Metaphor ("the ceiling on earnings") | Translates literally and nonsensically | "the maximum you can earn" |
| Em dash as a connector | Many tools split or drop it | Use "because", "so", "but", or a full stop |
| Parenthetical asides | Interrupt the sentence and confuse word order | Move to their own sentence |
| "Respectively" | Requires reordering the whole clause | Split into separate sentences |
| Question headings ("Nervous?") | Fragment, no verb, translates badly | "What to do if you feel nervous" |
| Ellipsis and trailing thoughts | Implies meaning the words do not carry | Finish the sentence |

## Word substitutions

| Replace | With |
| --- | --- |
| utilise, leverage, harness | use |
| ensure, ascertain | make sure, check |
| provide, supply | give |
| require, necessitate | need |
| obtain, acquire | get |
| purchase | buy |
| commence, initiate | start |
| terminate | end |
| assist | help |
| additional | more, extra |
| approximately, circa | about |
| prior to | before |
| subsequent to | after |
| in order to | to |
| in the event that | if |
| due to the fact that | because |
| with regard to, in relation to | about |
| in addition | also |
| therefore | so |
| however | but |
| individuals, persons | people |
| facilitate | help, make easier |
| demonstrate | show |
| inform | tell |

## Self-check before publishing

Read the page aloud. Then:

1. Is any sentence longer than 25 words? Split it.
2. Does any sentence start with "This", "It" or "That"? Name the noun.
3. Does any sentence use a phrasal verb or an idiom? Rewrite it with a plain
   verb.
4. Is there a synonym for a platform term where the glossary term belongs? Fix
   it.
5. Is every "must", "can" and "we recommend" unambiguous about which kind of
   obligation it is?
6. Are there contractions in the instructions or safety rules, `e.g.`, `etc.`, or
   slashes? Remove them.
7. Could a B1 reader follow it without the images? If not, shorten.
8. Run `npm run lint:prose` — it counts sentences, flags the patterns above,
   and reports a reading grade per file.
