# Schwarze Liste und Stilregeln · Deutsch (Deutschland und Schweiz)

Der sprachabhängige Teil der Methode. Der Ablauf steht in `method.md`, der Wahrheitstest (Status) in `status-check.md`.

**Kalibrierung: gezählt an Film- und Seriendialog** (2,5 Millionen Wörter, OpenSubtitles 2018, OPUS; eine Regel zweiter Ordnung ist nur unter 5 Vorkommen pro Million `strong`; Untertitel sind teils menschliche Übersetzungen). Quelle ist vor allem die Seite der deutschsprachigen Wikipedia *Anzeichen für KI-generierte Inhalte*, die ausführlichste nach der englischen: Werbesprache, redaktionelle Kommentare, bestimmte Konjunktionen, Fazit, Schlussfolgerungen über Herausforderungen, negative Parallelismen, Trikolon, oberflächliche Analysen mit Partizip I, vage Autoritäten, falsche Erweiterung, Formulierungsreste aus dem Dialog mit dem Bot. Neu kalibrieren mit eigenem Sprachkorpus: `scan.py --validate-lexicon <Ordner> --lang de`.

## Die 28 Punkte

**Einstiege**
1. **Epochenrahmen:** „In einer Welt, in der …", „Im digitalen Zeitalter", „Seit Anbeginn der Zeit". Mit der Tatsache beginnen.
2. **Eintauch-Verb:** „Tauchen wir ein", „Begeben wir uns auf die Reise".

**Struktur und Übergang**
3. **Konjunktionen in Serie:** „Darüber hinaus", „Außerdem", „Ferner", „Zusätzlich" (Wikipedia: *Bestimmte Konjunktionen*).
4. **Gedankenstrich im Übermaß:** im Deutschen der Halbgeviertstrich mit Leerzeichen; das Indiz ist die Dichte.
5. **„Nicht nur …, sondern auch"**, „Es geht nicht nur um …, sondern": nur erlaubt, wenn die verneinte Meinung einen genannten Urheber hat (Wikipedia: *Negative Parallelismen*).
6. **Semikolon-Ketten.**
7. **Listen statt Prosa** (Wikipedia: *Listen*).
8. **Mechanischer Parallelismus.**

**Ton und Inhalt**
9. **Redaktioneller Kommentar:** „Es ist wichtig zu beachten", „Es ist bemerkenswert", „Keine Diskussion wäre vollständig ohne". Ein Vorbehalt, der eine Tatsache bringt, bleibt.
10. **Werbesprache:** „reiches kulturelles Erbe", „atemberaubend", „im Herzen von", „eingebettet in", „bahnbrechend", „nahtlos".
11. **„Verändern" ohne Objekt.**
12. **Falsche Empathie:** „Du bist nicht allein".
13. **Vage Autorität:** „Studien zeigen", „Branchenberichte", „Beobachter haben". Quelle nennen, vorher prüfen.
14. **Risikolose Neutralität.**

**Schlüsse**
15. **Vager Schluss:** „… den Weg ebnen für", „… die Zukunft prägen".
16. **Zusammenfassung und Fazit:** „Zusammenfassend lässt sich sagen", ein Abschnitt „Fazit" (Wikipedia: *Fazit*).
17. **Social-Media-Aufruf:** „Lasst einen Kommentar da", „Abonniert den Kanal".

**Zweite Ordnung**
18. **Fragmentketten und Einzeiler-Schluss:** „Denk mal darüber nach.", „Und das ändert alles."
19. **Tiefes Sprichwort:** „Im Kern geht es um", „Worauf es wirklich ankommt".
20. **Gerüst und inszenierte Frage:** „Das musst du wissen", „Der Haken?", „Die Wahrheit?".
21. **Strohmann.**
22. **Trikolon** (Wikipedia: *Trikolon*).
23. **Vage Verbindung:** „verbunden mit", „im Dialog mit". Die echte Beziehung nennen.
24. **Partizip-I-Analyse:** „, hervorhebend …", „, widerspiegelnd …" (Wikipedia: *Oberflächliche Analysen*).
25. **Aufgeblasene Bedeutung:** „bleibendes Vermächtnis", „Trotz seiner Erfolge steht … vor Herausforderungen", „Zukunftsaussichten" (Wikipedia: *Schlussfolgerungen*).
26. **Vermiedene Kopula:** „dient als", „stellt … dar", „fungiert als". „Funktioniert wie" ist ein Statusmarker und bleibt.
27. **Chatbot-Reste und Wissensgrenze:** „Ich hoffe, das hilft", „Natürlich!", „Bis zu meinem letzten Update", Briefformeln mit „Betreff:".
28. **Reflexhafte Formatierung:** dekorativer Fettdruck, Emojis, Markdown im Fließtext, Text, der über sich selbst spricht.

**Falsche Erweiterung** (Wikipedia): „von X über Y bis zu Z" als rhetorische Aufzählung; räumlich oder zeitlich wörtlich gemeint ist erlaubt.

**Muster von 2026:** der leere korrektive Vorbehalt, „sollte als X verstanden werden, nicht als Y", „die verfügbaren Informationen belegen nicht". Schwaches Gewicht: Bringt er eine Tatsache, bleibt er.

## Wann nicht eingreifen
Zitat, Titel, Eigenname, Begriff in seiner Originalschrift oder -sprache (物の哀れ, مقامات, धर्म) oder seine Umschrift mit Diakritika, Fachbegriff im fachlichen Sinn, Passage, die den Ausdruck selbst bespricht, Vorbehalt mit Tatsache, ein einzelner schwacher Treffer. **Echtes Zögern, ein ehrlicher Einschub und ein seltsames Detail sind Stimme.**

## Varianten und Typografie
`--variant de-CH` meldet „ß" (das Schweizer Hochdeutsch nicht verwendet); `--variant de-DE` meldet Schweizer Formen wie „Strasse", „gross". Anführungszeichen „…" in Deutschland, «…» in der Schweiz.

## Humanwashing-Test
Sind alle Stilmerkmale gelöscht, bleibt dann etwas, das in keiner Zusammenfassung des Themas steht? Wenn nicht, liegt das Problem im Inhalt.
