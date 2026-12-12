# Provisional languages · Russian, Chinese, Hebrew, Finnish, Serbian, Thai

These six languages have a lexicon and meter support, counted in film and TV subtitles but not yet in written prose or by a native editor, and no blacklist file of their own. Use the 28 items of `blacklist-en.md` as the method (they are about structure, not English words), with the notes below for what each language does differently. **Read the text yourself before trusting a low score.**

Each section draws on that language's Wikipedia guide to recognising AI-written text, read on 2026-12-05. The English guide is the most complete; the others either translate it or add local observations, noted below.

## How the lexicons are graded

- **Strong (first order, editorial):** era frames, immersion verbs, clerk hedging, anonymous authority, closing gerunds, recaps, social calls to action, fabricated empathy, "not X but Y", and the model talking about itself ("as a language model", "as of my last update"). One occurrence calls for an edit, whatever its frequency in speech, because a careful writer would cut it anyway.
- **Second order, by count:** chatbot politeness, inflated significance, avoided copula, interpretive participles, brochure words, essay connectors, vague connections and corrective framing. A rule is strong only if it stays under 5 per million words of human dialogue; otherwise it is weak and counts only in clusters.
- **To recalibrate:** `python scripts/scan.py --validate-lexicon <folder of human text> --lang ru|zh|he|fi|sr|th`. The best corpus is transcribed speech (videos, podcasts, interviews), then subtitles, then contemporary prose.

## Calibration, 2026-12-06

Each lexicon was counted in about 2.5 million words of OpenSubtitles 2018 (via OPUS): 500 files of random lines from the first 40 MB of each language's file, seed 7. Per-rule figures are in `assets/calibration.json`. What the count changed:

- **Narrowed, because people say it:** Chinese 来看看 and 踏上……旅程 ("let's see", "set out on a journey", 8 per million) left the immersion rule; 总之 ("anyway", 15 per million) left the recap rule. "You're not alone" said to one person is film dialogue in Hebrew, Finnish, Serbian and Thai (5 to 11 per million), so fabricated empathy now matches only the plural, advice-column forms. Hebrew "זה לא רק X, זה גם Y" is ordinary and no longer counts as "not X but Y". Serbian "sve u svemu," (5.2 per million) moved to a weak `recap-short` rule.
- **Promoted to strong, under 5 per million:** chatbot politeness in Hebrew (4.0) and Serbian (0.8); avoided copula in Hebrew, Finnish and Serbian; interpretive participles or clauses in all six; Chinese online presence.
- **Kept weak:** chatbot politeness in Russian (28), Chinese (38), Finnish (8.4) and Thai (3.2, because "คุณพูดถูกแล้ว" is everyday agreement); inflated significance everywhere ("plays a key role" is weak in English too); brochure words and essay connectors (23 to 253 per million).
- **Detection:** a Russian text with a few Serbian letters in names was read as Serbian; the meter now compares the letters only Serbian has (ј љ њ ћ ђ џ) with those only Russian has (ы э ъ ё й щ). All 500 files of each language are detected correctly.

Subtitles are speech, often translated. They catch phrases people say; they cannot show which phrases a careful writer in that language avoids. That read, by a native editor, is the check still missing.

## Russian · `lexicon_ru.tsv`

- **Guide:** "Википедия:Признаки сгенерированности текста", a local essay rather than a translation. It warns against trusting GPTZero and GigaCheck.
- **Signs it names:** "выступает / служит / является напоминанием", "подчёркивает его важность", "обеспечивает…", stock openers ("в данной статье мы рассмотрим"), "Вкратце", the formula "не просто X, а Y", the rule of three, and long dashes used as connectors.
- **Ordinary syntax, never strong alone:** "не только…, но и", "не X, а Y" as plain correction, "следует отметить" in academic prose.
- **Typography:** the dash is grammar ("Москва — столица России"; a pause before a summary), so the meter does not measure dash density for Russian. «Ёлочки» are the house quotes; straight quotes in Russian prose are a small hint, never proof.

## Chinese · `lexicon_zh.tsv` (Simplified and Traditional)

