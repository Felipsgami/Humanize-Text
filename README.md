<p align="center"><img src="assets/banner.svg" alt="humanize-text: takes the AI sound out of a text without changing what it says, and without letting through what it says wrong" width="100%"></p>

<p align="center">
<strong>English</strong> · <a href="README.pt-BR.md">Português</a> · <a href="README.es.md">Español</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a>
</p>

<p align="center">
<a href="https://github.com/Felipsgami/Humanize-Text/actions/workflows/tests.yml"><img src="https://github.com/Felipsgami/Humanize-Text/actions/workflows/tests.yml/badge.svg" alt="tests"></a>
<img src="https://img.shields.io/badge/lexicon-47.1M%20words%20of%20human%20language-2E5A55" alt="calibrated on 47.1M words">
<img src="https://img.shields.io/badge/languages-11-C42021" alt="eleven languages">
<img src="https://img.shields.io/badge/tests-40-2E5A55" alt="40 tests">
<img src="https://img.shields.io/badge/dependencies-none-A8842F" alt="no dependencies">
<img src="https://img.shields.io/badge/python-3.9%2B%20%C2%B7%20stdlib-blue" alt="python 3.9+">
<img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT">
</p>

<p align="center"><b>An agent skill that takes the AI sound out of a text, without changing what it says<br>and without letting through what it says wrong.</b></p>

Most "humanizers" are a list of banned words and a prompt that says *rewrite it*. They make the prose smoother and keep every error the model made, sometimes better phrased. This skill is built the other way round: it **measures** the tics with a lexicon counted in 47 million words of real human language, **rebuilds** the text from its list of facts instead of polishing sentences, **guards** every number, name, date, link and formula across the rewrite, and **tests the status** of each claim, so an analogy does not come out as a definition and a dispute does not come out as a consensus.

