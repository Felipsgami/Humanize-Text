<p align="center"><img src="assets/banner.svg" alt="humanize-text: nimmt einem Text den KI-Klang, ohne zu ändern, was er sagt, und ohne durchzulassen, was er falsch sagt" width="100%"></p>

<p align="center">
<a href="README.md">English</a> · <a href="README.pt-BR.md">Português</a> · <a href="README.es.md">Español</a> · <a href="README.fr.md">Français</a> · <strong>Deutsch</strong>
</p>

<p align="center">
<a href="https://github.com/Felipsgami/Humanize-Text/actions/workflows/tests.yml"><img src="https://github.com/Felipsgami/Humanize-Text/actions/workflows/tests.yml/badge.svg" alt="Tests"></a>
<img src="https://img.shields.io/badge/Lexikon-47%2C1%20Mio.%20W%C3%B6rter-2E5A55" alt="kalibriert an 47,1 Millionen Wörtern">
<img src="https://img.shields.io/badge/Sprachen-11-C42021" alt="elf Sprachen">
<img src="https://img.shields.io/badge/Tests-40-2E5A55" alt="40 Tests">
<img src="https://img.shields.io/badge/Abh%C3%A4ngigkeiten-keine-A8842F" alt="keine Abhängigkeiten">
<img src="https://img.shields.io/badge/python-3.9%2B%20%C2%B7%20stdlib-blue" alt="python 3.9+">
<img src="https://img.shields.io/badge/Lizenz-MIT-blue" alt="MIT">
</p>

<p align="center"><b>Eine Agenten-Skill, die einem Text den KI-Klang nimmt, ohne zu ändern, was er sagt,<br>und ohne durchzulassen, was er falsch sagt.</b></p>

Die meisten „Humanizer“ sind eine Liste verbotener Wörter und ein Prompt, der *umschreiben* befiehlt. Die Prosa wird glatter, und jeder Fehler des Modells bleibt stehen, manchmal besser formuliert. Diese Skill geht den umgekehrten Weg: Sie **misst** die Tics mit einem Lexikon, das an 47 Millionen Wörtern echter menschlicher Sprache gezählt wurde, **baut** den Text aus seiner Faktenliste **neu auf**, statt Satz für Satz zu polieren, **bewacht** jede Zahl, jeden Namen, jedes Datum, jeden Link und jede Formel über das Umschreiben hinweg und **prüft den Status** jeder Aussage, damit eine Analogie nicht als Definition und ein Streit nicht als Konsens herauskommt.