- **Guide:** "Wikipedia:AI生成文的特徵", an information page with numbered sections and its own examples.
- **Signs it names:** "這不是……而是……", "但這並不意味著……", "仍須謹慎解讀" (the guide attributes this corrective style mostly to Claude), chat leftovers ("希望這對你有幫助", "你說得對", "當然可以", "這是很好的觀察"), and the dash used as a connector. It notes that Chinese models' dash habits are not proven.
- **What the meter adds:** a text that mixes Simplified and Traditional characters, or mixes full-width "，" with half-width "," between characters, was assembled from sources rather than written. Both are flagged.
- **Words:** Chinese has no spaces, so the meter counts about 1.5 characters as one word to keep thresholds comparable. "——" is the standard dash and is counted once.
- **Ordinary syntax:** "不仅……而且" and "首先……其次" in exposition.

## Hebrew · `lexicon_he.tsv`

- **Guide:** "ויקיפדיה:סימנים לכתיבה מבוססת בינה מלאכותית", a draft. It notes that machine-translated English articles show the same signs.
- **Signs it names:** "מדגיש את החשיבות", "לסיכום", "בסיכומו של דבר", "לא רק… אלא גם…", "דוחות תעשייה מצביעים על כך ש…", "נכון לתאריך", and Markdown residue.
- **Typography:** the guide says the em dash is not customary in Hebrew. The meter keeps the usual threshold; a Hebrew text full of em dashes deserves a look.
- **Prefixes:** ו ה ב ל ש מ כ attach to words, so the rules rarely start at a word boundary. Check a hit in context.
- **Ordinary syntax:** "לא רק… אלא גם" is standard; it counts as weak.

## Finnish · `lexicon_fi.tsv`

- **Guide:** "Wikipedia:Merkkejä tekoälyn kirjoittamasta tekstistä", unfinished and local. It recommends the "Tekoälysisältö" template over cosmetic copy-editing.
- **Signs it names:** the rule of three ("stubbismi"), "ei vain… vaan myös", English-style capitalised subheadings, bullet characters (•, –) pasted as text, and source chips glued to a word ("Oulun kaupunki+1"), which the meter reports as chatbot residue.
- **Ordinary syntax:** "ei vain…, vaan myös" is standard; it counts as weak. Finnish uses the spaced en dash as its dash; heavy use is a hint only.

## Serbian · `lexicon_sr.tsv` (Latin and Cyrillic, ekavian and ijekavian)

- **Guide:** "Википедија:Како препознати текст вештачке интелигенције", mostly Serbian renderings of the English examples, with local notes on dashes and quotes. It names GPTZero and Pangram as unreliable and warns that false accusations drive new editors away.
- **Signs it names:** "служи као", "стоји као", "Награде и признања" as a heading, "Упркос овим изазовима", "Не само X, већ и Y", "Није X, већ Y", "ускладити се", "одјекнути са", "Извештаји из индустрије", "одржавају активно присуство на друштвеним мрежама", "угнежђен", "живописан", "према мом последњем ажурирању знања", "Укратко", "У закључку".
- **Two scripts:** write rules in Latin; the meter compiles each one again in Cyrillic.
- **Typography:** „…” are the house quotes. The dash is grammar, as in Russian, so density is not measured. The guide notes that since September 2026 some models avoid dashes entirely, so a text with only commas and full stops is itself a hint (the meter's `flat-punctuation` flag).

## Thai · `lexicon_th.tsv`

- **Guide:** "วิกิพีเดีย:สัญญาณของการเขียนด้วยปัญญาประดิษฐ์", largely translated from the English guide.
- **Signs it names:** "ยืนหยัด / ทำหน้าที่เป็น", "เป็นเครื่องพิสูจน์ / เครื่องเตือนใจ", "มีส่วนช่วยใน", "ตอกย้ำ", stock summaries, em dashes, curly quotes and `utm_source` in links.
- **Limits:** Thai has no spaces between words and none required between sentences, so rhythm checks are off; the meter runs the lexicon and the form checks (headings, residue, placeholders, emoji). About 4.5 Thai letters count as one word.

## What no guide treats as a sign, in any language

Perfect grammar, a formal or academic register, curly quotes on their own, Markdown on its own (notes apps and chat tools produce it), a regional variety of the language, isolated connectives, and a detector's percentage. The Portuguese guide adds that translating the English word lists does not validate them for Portuguese; the same holds for every language here, which is why every second-order rule was counted before it was made strong.