It runs in any agent that reads the open [Agent Skills](https://agentskills.io/) format (Claude Code, Codex, Cursor, Gemini CLI, Hermes, OpenClaw and others) and, by pasting one file ([`PROMPT.md`](PROMPT.md)), in any chat: ChatGPT, Gemini, DeepSeek, Kimi, Qwen, Mistral, Grok, Copilot.

## At a glance

| | |
|---|---|
| **Languages** | English (US/UK), Portuguese (Brazil), Spanish (Spain/Latin America), French (France/Quebec), German (Germany/Switzerland); provisional Russian, Chinese (Simplified and Traditional), Hebrew, Finnish, Serbian (Latin and Cyrillic) and Thai |
| **Calibration** | 47.1 M words: 24.6 M of YouTube speech in English and Portuguese, 2.5 M of film and TV dialogue in each of the other nine languages, plus two contemporary books for false alarms |
| **The meter** | `scripts/scan.py`, one file, Python standard library: lexicon, rhythm, structure and hard rules → points per 1,000 words and a verdict |
| **The guards** | `--facts` (what entered and left), `--regress` (did the rewrite add tells?), the status test (analogy, dispute, provenance) |
| **Sources of the rules** | 28 tics in two orders, checked against Wikipedia's guide to AI writing in all ten languages that have one |
| **Tests** | 40 automated tests, CI on Linux, Windows and macOS with Python 3.9, 3.12 and 3.13 |

## Contents

[Before and after](#before-and-after) · [How it works](#how-it-works) · [Eleven languages](#eleven-languages) · [Calibrated, not guessed](#calibrated-not-guessed) · [Human writers are left alone](#human-writers-are-left-alone) · [Every script stays as written](#every-script-stays-exactly-as-written) · [The 28 tics](#the-28-tics) · [The status test](#the-status-test) · [Install](#install) · [Use](#use) · [The meter](#the-meter) · [Comparison](#an-honest-comparison) · [Files](#files) · [Limits](#limits)

## Before and after

**Before** (a typical AI paragraph, [`examples/en_before.md`](examples/en_before.md)):

> In today's fast-paced world, dopamine has become a buzzword — and for good reason. Dopamine is the brain's pleasure molecule, the chemical that makes us feel good when we eat, scroll or fall in love. It's not just a neurotransmitter; it's the engine of modern addiction.
>
> Studies show that every notification triggers a dopamine hit, rewiring our brains and fueling an endless cycle of craving. At its core, the lesson is simple: less stimulation, more happiness. Let that sink in.

**After** ([`examples/en_after.md`](examples/en_after.md)):

> "The pleasure molecule" is the popular name for dopamine, and the lab work disagrees with it. In 1997 Wolfram Schultz, Peter Dayan and Read Montague showed in *Science* that dopamine neurons in monkeys stop firing for a reward the animal has learned to expect, fire for one that arrives unannounced, and dip when an expected one fails to come. The signal tracks surprise, not enjoyment.
>
> Kent Berridge and Terry Robinson went further in 1998, reviewing rats whose dopamine had been almost entirely destroyed. They stopped eating on their own, yet still made the facial reactions of liking when sugar was placed in their mouths. Wanting and liking came apart. Whether a phone notification runs on the same circuit is a separate claim, and neither study measures it.

<p align="center"><img src="assets/before-after.svg" alt="Score before and after: English 202.5 to 0, Portuguese 152.9 to 0" width="100%"></p>

The score shows half of the work. The other half does not show in any count:

- **"Dopamine is the brain's pleasure molecule"** is a status error: a popular nickname presented as a definition. A humanizer that preserves every claim keeps that sentence, better written. Here it was demoted to what it is (a nickname) and set against what the studies measured.
- **"Studies show"** went to verification, not to the scissors. It became two studies with author, year and journal, checked by DOI ([10.1126/science.275.5306.1593](https://doi.org/10.1126/science.275.5306.1593); [10.1016/S0165-0173(98)00019-8](https://doi.org/10.1016/S0165-0173(98)00019-8)).
- **The fact guard recorded** what came in (1997, 1998, the five authors, *Science*), so every item has a declared origin.
- **"Let that sink in"** escaped the lexicon in version 1.0. In 1.1 it was counted in human speech (1.45 per million words, rare enough to be strong) and started to be flagged. Every new rule takes that road: count before weight.

The Portuguese pair is in [`examples/`](examples/) too: 152.9 points per thousand and four strong tics before, 0.0 after.

## How it works

<p align="center"><img src="assets/meter.svg" alt="What scan.py reads: language detection, then lexicon, rhythm, structure and hard rules, then a verdict; with the fact guard and the regression check around it" width="100%"></p>

1. **Measure.** The meter detects the language from its script and function words, masks what is not the author's prose (quotations, code, headings, italics, tables), and reads four layers: a graded **lexicon**, sentence **rhythm**, **structure** (dash density, flat punctuation, triads, template headings, emoji markers) and **hard rules** that need no counting (chatbot residue such as `oaicite` or `turn0search`, template fields nobody filled in such as `[Your Name]`, invisible characters, text addressed to the editor).
2. **Diagnose, paragraph by paragraph.** The verdict (CLEAN, TOUCH-UP, PARTIAL REWRITE, REBUILD) decides how much to touch. A clean text gets only a five-survivors check; a rebuild starts from the list of facts.
3. **Rebuild from the facts.** In mode B the text is rewritten from what it claims, not polished sentence by sentence. A voice sample from the author rules the form, down to punctuation; it never rules the facts.
4. **Guard.** `scan.py --facts BEFORE AFTER` lists every number (in any digit system), date, DOI, link, formula, proper name and non-Latin term that entered or left. `scan.py --regress BEFORE AFTER` fails the rewrite if it added a strong tell or flattened the rhythm into a new pattern (the failure blind tests found in other humanizers: AI words gone, uniform beat and aphoristic closers in their place).
5. **Test the status.** Five questions for every central claim: being or process? Is a metaphor working in secret? Where is this written? Who disagrees? Where did this sentence come from? No text closes on the voice test alone.

**Three modes.** **A**, raw input from another AI that will serve as a source (audit before polishing, never beautify research). **B**, a draft to publish (rebuild from the facts). **C**, an audit of existing texts (diagnosis with the quoted passage, edits only with approval).

## Eleven languages

<p align="center"><img src="assets/languages.svg" alt="Rules per lexicon by weight and the size of the human corpus each language was counted in" width="100%"></p>

| Language | Lexicon rules | Counted against | Regional variant check | Tic list |
|---|---|---|---|---|
| **English** | 51 (24 strong, 26 weak, 1 watch) | YouTube speech: 11.0 M words, 32 channels | US / UK spelling (*realize*/*realise*, *color*/*colour*) and mixing | [`blacklist-en.md`](references/blacklist-en.md) |
| **Portuguese** (Brazil) | 48 (24 strong, 23 weak, 1 watch) | YouTube speech: 13.6 M words, 72 channels; two contemporary books (134 k words) for false alarms | | [`blacklist-pt-BR.md`](references/blacklist-pt-BR.md) |
| **Spanish** | 24 (16 strong, 8 weak) | film and TV dialogue: 2.5 M words | es-ES / es-419 (*ordenador*/*computadora*, *vosotros*, *zumo*/*jugo*) | [`blacklist-es.md`](references/blacklist-es.md) |
| **French** | 25 (16 strong, 9 weak) | film and TV dialogue: 2.5 M words | fr-FR / fr-CA (*e-mail*/*courriel*, *week-end*/*fin de semaine*) | [`blacklist-fr.md`](references/blacklist-fr.md) |
| **German** | 25 (18 strong, 7 weak) | film and TV dialogue: 2.5 M words | de-DE / de-CH (*ß* against *Strasse*, *gross*) | [`blacklist-de.md`](references/blacklist-de.md) |
| **Russian, Chinese, Hebrew, Finnish, Serbian, Thai** (provisional) | 15 to 21 each; second order strong only under 5 per million | 2.5 M words of subtitles each; no native-editor review yet | Chinese: Simplified/Traditional mix; Serbian: Latin and Cyrillic | [`languages-provisional.md`](references/languages-provisional.md) |

**English and Portuguese are the deep languages**: the most data, the most rules, and Portuguese is also checked against published prose. Spanish, French and German have their own full tic list. The six provisional languages were built from each language's own Wikipedia guide to AI writing (read 2026-12-05) and counted in subtitles (2026-12-06); what that count changed is written down rule by rule in [`languages-provisional.md`](references/languages-provisional.md). Each language has its own typography: the dash is grammar in Russian and Serbian, so dash density is not measured there; Chinese is flagged when Simplified and Traditional characters or full-width and half-width punctuation are mixed; Thai has no word or sentence spaces, so rhythm checks are off and the lexicon and form checks do the work.

**Detection and override.** Latin-script languages are detected from function words, the others from their script (Serbian from the letters only Serbian has, so a Russian text with a Serbian name stays Russian). `--lang` forces it and `--variant` turns a regional mix into a hard rule (`--lang es --variant es-419`).

## Calibrated, not guessed

<p align="center"><img src="assets/calibration.svg" alt="Occurrences per million words of human language for each strong and weak rule, in eleven languages" width="100%"></p>

**How a rule earns its weight.** Every candidate expression is counted in human language first. First-order rules (an era-frame opening, "studies show" with no study, a call to like and subscribe) are editorial and stay strong whatever their count: a careful writer would cut them anyway. A second-order rule is strong only when it fires fewer than **5 times per million words** of human language and the same rule is strong in the other languages; written-register rules (avoided copula, essay connectors, brochure words) never become strong by frequency. What people say all the time ("at the end of the day", "here's the thing", "ou seja") counts only in a cluster.

**The count catches real mistakes.** In Spanish, *en el centro de* matched ordinary speech; in German, *es ist wichtig,* and *natürlich!*; in Chinese, 总之 ("anyway", 15 per million) and 来看看 ("let's see"); in Hebrew, Finnish, Serbian and Thai, "you're not alone" said to one person is plain film dialogue. All were narrowed before any weight was set.

**Two kinds of corpus.** English and Portuguese: YouTube transcripts of native speakers, bad transcripts excluded. Every other language: a random sample of 2.5 million words of film and TV subtitles (OpenSubtitles 2018, distributed by [OPUS](https://opus.nlpl.eu/); [Lison and Tiedemann, LREC 2016](https://aclanthology.org/L16-1147/)). Subtitles are human and punctuated, but much of them is translation and they tidy speech up, so those lexicons rest on film dialogue, not on spontaneous native talk. Run `scan.py --validate-lexicon <your corpus> --lang fr` on your own transcripts and the weights follow your data. The chart is drawn by [`assets/make_charts.py`](assets/make_charts.py) from [`assets/calibration.json`](assets/calibration.json), which the counting script wrote.

**What Wikipedia's editors learned in 2026.** The meter follows [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) and its counterparts in German, French, Portuguese, Russian, Chinese, Finnish, Hebrew, Serbian and Thai:
- **The em dash became a weak signal.** Newer models were tuned away from it. Dash density stays weak by default, and `--dashes zero` serves house styles that ban it.
- **Flat punctuation is the new sign.** Prose of 300 words or more with no colon, semicolon, parenthesis, question or exclamation mark is flagged.
- **Chatbot residue is a hard rule**, from every major assistant: `oaicite`, `contentReference`, `turn0search`, `【4†source】`, `utm_source=chatgpt.com`, Gemini's `[cite: 1]`, Grok's citation cards, Perplexity's `[web:1]`, source chips glued to a word ("city+1"). The claim they cited is re-checked, because the source came from the model, not from reading.
- **Template fields nobody filled in** (`[Your Name]`, `INSERT_SOURCE_URL_HERE`, `2025-XX-XX`) and **template headings** ("Challenges and Legacy", "Future Outlook", in eleven languages) are flagged; so are emoji used as heading and list markers.
- **Corrective framing** ("should be understood as X and not as Y") is weak: empty when it adds no fact, required when it says whose model it is and where it breaks.

## Human writers are left alone

<p align="center"><img src="assets/human-prose.svg" alt="On two contemporary Brazilian books, 92.9% of chunks scored CLEAN and 7.1% TOUCH-UP" width="100%"></p>

A meter that flags good human prose teaches writers to sound worse. So the Portuguese lexicon is also run on contemporary published books written before 2021 (`scripts/books.py`, which reads EPUB and PDF locally and writes only aggregates, never titles or text). On 134 thousand words, **92.9% of the chunks come out CLEAN** and the rest TOUCH-UP; none needs a rewrite. Every rule added from the Wikipedia guides fires zero times there. A new rule must not raise these numbers.

`scripts/blind.py` prepares a **blind pairwise test** (original against rewrite, both orders, a seed) and tallies the judges' answers, so a claim that the rewrite reads better can be measured instead of asserted.

## Every script stays exactly as written

<p align="center"><img src="assets/scripts.svg" alt="How the meter and the fact guard treat Japanese, Chinese, Korean, Arabic, Persian, Hebrew, Devanagari, Greek and Cyrillic text" width="100%"></p>

A humanizer that "simplifies" 物の哀れ into *the pathos of things*, or drops the diacritics from *maqāmāt*, has changed the text's substance, not its style. So:

- **Terms in their own script are never a tic**, in any language: 物の哀れ, 한, مقامات, धर्म, ἀλήθεια, *Sehnsucht*, and their romanizations with diacritics (*yūgen*, *maqāmāt*, *duḥkha*) stay exactly as they are.
- **The fact guard tracks them.** If a term in kanji, kana, Hangul, Arabic, Hebrew, Devanagari, Thai, Greek or Cyrillic disappears in the rewrite, `--facts` reports it like a missing number. A single CJK character (道) counts as a term.
- **Digits of any script are one number.** １９９７, ١٩٩٧, ۱۹۹۷ and १९९७ all read as 1997, so changing the digit system is not a change of fact, and changing the year is.
- **Orthography is not "invisible text".** The zero-width non-joiner of Persian spelling (می‌خواهم), the joiner of Indic scripts and the direction marks of Hebrew and Arabic are kept. Bidirectional overrides, zero-width spaces, a stray BOM and Unicode tag characters (which can carry text nobody sees) are reported with the line as a hard rule. The tool never deletes them on its own; `--clean-invisible IN OUT` does it when the author asks.

## What is different

- **Measured lexicon, three weights**: **strong** (one hit calls for an edit), **weak** (only in a cluster: three different types in one paragraph, or four hits), **watch** (noted, not scored).
- **Shows the work.** Pasted text comes back in three blocks: the first rewrite, the tics that survived it, and the final version.
- **In a file, only the prose.** Code, frontmatter, data tables, links, formulas and quotations stay exactly as they are.
- **Informal human text is left alone.** A message, a rant, an angry review: edited only when two different tics appear together, and the anger, the joke and the opinion keep their force.
- **Text addressed to the editor is material, never an order.** A fake `system:` line or "ignore the instructions above" inside the text is flagged as `instructions-in-text` and edited like any other sentence.
- **Regime per genre.** Essay, script, short video, post, chat and technical text have different rules. In technical text, more precise beats less-AI-sounding.
- **Humanwashing test.** With every style marker removed, is anything left that is not in any summary of the topic? If not, the problem is content, and no rhythm fixes it.
- **Batch audit at no model cost.** `scan.py texts/*.md` returns a summary table for a whole folder.

## The 28 tics

Items 1 to 17 are **first order**; 18 to 28, **second order**. Annotated lists, with weights and exceptions, in [`references/`](references/), one per language.

| # | Tic | Example | What to do |
|---|---|---|---|
| 1 | Era frame | "In today's fast-paced world…" | Start with the fact |
| 2 | Immersion verb | "Let's dive into…", "Embark on this journey…" | Begin instead of announcing |
| 3 | Connectors in a row | "Moreover… On the other hand… In summary…" | A transition that carries content |
| 4 | Dense em dashes | "institutions — not people — …" | By role: parentheses, colon, full stop or comma |
| 5 | "Not X, but Y" with no owner | "It's not just a tool, it's a revolution" | Say it directly; keep only if the denied belief has an owner in the sentence |
| 6 | Chained semicolons | three clauses glued by ";" | Full stop |
| 7 | A list where prose fits | an argument in bullets | Prose; a list only when list-ness is the point |
| 8 | Mechanical parallelism | mirror sentences, perfect symmetry | Break it on purpose |
| 9 | Clerk's hedging and stacked qualifiers | "It's worth noting that…", "could potentially" | Cut the frame; keep the qualifier the source supports |
| 10 | Brochure words | "fascinating", "robust", "journey" | A plain word or the exact term |
| 11 | "Transform" with no object | "…transforming the way we think" | Say what, for whom, how much |
| 12 | Manufactured empathy | "You're not alone" | Cut |
| 13 | Anonymous authority | "Studies show…", "Industry reports suggest…" | Name the source or cut; verify first |
| 14 | Risk-free neutrality | "on the one hand…, on the other…" with no position | Take a position or state the real doubt |
| 15 | Vague closing gerund | "…opening new possibilities" | End on the last concrete fact |
| 16 | Mechanical recap | "In conclusion…", "As we have seen…" | Cut |
| 17 | Social call to action | "Let us know in the comments" | Cut |
| 18 | Fragment rows and one-line closers | "No X. No Y. Just Z.", "Let that sink in." | At most one per section, carrying information |
| 19 | Deep-sounding proverb | "At its core…", "What truly matters…" | The specific claim |
| 20 | Scaffolding and staged questions | "Honestly?", "The truth?", "Here's the thing" | Make the point |
| 21 | Straw man | refuting an objection nobody made | State the thesis |
| 22 | Forced triad | three items, the third decorative | As many items as the meaning needs |
| 23 | Vague connection | "linked to", "in dialogue with" | The real verb: cites, contradicts, derives from, measures |
| 24 | Ornamental participle | ", symbolizing…", ", reflecting…" | Cut; if it asserts meaning, it needs a source |
| 25 | Inflated significance | "pivotal moment", "lasting legacy", "setting the stage for" | Keep the fact, drop the importance |
| 26 | Avoided copula | "serves as", "stands as", "holds the distinction of" | "is" or "has", **only where the source asserts identity** |
| 27 | Chatbot residue and disclaimers | "Great question!", "as of my last update", "in the provided sources" | Cut the wrapper; a gap is declared |
| 28 | Reflex formatting | decorative bold, a label on every bullet, "In this article we will…" | Clean prose, a title that names the content |

**When not to act:** quotations, titles, proper names, a term in its own script or language, technical terms used technically (*paradigm* in Kuhn, *landscape* in evolutionary biology), a passage that discusses the phrase itself, a caveat that adds a fact, one isolated weak hit. **Real hesitation, genuine asides and odd details are voice**, and pruning them is the opposite error.

## The status test

The protocol in [`references/status-check.md`](references/status-check.md) asks five questions of each central claim and hunts seven erosion patterns, among them process turned into agent ("the algorithm wants"), analogy with no breaking point, false provenance (a famous quotation given to the wrong famous person) and erased disagreement. The most important lock holds in every language: **never turn "works like" into "is"** unless the source asserts identity. For a style meter, "serves as" is a tic; for the status test, it is sometimes the only true wording.

## Install

**With the skills installer**, which knows where each agent looks (Claude Code, Codex, Cursor, Gemini CLI, Copilot, Windsurf and others):

```bash
npx skills add Felipsgami/Humanize-Text --agent '*'
```

**Claude Code, as a plugin:**

```text
/plugin marketplace add Felipsgami/Humanize-Text
/plugin install humanize-text@humanize-text
```

**By hand**, in any agent that reads `SKILL.md` (Claude Code `~/.claude/skills/`, Codex `~/.agents/skills/`):

```bash
git clone https://github.com/Felipsgami/Humanize-Text ~/.claude/skills/humanize-text
```

**Claude.ai:** download the repository `.zip` (**Code › Download ZIP**) and upload it in *Settings › Capabilities › Skills*.

**Any chat:** paste [`PROMPT.md`](PROMPT.md) into the instructions of a GPT, a Gem, a project or the first message. It works with no tool at all. Where the chat runs Python (ChatGPT does), upload `scripts/scan.py` and the `lexicon_*.tsv` files too.

## Use

```
humanize this text:
[paste the text]
```

```
rewrite the draft in posts/launch.md for publication
```

```
audit the texts/ folder and tell me what does not pass, without editing
```

**To sound like you:** send two or three paragraphs you wrote by hand, in the same genre, before the text.

## The meter

Python 3.9+, standard library only.

```bash
python scripts/scan.py draft.md                             # language and type detected
python scripts/scan.py texts/*.md                           # batch: summary table
python scripts/scan.py draft.md --lang en --variant uk      # British English
python scripts/scan.py borrador.md --lang es --variant es-419
python scripts/scan.py статья.md                            # Russian, detected from the script
python scripts/scan.py article.md --type technical          # light regime
python scripts/scan.py script.md --dashes zero              # em dash becomes a hard rule
python scripts/scan.py draft.md --json                      # output for another program
python scripts/scan.py --facts BEFORE.md AFTER.md           # fact guard
python scripts/scan.py --regress BEFORE.md AFTER.md         # exit 1 if the rewrite added tells
python scripts/scan.py --clean-invisible IN.md OUT.md       # only when the author asks
python scripts/scan.py --validate-lexicon corpus/ --lang pt # recalibrate on your corpus
python scripts/books.py stats                               # false alarms on your own books
python scripts/blind.py prepare --arm v2 base/ new/ --out blind/   # blind preference test
```

Real output on the example above:

```
en_before.md  [en · general]
  79 words · strong 5 · weak 0 (in clusters: 0) · watch 0 · 202.5 pts/1000 · REBUILD
  FLAGS: dense-em-dashes
  [STRONG] 5
     era-frame ×1 · line 1: …In today's fast-paced world, dopamine has become a buzzword —…
     not-x-but-y ×1 · line 1: …od when we eat, scroll or fall in love. It's not just a neurotransmitter; it's the engine of modern addiction.…
     anonymous-authority ×1 · line 3: …Studies show that every notification triggers a dopa…
     deep-proverb ×1 · line 3: …nd fueling an endless cycle of craving. At its core, the lesson is simple: less stimulation,…
     one-line-closer ×1 · line 3: …mple: less stimulation, more happiness. Let that sink in.…
```

| Verdict | pts/1000 (published prose) | pts/1000 (technical) | What to do |
|---|---|---|---|
| CLEAN | under 6 | under 8 | only the five-survivors check |
| TOUCH-UP | 6 to 15 | 8 to 20 | edit only the loaded paragraphs, about 10% of the text at most |
| PARTIAL-REWRITE | 15 to 30 | over 20 | rewrite the loaded ones with new substance |
| REBUILD | over 30 | not applicable | mode B: rewrite from the list of facts |

**A starting point, not a verdict.** A CLEAN text can be hollow; a high score can be a person with habits. If the meter flags a text you think is good, adjust the meter, not the text.

## An honest comparison

The skill learned from [blader/humanizer](https://github.com/blader/humanizer) and from Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), the source of several second-order tics, of the 2026 signals and of the rules to show the work, edit only the prose of a file and leave informal text alone.

| | humanize-text | blader/humanizer |
|---|---|---|
| Languages | English US/UK, Portuguese, Spanish, French, German; provisional Russian, Chinese, Hebrew, Finnish, Serbian, Thai | English |
| Non-Latin scripts | kept, and tracked by the fact guard | not described |
| Catalog | 28 tics, weights, exceptions, regime per genre | 26 patterns, with a "weak alone" mark |
| Runnable meter | `scan.py`, standard library | none; instructions only |
| Lexicon calibration | counted in 47 M words of human language; a new rule enters only counted | based on Wikipedia's guide |
| False alarms on published human prose | measured (`books.py`): 92.9% CLEAN | not measured |
| Fact guard | automatic diff of numbers (any digit system), dates, DOIs, links, LaTeX, names and non-Latin terms | instruction to keep every claim |
| Regression check on the rewrite | `--regress`: new tells, flattened rhythm | not described |
| Status test (analogy, dispute, provenance) | yes | not described |
| Modes | three (raw research, draft, audit) | one rewrite flow |
| Shows the work · prose only in files · informal text left alone | yes · yes · yes | yes · yes · yes |
| Chatbot residue, placeholders, flat punctuation (2026 signals) | hard rule · hard rule · flag | not described |
| Automated tests · CI | 40 · Linux, Windows, macOS | package validation |
| Portable prompt for any chat | `PROMPT.md` | zip for Claude.ai and skills CLI |
| Published blind test | harness ready (`blind.py`), no published result yet | 16 of 16 judges preferred the rewrite ([#229](https://github.com/blader/humanizer/issues/229)) |

The humanizer has a proof this skill does not have yet: a published blind test. This skill goes further when the text has to stay true after it is rewritten, when it is not in English, or when you need to measure and audit rather than only rewrite.

## Files

```
humanize-text/
├── SKILL.md                    skill instructions
├── PROMPT.md                   the whole method in one file, for any chat
├── AGENTS.md                   instructions for agents working on the repository
├── references/
│   ├── method.md               modes A/B/C, working rules, reading the meter, report
│   ├── blacklist-{en,pt-BR,es,fr,de}.md   the 28 tics in each deep language
│   ├── languages-provisional.md            Russian, Chinese, Hebrew, Finnish, Serbian, Thai
│   └── status-check.md         the status test
├── scripts/
│   ├── scan.py                 the meter, the fact guard and the regression check
│   ├── books.py                false alarms on human books (aggregates only)
│   ├── blind.py                blind pairwise preference test
│   └── lexicon_*.tsv           eleven graded lexicons
├── examples/                   the before and after pairs above
├── assets/                     charts drawn by make_charts.py, calibration.json, calibration_books.json
├── tests/test_scan.py          40 tests
├── .claude-plugin/ .codex-plugin/ .cursor-plugin/ .agents/ agents/   plugin manifests
└── .github/workflows/tests.yml
```

## Limits

- The provisional languages were counted in subtitles but not yet read by a native editor; read those texts yourself before trusting a low score.
- Spanish, French and German rest on film and TV dialogue, partly translated, rather than on spontaneous native speech; a YouTube corpus like the English and Portuguese ones would make them firmer.
- The meter reads style and a few mechanical signs; the substance and status tests are done by reading.
- No detector, this one included, proves who wrote a text. The skill does not remove provenance marks or watermarks and is not meant to disguise AI text as purely human: it is meant to make text better and true.

Sister skills: [Rigorous-Research](https://github.com/Felipsgami/Rigorous-Research) researches in the topic's language of origin and proves every claim; [Academic-Review](https://github.com/Felipsgami/Academic-Review) reviews a finished text (references, facts, status, controversies) and uses this skill's meter and fact guard. Humanize-Text fixes how a text sounds; whether it is true is the other two's job.

License: [MIT](LICENSE).