Sie läuft in jedem Agenten, der das offene Format [Agent Skills](https://agentskills.io/) liest (Claude Code, Codex, Cursor, Gemini CLI, Hermes, OpenClaw und andere), und, durch Einfügen einer einzigen Datei ([`PROMPT.md`](PROMPT.md)), in jedem Chat: ChatGPT, Gemini, DeepSeek, Kimi, Qwen, Mistral, Grok, Copilot.

## Auf einen Blick

| | |
|---|---|
| **Sprachen** | Englisch (US/UK), Portugiesisch (Brasilien), Spanisch (Spanien/Lateinamerika), Französisch (Frankreich/Québec), Deutsch (Deutschland/Schweiz); vorläufig: Russisch, Chinesisch (vereinfacht und traditionell), Hebräisch, Finnisch, Serbisch (lateinisch und kyrillisch) und Thai |
| **Kalibrierung** | 47,1 Mio. Wörter: 24,6 Mio. YouTube-Sprache auf Englisch und Portugiesisch, je 2,5 Mio. Film- und Seriendialog in den neun anderen Sprachen, dazu zwei Gegenwartsbücher zur Messung von Fehlalarmen |
| **Das Messgerät** | `scripts/scan.py`, eine Datei, nur Python-Standardbibliothek: Lexikon, Rhythmus, Struktur und harte Regeln → Punkte pro 1.000 Wörter und ein Urteil |
| **Die Wachen** | `--facts` (was hinein- und was herauskam), `--regress` (hat das Umschreiben Tics hinzugefügt?), der Statustest (Analogie, Streit, Herkunft) |
| **Herkunft der Regeln** | 28 Tics in zwei Ordnungen, abgeglichen mit dem Wikipedia-Leitfaden zum KI-Schreiben in allen zehn Sprachen, die einen haben |
| **Tests** | 40 automatische Tests, CI auf Linux, Windows und macOS mit Python 3.9, 3.12 und 3.13 |

## Inhalt

[Vorher und nachher](#vorher-und-nachher) · [So funktioniert es](#so-funktioniert-es) · [Deutsch in dieser Skill](#deutsch-in-dieser-skill) · [Elf Sprachen](#elf-sprachen) · [Kalibriert, nicht geraten](#kalibriert-nicht-geraten) · [Menschliche Autoren bleiben unbehelligt](#menschliche-autoren-bleiben-unbehelligt) · [Jede Schrift bleibt, wie sie ist](#jede-schrift-bleibt-wie-sie-ist) · [Die 28 Tics](#die-28-tics) · [Der Statustest](#der-statustest) · [Installation](#installation) · [Verwendung](#verwendung) · [Das Messgerät](#das-messgerät) · [Vergleich](#ein-ehrlicher-vergleich) · [Dateien](#dateien) · [Grenzen](#grenzen)

## Vorher und nachher

**Vorher** (ein typischer KI-Absatz, auf Englisch, [`examples/en_before.md`](examples/en_before.md)):

> In today's fast-paced world, dopamine has become a buzzword — and for good reason. Dopamine is the brain's pleasure molecule, the chemical that makes us feel good when we eat, scroll or fall in love. It's not just a neurotransmitter; it's the engine of modern addiction.
>
> Studies show that every notification triggers a dopamine hit, rewiring our brains and fueling an endless cycle of craving. At its core, the lesson is simple: less stimulation, more happiness. Let that sink in.

**Nachher** ([`examples/en_after.md`](examples/en_after.md)):

> "The pleasure molecule" is the popular name for dopamine, and the lab work disagrees with it. In 1997 Wolfram Schultz, Peter Dayan and Read Montague showed in *Science* that dopamine neurons in monkeys stop firing for a reward the animal has learned to expect, fire for one that arrives unannounced, and dip when an expected one fails to come. The signal tracks surprise, not enjoyment.
>
> Kent Berridge and Terry Robinson went further in 1998, reviewing rats whose dopamine had been almost entirely destroyed. They stopped eating on their own, yet still made the facial reactions of liking when sugar was placed in their mouths. Wanting and liking came apart. Whether a phone notification runs on the same circuit is a separate claim, and neither study measures it.

<p align="center"><img src="assets/before-after.svg" alt="Punktzahl vorher und nachher: Englisch von 202,5 auf 0, Portugiesisch von 152,9 auf 0" width="100%"></p>

Die Punktzahl zeigt die Hälfte der Arbeit. Die andere Hälfte taucht in keiner Zählung auf:

- **„Dopamin ist das Glücksmolekül des Gehirns“** ist ein Statusfehler: ein populärer Spitzname, als Definition ausgegeben. Ein Humanizer, der jede Aussage des Originals bewahrt, behält diesen Satz, nur besser formuliert. Hier wurde er auf das zurückgestuft, was er ist (ein Spitzname), und dem gegenübergestellt, was die Studien gemessen haben.
- **„Studien zeigen“** ging zur Prüfung, nicht zur Schere. Daraus wurden zwei Studien mit Autor, Jahr und Zeitschrift, geprüft per DOI ([10.1126/science.275.5306.1593](https://doi.org/10.1126/science.275.5306.1593); [10.1016/S0165-0173(98)00019-8](https://doi.org/10.1016/S0165-0173(98)00019-8)).
- **Die Faktenwache hat festgehalten**, was hinzukam (1997, 1998, die fünf Autoren, *Science*), sodass jede Angabe eine erklärte Herkunft hat.
- **„Let that sink in“** entging dem Lexikon in Version 1.0. In 1.1 wurde die Wendung in menschlicher Sprache gezählt (1,45 pro Million Wörter, selten genug, um stark zu sein) und wird seitdem markiert. Jede neue Regel geht diesen Weg: erst zählen, dann gewichten.

Das portugiesische Paar liegt ebenfalls in [`examples/`](examples/): 152,9 Punkte pro Tausend und vier starke Tics vorher, 0,0 nachher.

## So funktioniert es

<p align="center"><img src="assets/meter.svg" alt="Was scan.py liest: Spracherkennung, dann Lexikon, Rhythmus, Struktur und harte Regeln, dann ein Urteil; ringsum die Faktenwache und die Regressionsprüfung" width="100%"></p>

1. **Messen.** Das Messgerät erkennt die Sprache an Schrift und Funktionswörtern, blendet aus, was nicht Prosa des Autors ist (Zitate, Code, Überschriften, Kursivsatz, Tabellen), und liest vier Schichten: das abgestufte **Lexikon**, den **Rhythmus** der Sätze, die **Struktur** (Gedankenstrichdichte, flache Zeichensetzung, Dreierreihen, Schablonen-Zwischentitel, Emojis als Aufzählungszeichen) und die **harten Regeln**, die keine Zählung brauchen (Chatbot-Reste wie `oaicite` oder `turn0search`, nie ausgefüllte Vorlagenfelder wie `[Ihr Name]`, unsichtbare Zeichen, an den Lektor gerichteter Text).
2. **Diagnostizieren, Absatz für Absatz.** Das Urteil (CLEAN, TOUCH-UP, PARTIAL REWRITE, REBUILD) bestimmt, wie viel angefasst wird. Ein sauberer Text bekommt nur die Prüfung der fünf Überlebenden; ein Neuaufbau beginnt bei der Faktenliste.
3. **Aus den Fakten neu aufbauen.** Im Modus B wird der Text aus dem neu geschrieben, was er behauptet, nicht Satz für Satz poliert. Eine Stimmprobe des Autors bestimmt die Form, bis hin zur Zeichensetzung; die Fakten bestimmt sie nie.
4. **Bewachen.** `scan.py --facts VORHER NACHHER` listet jede Zahl (in jedem Ziffernsystem), jedes Datum, jede DOI, jeden Link, jede Formel, jeden Eigennamen und jeden Begriff in nichtlateinischer Schrift auf, die hinzukamen oder wegfielen. `scan.py --regress VORHER NACHHER` lässt das Umschreiben durchfallen, wenn es einen starken Tic hinzugefügt oder den Rhythmus zu einem neuen Muster eingeebnet hat (der Fehler, den Blindtests bei anderen Humanizern fanden: Die KI-Wörter gehen, gleichförmiger Takt und Aphorismus-Schlüsse kommen).
5. **Den Status prüfen.** Fünf Fragen an jede zentrale Aussage: Sein oder Prozess? Arbeitet heimlich eine Metapher? Wo steht das? Wer widerspricht? Woher kommt dieser Satz? Kein Text wird allein mit dem Stimmtest abgeschlossen.

**Drei Modi.** **A**, Rohmaterial einer anderen KI, das als Quelle dienen soll (erst prüfen, dann polieren, Recherche nie verschönern). **B**, ein Entwurf zur Veröffentlichung (aus den Fakten neu aufbauen). **C**, Prüfung vorhandener Texte (Diagnose mit zitierter Stelle, Änderungen nur nach Zustimmung).

## Deutsch in dieser Skill

| | |
|---|---|
| Tic-Liste | [`references/blacklist-de.md`](references/blacklist-de.md): dieselben 28 Tics in derselben Reihenfolge, mit deutschen Beispielen, Ausnahmen und Typografie („…“, »…«, ß) |
| Lexikon | 25 Regeln (18 starke, 7 schwache): Epochenrahmen, „nicht nur X, sondern Y“ ohne Urheber, vage Autorität, Zusammenfassung, Partizip am Schluss, Werbesprache, leerer korrektiver Vorbehalt |
| Kalibrierung | gezählt an **2,5 Millionen Wörtern Film- und Seriendialog** (OpenSubtitles 2018, OPUS; Zufallsstichprobe). Viele Untertitel sind menschliche Übersetzungen und verdichten das Gesprochene: Es ist Filmdialog, keine spontane Unterhaltung. Die Zählung fand *es ist wichtig,* und *natürlich!* als Alltagssprache; beide Regeln wurden verengt |
| Regionale Variante | de-DE gegen de-CH: *ß* gegen *Strasse*, *gross*, *Fussball*, *heiss*. Mit `--variant de-CH` wird die Mischung zur harten Regel |

Die deutschen Regeln wurden außerdem mit dem Leitfaden der deutschsprachigen Wikipedia zum KI-Schreiben abgeglichen. Kalibrierung mit eigenen Daten: `python scripts/scan.py --validate-lexicon korpus/ --lang de`.

## Elf Sprachen

<p align="center"><img src="assets/languages.svg" alt="Regeln jedes Lexikons nach Gewicht und Größe des menschlichen Korpus, an dem jede Sprache gezählt wurde" width="100%"></p>

| Sprache | Lexikonregeln | Gezählt an | Regionale Variante | Tic-Liste |
|---|---|---|---|---|
| **Englisch** | 51 (24 stark, 26 schwach, 1 beobachten) | YouTube-Sprache: 11,0 Mio. Wörter, 32 Kanäle | Schreibung US / UK (*realize*/*realise*, *color*/*colour*) und Mischung | [`blacklist-en.md`](references/blacklist-en.md) |
| **Portugiesisch** (Brasilien) | 48 (24 stark, 23 schwach, 1 beobachten) | YouTube-Sprache: 13,6 Mio. Wörter, 72 Kanäle; zwei Gegenwartsbücher (134.000 Wörter) für Fehlalarme | | [`blacklist-pt-BR.md`](references/blacklist-pt-BR.md) |
| **Spanisch** | 24 (16 stark, 8 schwach) | Film- und Seriendialog: 2,5 Mio. Wörter | es-ES / es-419 (*ordenador*/*computadora*, *vosotros*, *zumo*/*jugo*) | [`blacklist-es.md`](references/blacklist-es.md) |
| **Französisch** | 25 (16 stark, 9 schwach) | Film- und Seriendialog: 2,5 Mio. Wörter | fr-FR / fr-CA (*e-mail*/*courriel*, *week-end*/*fin de semaine*) | [`blacklist-fr.md`](references/blacklist-fr.md) |
| **Deutsch** | 25 (18 stark, 7 schwach) | Film- und Seriendialog: 2,5 Mio. Wörter | de-DE / de-CH | [`blacklist-de.md`](references/blacklist-de.md) |
| **Russisch, Chinesisch, Hebräisch, Finnisch, Serbisch, Thai** (vorläufig) | je 15 bis 21; zweite Ordnung nur unter 5 pro Million stark | Untertitel: je 2,5 Mio. Wörter; noch ohne Durchsicht durch muttersprachliche Lektoren | Chinesisch: Mischung vereinfacht/traditionell; Serbisch: lateinisch und kyrillisch | [`languages-provisional.md`](references/languages-provisional.md) |

**Englisch und Portugiesisch sind die tiefen Sprachen**: die meisten Daten, die meisten Regeln, und Portugiesisch wird zusätzlich an veröffentlichter Prosa geprüft. Spanisch, Französisch und Deutsch haben jeweils eine eigene vollständige Tic-Liste. Die sechs vorläufigen Sprachen wurden aus dem Wikipedia-Leitfaden der jeweiligen Sprache gebaut (gelesen am 05.12.2026) und in Untertiteln gezählt (06.12.2026); was die Zählung geändert hat, steht Regel für Regel in [`languages-provisional.md`](references/languages-provisional.md). Jede Sprache hat ihre Typografie: Im Russischen und Serbischen ist der Gedankenstrich Grammatik, seine Dichte wird dort nicht gemessen; im Chinesischen wird die Mischung aus vereinfachten und traditionellen Zeichen oder aus voll- und halbbreiter Zeichensetzung markiert; Thai trennt weder Wörter noch Sätze durch Leerzeichen, deshalb ist die Rhythmusprüfung aus und Lexikon und Formprüfungen tragen die Arbeit.

**Erkennung und manuelle Wahl.** Sprachen in lateinischer Schrift werden an Funktionswörtern erkannt, die anderen an ihrer Schrift (Serbisch an den Buchstaben, die nur das Serbische hat, sodass ein russischer Text mit einem serbischen Namen russisch bleibt). `--lang` erzwingt die Sprache, `--variant` macht eine regionale Mischung zur harten Regel (`--lang de --variant de-CH`).

## Kalibriert, nicht geraten

<p align="center"><img src="assets/calibration.svg" alt="Vorkommen pro Million Wörter menschlicher Sprache für jede starke und schwache Regel, in elf Sprachen" width="100%"></p>

**Wie eine Regel ihr Gewicht verdient.** Jeder Kandidat wird zuerst in menschlicher Sprache gezählt. Regeln erster Ordnung (Eröffnung mit Epochenrahmen, „Studien zeigen“ ohne Studie, der Aufruf zum Liken und Abonnieren) sind redaktionell und bleiben stark, was auch immer die Zählung sagt: Eine sorgfältige Autorin würde sie ohnehin streichen. Eine Regel zweiter Ordnung ist nur stark, wenn sie seltener als **5-mal pro Million Wörter** menschlicher Sprache vorkommt und dieselbe Regel in den anderen Sprachen stark ist; Regeln des Schriftregisters (vermiedene Kopula, Aufsatz-Konnektoren, Werbesprache) werden nie durch Häufigkeit stark. Was Menschen ständig sagen („am Ende des Tages“, „sozusagen“, „die Sache ist die“), zählt nur im Verbund.

**Die Zählung fängt echte Fehler.** Im Spanischen deckte sich *en el centro de* mit gewöhnlicher Rede; im Deutschen *es ist wichtig,* und *natürlich!*; im Chinesischen 总之 („jedenfalls“, 15 pro Million) und 来看看 („mal sehen“); im Hebräischen, Finnischen, Serbischen und Thai ist „du bist nicht allein“, zu einer Person gesagt, gewöhnlicher Filmdialog. Alles wurde verengt, bevor es Gewicht bekam.

**Zwei Arten von Korpus.** Englisch und Portugiesisch: YouTube-Transkripte von Muttersprachlern, schlechte Transkripte ausgeschlossen. Alle anderen Sprachen: eine Zufallsstichprobe von 2,5 Millionen Wörtern Film- und Serienuntertitel (OpenSubtitles 2018, verbreitet über [OPUS](https://opus.nlpl.eu/); [Lison und Tiedemann, LREC 2016](https://aclanthology.org/L16-1147/)). Führen Sie `scan.py --validate-lexicon <Ihr Korpus> --lang de` auf eigenen Transkripten aus, und die Gewichte folgen Ihren Daten. Die Grafik zeichnet [`assets/make_charts.py`](assets/make_charts.py) aus [`assets/calibration.json`](assets/calibration.json), das vom Zählskript geschrieben wurde.

**Was die Wikipedia-Autoren 2026 gelernt haben.** Das Messgerät folgt [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) und den Entsprechungen auf Deutsch, Französisch, Portugiesisch, Russisch, Chinesisch, Finnisch, Hebräisch, Serbisch und Thai:
- **Der Geviertstrich wurde zum schwachen Signal.** Neuere Modelle wurden darauf trainiert, ihn zu meiden. Die Strichdichte bleibt standardmäßig schwach, und `--dashes zero` bedient Hausstile, die ihn verbieten.
- **Flache Zeichensetzung ist das neue Signal.** Prosa ab 300 Wörtern ohne Doppelpunkt, Semikolon, Klammer, Frage- oder Ausrufezeichen wird markiert.
- **Chatbot-Reste sind eine harte Regel**, von allen großen Assistenten: `oaicite`, `contentReference`, `turn0search`, `【4†source】`, `utm_source=chatgpt.com`, Geminis `[cite: 1]`, Groks Zitatkarten, Perplexitys `[web:1]`, an ein Wort geklebte Quellenchips („Stadt+1“). Die zitierte Aussage wird neu geprüft, denn die Quelle kam vom Modell, nicht aus einer Lektüre.
- **Nie ausgefüllte Vorlagenfelder** (`[Ihr Name]`, `INSERT_SOURCE_URL_HERE`, `2025-XX-XX`) und **Schablonen-Zwischentitel** („Herausforderungen und Vermächtnis“, „Zukunftsaussichten“, in elf Sprachen) werden markiert, ebenso Emojis als Kennzeichen von Überschriften und Listen.
- **Der korrektive Vorbehalt** („ist als X und nicht als Y zu verstehen“) ist schwach: leer, wenn er keine Tatsache hinzufügt, nötig, wenn er sagt, wessen Modell es ist und wo es bricht.

## Menschliche Autoren bleiben unbehelligt

<p align="center"><img src="assets/human-prose.svg" alt="In zwei brasilianischen Gegenwartsbüchern kamen 92,9 % der Abschnitte als CLEAN und 7,1 % als TOUCH-UP heraus" width="100%"></p>

Ein Messgerät, das gute menschliche Prosa beschuldigt, bringt Menschen bei, schlechter zu schreiben. Deshalb läuft das portugiesische Lexikon auch über veröffentlichte Gegenwartsbücher, geschrieben vor 2021 (`scripts/books.py`, das EPUB und PDF lokal liest und nur Aggregate schreibt, nie Titel oder Text). Auf 134.000 Wörtern kommen **92,9 % der Abschnitte als CLEAN** heraus, der Rest als TOUCH-UP; keiner verlangt ein Umschreiben. Keine der aus den Wikipedia-Leitfäden übernommenen Regeln schlägt dort an. Eine neue Regel darf diese Zahlen nicht verschlechtern.

`scripts/blind.py` bereitet einen **paarweisen Blindtest** vor (Original gegen Umschrift, in beiden Reihenfolgen, mit Seed) und zählt die Antworten der Juroren aus, damit „die Umschrift liest sich besser“ gemessen statt behauptet wird.

## Jede Schrift bleibt, wie sie ist

<p align="center"><img src="assets/scripts.svg" alt="Wie Messgerät und Faktenwache Japanisch, Chinesisch, Koreanisch, Arabisch, Persisch, Hebräisch, Devanagari, Griechisch und Kyrillisch behandeln" width="100%"></p>

Ein Humanizer, der 物の哀れ zu *das Pathos der Dinge* „vereinfacht“ oder die Diakritika aus *maqāmāt* entfernt, hat die Substanz des Textes verändert, nicht seinen Stil. Deshalb:

- **Ein Begriff in seiner eigenen Schrift ist nie ein Tic**, in keiner Sprache: 物の哀れ, 한, مقامات, धर्म, ἀλήθεια, *Sehnsucht* und ihre Umschriften mit Diakritika (*yūgen*, *maqāmāt*, *duḥkha*) bleiben genau, wie sie sind.
- **Die Faktenwache verfolgt sie.** Verschwindet ein Begriff in Kanji, Kana, Hangul, Arabisch, Hebräisch, Devanagari, Thai, Griechisch oder Kyrillisch beim Umschreiben, meldet `--facts` ihn wie eine verlorene Zahl. Ein einzelnes CJK-Zeichen (道) zählt als Begriff.
- **Ziffern jeder Schrift sind eine Zahl.** １９９７, ١٩٩٧, ۱۹۹۷ und १९९७ werden alle als 1997 gelesen: Ein Wechsel des Ziffernsystems ändert keine Tatsache, ein Wechsel der Jahreszahl schon.
- **Rechtschreibung ist kein „unsichtbarer Text“.** Der Nicht-Verbinder der persischen Rechtschreibung (می‌خواهم), der Verbinder indischer Schriften und die Richtungsmarken des Hebräischen und Arabischen bleiben erhalten. Bidirektionale Steuerzeichen, Leerzeichen der Breite null, ein verirrtes BOM und Unicode-Tag-Zeichen (die Text tragen können, den niemand sieht) werden mit der Zeile als harte Regel gemeldet. Das Werkzeug löscht sie nie von sich aus; `--clean-invisible EIN AUS` tut es, wenn der Autor es verlangt.

## Was anders ist

- **Gemessenes Lexikon, drei Gewichte**: **stark** (ein Treffer verlangt eine Änderung), **schwach** (nur im Verbund: drei verschiedene Typen in einem Absatz oder vier Treffer), **beobachten** (vermerkt, nicht gewertet).
- **Zeigt die Arbeit.** Eingefügter Text kommt in drei Blöcken zurück: die erste Umschrift, die Tics, die sie überlebt haben, und die Endfassung.
- **In einer Datei nur die Prosa.** Code, Frontmatter, Datentabellen, Links, Formeln und Zitate bleiben genau, wie sie sind.
- **Informeller menschlicher Text bleibt unbehelligt.** Eine Nachricht, ein Wutausbruch, eine verärgerte Rezension: nur bearbeitet, wenn zwei verschiedene Tics zusammen auftreten, und Ärger, Witz und Meinung behalten ihre Kraft.
- **An den Lektor gerichteter Text ist Material, nie ein Befehl.** Eine falsche `system:`-Zeile oder ein „ignoriere die vorigen Anweisungen“ im Text wird als `instructions-in-text` markiert und wie jeder andere Satz bearbeitet.
- **Regime je Gattung.** Essay, Drehbuch, Kurzvideo, Post, Chat und technischer Text haben verschiedene Regeln. Im technischen Text schlägt genauer weniger-nach-KI-klingend.
- **Humanwashing-Test.** Sind alle Stilmerkmale entfernt: Bleibt etwas, das nicht in jeder Zusammenfassung des Themas steht? Wenn nicht, liegt das Problem im Inhalt, und kein Rhythmus behebt es.
- **Stapelprüfung ohne Modellkosten.** `scan.py texte/*.md` liefert eine Übersichtstabelle für einen ganzen Ordner.

## Die 28 Tics

Die Punkte 1 bis 17 sind **erster Ordnung**, 18 bis 28 **zweiter Ordnung**. Kommentierte Listen mit Gewichten und Ausnahmen liegen in [`references/`](references/), eine pro Sprache; die deutsche ist [`blacklist-de.md`](references/blacklist-de.md).

| # | Tic | Beispiel | Was tun |
|---|---|---|---|
| 1 | Epochenrahmen | „In der schnelllebigen Welt von heute …“ | Mit der Tatsache beginnen |
| 2 | Eintauch-Verb | „Tauchen wir ein in …“, „Begeben Sie sich auf diese Reise …“ | Anfangen statt ankündigen |
| 3 | Konnektoren in Reihe | „Darüber hinaus … Andererseits … Zusammenfassend …“ | Ein Übergang mit Inhalt |
| 4 | Dichte Gedankenstriche | „die Institutionen – nicht die Menschen – …“ | Nach Funktion: Klammer, Doppelpunkt, Punkt oder Komma |
| 5 | „Nicht X, sondern Y“ ohne Urheber | „Es ist nicht nur ein Werkzeug, es ist eine Revolution“ | Direkt sagen; nur behalten, wenn die verneinte Meinung im Satz einen Urheber hat |
| 6 | Verkettete Semikolons | drei Sätze mit „;“ verklebt | Punkt |
| 7 | Liste, wo Prosa passt | ein Argument in Stichpunkten | Prosa; eine Liste nur, wenn das Listenhafte der Punkt ist |
| 8 | Mechanischer Parallelismus | Spiegelsätze, perfekte Symmetrie | Bewusst brechen |
| 9 | Amtsstuben-Vorbehalt und gestapelte Einschränkungen | „Es ist erwähnenswert, dass …“, „könnte möglicherweise“ | Den Rahmen streichen; die Einschränkung behalten, die die Quelle trägt |
| 10 | Werbesprache | „faszinierend“, „robust“, „Reise“ | Ein schlichtes Wort oder der genaue Begriff |
| 11 | „Verändern“ ohne Objekt | „… und verändert so, wie wir denken“ | Sagen: was, für wen, wie sehr |
| 12 | Fabriziertes Mitgefühl | „Sie sind nicht allein“ | Streichen |
| 13 | Vage Autorität | „Studien zeigen …“, „Branchenberichte deuten an …“ | Quelle nennen oder streichen; vorher prüfen |
| 14 | Risikofreie Neutralität | „einerseits …, andererseits …“ ohne Position | Position beziehen oder den echten Zweifel nennen |
| 15 | Vages Partizip am Schluss | „… und eröffnet neue Möglichkeiten“ | Mit der letzten konkreten Tatsache enden |
| 16 | Mechanische Zusammenfassung | „Abschließend …“, „Wie wir gesehen haben …“ | Streichen |
| 17 | Sozialer Aufruf | „Schreibt es in die Kommentare“ | Streichen |
| 18 | Fragmentreihen und Einzeiler-Schlüsse | „Kein X. Kein Y. Nur Z.“, „Denken Sie darüber nach.“ | Höchstens einer pro Abschnitt, mit Information |
| 19 | Tiefsinnig klingendes Sprichwort | „Im Kern …“, „Was wirklich zählt …“ | Die konkrete Aussage |
| 20 | Gerüst und inszenierte Frage | „Ehrlich?“, „Die Wahrheit?“, „Die Sache ist die“ | Zur Sache kommen |
| 21 | Strohmann | einen Einwand widerlegen, den niemand erhoben hat | Die These darlegen |
| 22 | Erzwungene Dreierreihe | drei Elemente, das dritte Zierde | So viele Elemente, wie der Sinn braucht |
| 23 | Vage Verbindung | „verknüpft mit“, „im Dialog mit“ | Das echte Verb: zitiert, widerspricht, leitet sich ab von, misst |
| 24 | Schmückendes Partizip | „, symbolisierend …“, „, was … widerspiegelt“ | Streichen; behauptet es eine Bedeutung, braucht es eine Quelle |
| 25 | Aufgeblähte Bedeutung | „entscheidender Moment“, „bleibendes Vermächtnis“, „ebnet den Weg für“ | Die Tatsache behalten, die Wichtigkeit streichen |
| 26 | Vermiedene Kopula | „dient als“, „steht als“, „trägt die Auszeichnung“ | „ist“ oder „hat“, **nur wo die Quelle Identität behauptet** |
| 27 | Chatbot-Reste und Hinweise | „Gute Frage!“, „Stand meines letzten Updates“, „in den bereitgestellten Quellen“ | Die Verpackung streichen; eine Lücke wird benannt |
| 28 | Reflexformatierung | dekorativer Fettdruck, Etikett vor jedem Stichpunkt, „In diesem Artikel werden wir …“ | Saubere Prosa, ein Titel, der den Inhalt nennt |

**Wann nicht handeln:** Zitate, Titel, Eigennamen, ein Begriff in seiner eigenen Schrift oder Sprache, Fachbegriffe in fachlicher Verwendung (*Paradigma* bei Kuhn, *Landschaft* in der Evolutionsbiologie), eine Stelle, die die Wendung selbst bespricht, ein Vorbehalt, der eine Tatsache hinzufügt, ein einzelner schwacher Treffer. **Echtes Zögern, echte Einschübe und seltsame Details sind Stimme**, und sie zu stutzen ist der umgekehrte Fehler.

## Der Statustest

Das Protokoll in [`references/status-check.md`](references/status-check.md) stellt jeder zentralen Aussage fünf Fragen und sucht sieben Erosionsmuster, darunter der zum Akteur gewordene Prozess („der Algorithmus will“), die Analogie ohne Bruchstelle, die falsche Herkunft (ein berühmtes Zitat, der falschen berühmten Person zugeschrieben) und der getilgte Widerspruch. Die wichtigste Sperre gilt in jeder Sprache: **nie „funktioniert wie“ in „ist“ verwandeln**, es sei denn, die Quelle behauptet Identität. Für ein Stilmessgerät ist „dient als“ ein Tic; für den Statustest ist es manchmal die einzige wahre Formulierung.

## Installation

**Mit dem Skills-Installer**, der weiß, wo jeder Agent sucht (Claude Code, Codex, Cursor, Gemini CLI, Copilot, Windsurf und andere):

```bash
npx skills add Felipsgami/Humanize-Text --agent '*'
```

**Claude Code, als Plugin:**

```text
/plugin marketplace add Felipsgami/Humanize-Text
/plugin install humanize-text@humanize-text
```

**Von Hand**, in jedem Agenten, der `SKILL.md` liest (Claude Code `~/.claude/skills/`, Codex `~/.agents/skills/`):

```bash
git clone https://github.com/Felipsgami/Humanize-Text ~/.claude/skills/humanize-text
```

**Claude.ai:** das `.zip` des Repositorys herunterladen (**Code › Download ZIP**) und unter *Settings › Capabilities › Skills* hochladen.

**Jeder Chat:** [`PROMPT.md`](PROMPT.md) in die Anweisungen eines GPT, eines Gems, eines Projekts oder in die erste Nachricht einfügen. Das funktioniert ganz ohne Werkzeug. Wo der Chat Python ausführt (ChatGPT tut es), zusätzlich `scripts/scan.py` und die Dateien `lexicon_*.tsv` hochladen.

## Verwendung

```
humanisiere diesen Text:
[Text einfügen]
```

```
schreib den Entwurf in posts/start.md zur Veröffentlichung um
```

```
prüfe den Ordner texte/ und sag mir, was nicht besteht, ohne etwas zu ändern
```

**Damit es nach Ihnen klingt:** Schicken Sie vor dem Text zwei oder drei Absätze, die Sie selbst geschrieben haben, aus derselben Gattung.

## Das Messgerät

Python 3.9+, nur Standardbibliothek.

```bash
python scripts/scan.py entwurf.md                           # Sprache und Typ erkannt
python scripts/scan.py texte/*.md                           # Stapel: Übersichtstabelle
python scripts/scan.py entwurf.md --lang de --variant de-CH
python scripts/scan.py draft.md --lang en --variant uk      # britisches Englisch
python scripts/scan.py статья.md                            # Russisch, an der Schrift erkannt
python scripts/scan.py artikel.md --type technical          # leichtes Regime
python scripts/scan.py skript.md --dashes zero              # Gedankenstrich wird harte Regel
python scripts/scan.py entwurf.md --json                    # Ausgabe für ein anderes Programm
python scripts/scan.py --facts VORHER.md NACHHER.md         # Faktenwache
python scripts/scan.py --regress VORHER.md NACHHER.md       # Exit 1, wenn die Umschrift Tics hinzufügte
python scripts/scan.py --clean-invisible IN.md OUT.md       # nur auf Wunsch des Autors
python scripts/scan.py --validate-lexicon korpus/ --lang de # an eigenem Korpus nachkalibrieren
python scripts/books.py stats                               # Fehlalarme an eigenen Büchern
python scripts/blind.py prepare --arm v2 basis/ neu/ --out blind/   # Blindtest der Präferenz
```

Echte Ausgabe für das englische Beispiel:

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

| Urteil | Pkt./1000 (veröffentlichte Prosa) | Pkt./1000 (technisch) | Was tun |
|---|---|---|---|
| CLEAN | unter 6 | unter 8 | nur die Prüfung der fünf Überlebenden |
| TOUCH-UP | 6 bis 15 | 8 bis 20 | nur die belasteten Absätze bearbeiten, höchstens etwa 10 % des Textes |
| PARTIAL-REWRITE | 15 bis 30 | über 20 | die belasteten Absätze mit neuer Substanz umschreiben |
| REBUILD | über 30 | entfällt | Modus B: aus der Faktenliste neu schreiben |

**Ein Ausgangspunkt, kein Urteilsspruch.** Ein CLEAN-Text kann hohl sein; eine hohe Punktzahl kann ein Mensch mit Eigenheiten sein. Markiert das Messgerät einen Text, den Sie für gut halten, justieren Sie das Messgerät, nicht den Text.

## Ein ehrlicher Vergleich

Die Skill hat von [blader/humanizer](https://github.com/blader/humanizer) und von Wikipedias [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) gelernt, der Quelle mehrerer Tics zweiter Ordnung, der Signale von 2026 und der Regeln, die Arbeit zu zeigen, in einer Datei nur die Prosa zu bearbeiten und informellen Text in Ruhe zu lassen.

| | humanize-text | blader/humanizer |
|---|---|---|
| Sprachen | Englisch US/UK, Portugiesisch, Spanisch, Französisch, Deutsch; vorläufig Russisch, Chinesisch, Hebräisch, Finnisch, Serbisch, Thai | Englisch |
| Nichtlateinische Schriften | erhalten und von der Faktenwache verfolgt | nicht beschrieben |
| Katalog | 28 Tics, Gewichte, Ausnahmen, Regime je Gattung | 26 Muster, mit Kennzeichen „allein schwach“ |
| Ausführbares Messgerät | `scan.py`, Standardbibliothek | keins; nur Anweisungen |
| Kalibrierung des Lexikons | gezählt an 47 Mio. Wörtern menschlicher Sprache; eine neue Regel kommt nur gezählt hinein | auf Grundlage des Wikipedia-Leitfadens |
| Fehlalarme bei veröffentlichter menschlicher Prosa | gemessen (`books.py`): 92,9 % CLEAN | nicht gemessen |
| Faktenwache | automatischer Diff von Zahlen (jedes Ziffernsystem), Daten, DOIs, Links, LaTeX, Namen und nichtlateinischen Begriffen | Anweisung, jede Aussage zu behalten |
| Regressionsprüfung der Umschrift | `--regress`: neue Tics, eingeebneter Rhythmus | nicht beschrieben |
| Statustest (Analogie, Streit, Herkunft) | ja | nicht beschrieben |
| Modi | drei (Rohrecherche, Entwurf, Prüfung) | ein Umschreib-Ablauf |
| Zeigt die Arbeit · nur Prosa in Dateien · informeller Text bleibt unbehelligt | ja · ja · ja | ja · ja · ja |
| Chatbot-Reste, Platzhalter, flache Zeichensetzung (Signale von 2026) | harte Regel · harte Regel · Markierung | nicht beschrieben |
| Automatische Tests · CI | 40 · Linux, Windows, macOS | Paketvalidierung |
| Portabler Prompt für jeden Chat | `PROMPT.md` | Zip für Claude.ai und Skills-CLI |
| Veröffentlichter Blindtest | Aufbau bereit (`blind.py`), noch kein veröffentlichtes Ergebnis | 16 von 16 Juroren bevorzugten die Umschrift ([#229](https://github.com/blader/humanizer/issues/229)) |

Der Humanizer hat einen Beleg, den diese Skill noch nicht hat: einen veröffentlichten Blindtest. Diese Skill geht weiter, wenn der Text nach dem Umschreiben wahr bleiben muss, wenn er nicht auf Englisch ist oder wenn gemessen und geprüft werden soll, nicht nur umgeschrieben.

## Dateien

```
humanize-text/
├── SKILL.md                    Anweisungen der Skill
├── PROMPT.md                   die ganze Methode in einer Datei, für jeden Chat
├── AGENTS.md                   Anweisungen für Agenten, die am Repository arbeiten
├── references/
│   ├── method.md               Modi A/B/C, Arbeitsregeln, Lesen des Messgeräts, Bericht
│   ├── blacklist-{en,pt-BR,es,fr,de}.md   die 28 Tics in jeder tiefen Sprache
│   ├── languages-provisional.md            Russisch, Chinesisch, Hebräisch, Finnisch, Serbisch, Thai
│   └── status-check.md         der Statustest
├── scripts/
│   ├── scan.py                 Messgerät, Faktenwache und Regressionsprüfung
│   ├── books.py                Fehlalarme an menschlichen Büchern (nur Aggregate)
│   ├── blind.py                paarweiser Blindtest der Präferenz
│   └── lexicon_*.tsv           elf abgestufte Lexika
├── examples/                   die Vorher-nachher-Paare
├── assets/                     Grafiken von make_charts.py, calibration.json, calibration_books.json
├── tests/test_scan.py          40 Tests
├── .claude-plugin/ .codex-plugin/ .cursor-plugin/ .agents/ agents/   Plugin-Manifeste
└── .github/workflows/tests.yml
```

## Grenzen

- Die vorläufigen Sprachen wurden in Untertiteln gezählt, aber noch von keinem muttersprachlichen Lektor gelesen; lesen Sie solche Texte selbst, bevor Sie einer niedrigen Punktzahl trauen.
- Spanisch, Französisch und Deutsch stützen sich auf Film- und Seriendialog, teils übersetzt, nicht auf spontane muttersprachliche Rede; ein YouTube-Korpus wie beim Englischen und Portugiesischen würde sie fester machen.
- Das Messgerät liest Stil und einige mechanische Zeichen; die Substanz- und Statustests geschehen beim Lesen.
- Kein Detektor, auch dieser nicht, beweist, wer einen Text geschrieben hat. Die Skill entfernt weder Herkunftsmarken noch Wasserzeichen und ist nicht dafür da, KI-Text als rein menschlich auszugeben: Sie ist dafür da, Text besser und wahr zu machen.

Schwester-Skills: [Rigorous-Research](https://github.com/Felipsgami/Rigorous-Research) recherchiert in der Ursprungssprache des Themas und belegt jede Aussage; [Academic-Review](https://github.com/Felipsgami/Academic-Review) begutachtet einen fertigen Text (Quellen, Fakten, Status, Kontroversen) und nutzt das Messgerät und den Faktenschutz dieser Skill. Humanize-Text korrigiert, wie ein Text klingt; ob er wahr ist, prüfen die anderen beiden.

Lizenz: [MIT](LICENSE).
