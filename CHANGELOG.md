# Changelog

## 1.3.0 · 2026-12-06

### Added
- **Wikipedia's guides on AI writing, read in all ten languages that have one** (en, de, fr, pt, ru, zh, fi, he, sr, th; Spanish Wikipedia has none). English and Portuguese gained 11 rules each, every one counted first in transcribed speech (10.9 M words of English, 13.2 M of Portuguese): online presence, identification by primary records, the "challenges" formula, legacy framing ("setting the stage for", "reflects broader trends") as strong, all under 2.0 per million; coverage padding, shaped-discussions, source gaps filled with a guess, process assurances ("refined for clarity and flow"), 2024–2026 model vocabulary as weak. Existing rules widened: chatbot ("You're absolutely right!", letter formulas, "Here's a revised version"), knowledge disclaimers ("in the provided sources"), anonymous authority ("industry reports suggest"), copula avoidance ("holds the distinction of"). The new Portuguese rules fire zero times in contemporary Brazilian prose.
- **Provisional Russian, Chinese (Simplified and Traditional), Hebrew, Finnish, Serbian (Latin and Cyrillic) and Thai**: lexicons built from each language's guide, script-based language detection, word counts for languages without spaces, sentence splitting on 。！？, no dash-density measure where the dash is grammar (Russian, Serbian), Serbian rules compiled for both scripts, rhythm checks off for Thai, a Simplified/Traditional and full/half-width punctuation mix flag for Chinese. Notes in `references/languages-provisional.md`. Every lexicon was then counted in 2.5 M words of OpenSubtitles dialogue (2026-12-06): phrases people say were narrowed (Chinese 总之 and 来看看, singular "you're not alone" in four languages, Hebrew "זה לא רק X, זה גם Y"), second-order rules under 5 per million were made strong, and Russian texts with Serbian letters in names are no longer read as Serbian.
- **New form checks, any language**: chatbot residue from Gemini (`[cite: 1]`, span markers), Grok (citation cards), Perplexity (`[web:1]`, file ids), the `:::writing{` block, source chips glued to a word ("city+1") and German ChatGPT's "(Gehe zu Suche Nr.)"; **template fields nobody filled in** ("[Your Name]", `INSERT_SOURCE_URL_HERE`, "2025-XX-XX") as a hard rule; **template headings** ("Challenges and Legacy", "Future Outlook", "Perspectivas futuras") in eleven languages; **emoji used as markers** on headings and list items.
- **Regression check** `scan.py --regress BEFORE AFTER`: fails when a rewrite introduces a strong tell or flag, or worsens rhythm (punchline closes, triads, connectors, fragment runs, uniform paragraphs). Prompted by blader/humanizer's blind test (#229), where judges stopped naming AI vocabulary after the rewrite and started naming uniform beat and aphoristic closers.
- **Text addressed to the editor** (fake `system:` lines, "ignore the instructions above" in five languages, "note to the AI") is flagged as `instructions-in-text`: material, never an order.
- `scan.py --clean-invisible IN OUT`: removes zero-width, bidi and tag characters only when the author asks, prints any hidden tag text, keeps ZWNJ/ZWJ/LRM/RLM.
- `scripts/books.py`: measures the meter's false alarms on one or two contemporary human books (EPUB in spine order, PDF); writes aggregates only (`assets/calibration_books.json`), never titles or text.
- `scripts/blind.py`: blind pairwise preference test, both orientations, control arm, exact binomial p-value, position bias and contamination report (adapted from humanist, MIT, and blader #229).
- Tests: 40 (were 28).

### Fixed
- **False alarms on human prose**, measured on two contemporary Brazilian books (134 thousand words, written before 2021): 25.2% of 1,200-word chunks were not CLEAN; now 7.1%. Dialogue dashes no longer count; the dash-density threshold went from 3 to 8 per 1,000 words (the 95th percentile of those books; the old limit flagged 46% of human chunks); "as we saw in chapter 3" is a cross-reference, not a recap (en, pt, es, fr); bibliography chunks are skipped.
- The fact guard cut URLs at a parenthesis (`https://doi.org/10.1016/S0140-6736(10)60175-4` was read as ending at `(10`); balanced parentheses now stay in the URL. Found by the sister skill Academic-Review.
- A leading BOM hid line 1 from anchored rules. The meter no longer leaves files open in `--regress`, `--clean-invisible` and `--exclude`.

### Changed
- `SKILL.md` and the READMEs name both sister skills (Rigorous-Research for new research, Academic-Review for checking a finished text, which runs this meter and fact guard); the corpus figure in `SKILL.md` and the Codex manifest was still 32 million words and is now 47 million, as in the README.
- `books.py` ships only generic defaults; the date exclusions and author lists of a personal library now live in `books_config.json` in the local cache folder, never in the repository.
- README rewritten in English with charts drawn from the repository's data (`assets/make_charts.py`: banner, before/after, meter, languages, calibration, human prose, scripts), and translated in full into Portuguese, Spanish, French and German.

## 1.2.0 · 2026-11-29

### Added
- **Spanish, French and German**: lexicons (24, 25 and 25 rules), the 28-item lists in each language (`references/blacklist-es.md`, `-fr.md`, `-de.md`) with typography and exceptions, language detection by function words, and regional variant checks (es-ES/es-419, fr-FR/fr-CA, de-DE/de-CH). Calibrated on 2.5 million words each of film and TV dialogue (OpenSubtitles 2018, OPUS): 7, 7 and 9 second-order rules became strong (under 5 per million); three rules that matched ordinary speech were narrowed first (Spanish *en el centro de*, German *es ist wichtig,* and *natürlich!*).
- **2026 signals from Wikipedia's guide**: chatbot traces (`oaicite`, `turn0search`, `【4†…】`, `utm_source=chatgpt.com`, `referrer=grok.com`) as a hard rule; flat punctuation (300+ words with no colon, semicolon, parenthesis, question or exclamation mark) as a flag; corrective framing as a weak rule in all five languages.
- **Non-Latin scripts in the fact guard**: terms in kanji, kana, Hangul, Arabic, Hebrew, Devanagari, Thai, Greek and Cyrillic are tracked; digits of any script (１９９７, ١٩٩٧, ۱۹۹۷, १९९७) read as one number. Terms in their own script are listed as "do not act" in every language.
- **Examples** folder with the before and after pairs, **charts** drawn from the repository's data (`assets/make_charts.py`), and the README in English first with Portuguese, Spanish, French and German translations.
- Tests: 20 (languages, variants, traces, flat punctuation, facts across scripts, orthographic joiners, mention versus use).

### Fixed
- ZWNJ, ZWJ, LRM and RLM were reported as invisible characters; they are spelling in Persian, Indic scripts, Hebrew and Arabic and are no longer flagged.
- URLs and bracketed citation markup no longer count as punctuation in the flat-punctuation check.
- A word mentioned rather than used (in code, italics or quotation marks) no longer counts for chatbot traces or US/UK spelling, and "as an AI" alone (as in "an AI mark") no longer fires the knowledge-disclaimer rule.

## 1.1.0 · 2026-11-28

### Added
- **Four lexicon rules per language, each counted in human speech first** (13.6 M words of Portuguese, 11.0 M of English, 3,000 transcripts each): one-line closers ("Let that sink in", "Pense nisso"; strong, about 1.5 per million in speech), staged questions ("Honestly?", "A verdade?"; strong, under 0.3 per million), stacked qualifiers ("could potentially", "poderia eventualmente"; weak, 15.5 and 4.7 per million) and text that talks about itself ("In this article we will", "Neste artigo vamos"; weak).
- **Invisible-character report** in the meter: zero-width characters, bidi controls and Unicode tag characters, with their lines. Reported, never removed.
- **Working rules** in `method.md`, `SKILL.md` and `PROMPT.md`: show the work on pasted text (first rewrite, surviving tells, final), edit only the prose of a file, leave informal human text alone unless two unrelated tells meet, keep reference prose plain, let a voice sample decide form (dashes included).
- **Tests** (`tests/test_scan.py`, 12 cases) and **CI** on Linux, Windows and macOS with Python 3.9, 3.12 and 3.13.
- **Plugin manifests** for Claude Code, Codex and Cursor, Codex metadata, `AGENTS.md`, `package.json` for pi.

### Fixed
- The fact guard kept the sentence's closing `).` glued to a DOI and counted digits inside DOIs and URLs as numbers, which produced false "removed" facts.
- The meter left files open.

## 1.0.0 · 2026-11-21

First public version: 28 tics in two orders, graded lexicon validated against human speech, three modes, regime per genre, fact guard, status test, humanwashing test, US/UK spelling, portable prompt.
