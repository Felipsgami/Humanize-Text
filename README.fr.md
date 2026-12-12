<p align="center"><img src="assets/banner.svg" alt="humanize-text : retire l'accent d'IA d'un texte sans changer ce qu'il dit et sans laisser passer ce qu'il dit de faux" width="100%"></p>

<p align="center">
<a href="README.md">English</a> · <a href="README.pt-BR.md">Português</a> · <a href="README.es.md">Español</a> · <strong>Français</strong> · <a href="README.de.md">Deutsch</a>
</p>

<p align="center">
<a href="https://github.com/Felipsgami/Humanize-Text/actions/workflows/tests.yml"><img src="https://github.com/Felipsgami/Humanize-Text/actions/workflows/tests.yml/badge.svg" alt="tests"></a>
<img src="https://img.shields.io/badge/lexique-47%2C1%20M%20de%20mots-2E5A55" alt="calibré sur 47,1 millions de mots">
<img src="https://img.shields.io/badge/langues-11-C42021" alt="onze langues">
<img src="https://img.shields.io/badge/tests-40-2E5A55" alt="40 tests">
<img src="https://img.shields.io/badge/d%C3%A9pendances-aucune-A8842F" alt="aucune dépendance">
<img src="https://img.shields.io/badge/python-3.9%2B%20%C2%B7%20stdlib-blue" alt="python 3.9+">
<img src="https://img.shields.io/badge/licence-MIT-blue" alt="MIT">
</p>

<p align="center"><b>Une skill pour agents qui retire l'accent d'IA d'un texte, sans changer ce qu'il dit<br>et sans laisser passer ce qu'il dit de faux.</b></p>

La plupart des « humaniseurs » sont une liste de mots interdits et un prompt qui ordonne de *réécrire*. La prose devient plus lisse et chaque erreur du modèle reste en place, parfois mieux tournée. Cette skill fait le chemin inverse : elle **mesure** les tics avec un lexique compté sur 47 millions de mots de langage humain réel, **reconstruit** le texte à partir de sa liste de faits au lieu de polir phrase après phrase, **surveille** chaque chiffre, nom, date, lien et formule pendant la réécriture et **teste le statut** de chaque affirmation, pour qu'une analogie ne ressorte pas en définition ni une controverse en consensus.

Elle fonctionne dans tout agent qui lit le format ouvert [Agent Skills](https://agentskills.io/) (Claude Code, Codex, Cursor, Gemini CLI, Hermes, OpenClaw et d'autres) et, en collant un seul fichier ([`PROMPT.md`](PROMPT.md)), dans n'importe quel chat : ChatGPT, Gemini, DeepSeek, Kimi, Qwen, Mistral, Grok, Copilot.

## En bref

| | |
|---|---|
| **Langues** | anglais (US/UK), portugais (Brésil), espagnol (Espagne/Amérique latine), français (France/Québec), allemand (Allemagne/Suisse) ; provisoires : russe, chinois (simplifié et traditionnel), hébreu, finnois, serbe (latin et cyrillique) et thaï |
| **Calibrage** | 47,1 millions de mots : 24,6 millions de parole YouTube en anglais et en portugais, 2,5 millions de dialogue de films et de séries dans chacune des neuf autres langues, et deux livres contemporains pour mesurer les fausses alertes |
| **Le mesureur** | `scripts/scan.py`, un fichier, bibliothèque standard de Python seulement : lexique, rythme, structure et règles dures → points pour mille mots et un verdict |
| **Les gardes** | `--facts` (ce qui est entré et sorti), `--regress` (la réécriture a-t-elle ajouté des tics ?), le test de statut (analogie, controverse, provenance) |
| **Origine des règles** | 28 tics en deux ordres, confrontés au guide de Wikipédia sur l'écriture d'IA dans les dix langues qui en ont un |
| **Tests** | 40 tests automatiques, CI sous Linux, Windows et macOS avec Python 3.9, 3.12 et 3.13 |

## Sommaire

[Avant et après](#avant-et-après) · [Fonctionnement](#fonctionnement) · [Le français dans cette skill](#le-français-dans-cette-skill) · [Onze langues](#onze-langues) · [Calibré, pas deviné](#calibré-pas-deviné) · [L'écrivain humain est laissé tranquille](#lécrivain-humain-est-laissé-tranquille) · [Chaque écriture reste telle quelle](#chaque-écriture-reste-telle-quelle) · [Les 28 tics](#les-28-tics) · [Le test de statut](#le-test-de-statut) · [Installation](#installation) · [Utilisation](#utilisation) · [Le mesureur](#le-mesureur) · [Comparaison](#une-comparaison-honnête) · [Fichiers](#fichiers) · [Limites](#limites)

## Avant et après

**Avant** (un paragraphe d'IA typique, en anglais, [`examples/en_before.md`](examples/en_before.md)) :

> In today's fast-paced world, dopamine has become a buzzword — and for good reason. Dopamine is the brain's pleasure molecule, the chemical that makes us feel good when we eat, scroll or fall in love. It's not just a neurotransmitter; it's the engine of modern addiction.
>
> Studies show that every notification triggers a dopamine hit, rewiring our brains and fueling an endless cycle of craving. At its core, the lesson is simple: less stimulation, more happiness. Let that sink in.

**Après** ([`examples/en_after.md`](examples/en_after.md)) :

> "The pleasure molecule" is the popular name for dopamine, and the lab work disagrees with it. In 1997 Wolfram Schultz, Peter Dayan and Read Montague showed in *Science* that dopamine neurons in monkeys stop firing for a reward the animal has learned to expect, fire for one that arrives unannounced, and dip when an expected one fails to come. The signal tracks surprise, not enjoyment.
>
> Kent Berridge and Terry Robinson went further in 1998, reviewing rats whose dopamine had been almost entirely destroyed. They stopped eating on their own, yet still made the facial reactions of liking when sugar was placed in their mouths. Wanting and liking came apart. Whether a phone notification runs on the same circuit is a separate claim, and neither study measures it.

<p align="center"><img src="assets/before-after.svg" alt="Score avant et après : anglais de 202,5 à 0, portugais de 152,9 à 0" width="100%"></p>

Le score montre la moitié du travail. L'autre moitié n'apparaît dans aucun décompte :

- **« La dopamine est la molécule du plaisir »** est une erreur de statut : un surnom populaire présenté comme une définition. Un humaniseur qui conserve chaque affirmation de l'original garde cette phrase, mieux écrite. Ici, elle a été ramenée à ce qu'elle est (un surnom) et confrontée à ce que les études ont mesuré.
- **« Des études montrent »** est allé à la vérification, pas aux ciseaux. C'est devenu deux études avec auteur, année et revue, vérifiées par DOI ([10.1126/science.275.5306.1593](https://doi.org/10.1126/science.275.5306.1593) ; [10.1016/S0165-0173(98)00019-8](https://doi.org/10.1016/S0165-0173(98)00019-8)).
- **La garde des faits a enregistré** ce qui est entré (1997, 1998, les cinq auteurs, *Science*), pour que chaque donnée ait une origine déclarée.
- **« Let that sink in »** échappait au lexique en version 1.0. En 1.1, l'expression a été comptée dans la parole humaine (1,45 par million de mots, assez rare pour être forte) et a commencé à être signalée. Toute nouvelle règle suit ce chemin : compter d'abord, pondérer ensuite.

La paire en portugais est aussi dans [`examples/`](examples/) : 152,9 points pour mille et quatre tics forts avant, 0,0 après.

## Fonctionnement

<p align="center"><img src="assets/meter.svg" alt="Ce que lit scan.py : détection de la langue, puis lexique, rythme, structure et règles dures, puis un verdict ; autour, la garde des faits et le contrôle de régression" width="100%"></p>

1. **Mesurer.** Le mesureur détecte la langue par l'écriture et les mots-outils, masque ce qui n'est pas la prose de l'auteur (citations, code, titres, italiques, tableaux) et lit quatre couches : le **lexique** gradué, le **rythme** des phrases, la **structure** (densité de tirets, ponctuation plate, triades, intertitres de modèle, émojis en guise de puces) et les **règles dures**, qui n'ont pas besoin de décompte (traces de chatbot comme `oaicite` ou `turn0search`, champs de modèle jamais remplis comme `[Votre nom]`, caractères invisibles, texte adressé au correcteur).
2. **Diagnostiquer, paragraphe par paragraphe.** Le verdict (CLEAN, TOUCH-UP, PARTIAL REWRITE, REBUILD) décide de l'ampleur de l'intervention. Un texte propre ne passe que la revue des cinq survivants ; une reconstruction part de la liste des faits.
3. **Reconstruire à partir des faits.** En mode B, le texte est réécrit à partir de ce qu'il affirme, pas poli phrase après phrase. Un échantillon de la voix de l'auteur commande la forme, jusqu'à la ponctuation ; jamais les faits.
4. **Surveiller.** `scan.py --facts AVANT APRÈS` liste chaque nombre (dans tout système de chiffres), date, DOI, lien, formule, nom propre et terme en écriture non latine entré ou sorti. `scan.py --regress AVANT APRÈS` recale la réécriture qui a ajouté un tic fort ou aplati le rythme en un nouveau motif (l'échec que les tests à l'aveugle ont trouvé chez d'autres humaniseurs : les mots d'IA partent, la cadence uniforme et les chutes en aphorisme arrivent).
5. **Tester le statut.** Cinq questions pour chaque affirmation centrale : être ou processus ? Une métaphore travaille-t-elle en douce ? Où est-ce écrit ? Qui n'est pas d'accord ? D'où vient cette phrase ? Aucun texte ne se clôt sur le seul test de la voix.

**Trois modes.** **A**, matériau brut d'une autre IA qui servira de source (auditer avant de polir, ne jamais embellir une recherche). **B**, un brouillon à publier (reconstruire à partir des faits). **C**, audit de textes existants (diagnostic avec le passage cité, modifications seulement après accord).

## Le français dans cette skill

| | |
|---|---|
| Liste des tics | [`references/blacklist-fr.md`](references/blacklist-fr.md) : les mêmes 28 tics, dans le même ordre, avec des exemples en français, les exceptions et la typographie (espace insécable avant `; : ! ?`, guillemets « … ») |
| Lexique | 25 règles (16 fortes, 9 faibles) : cadre d'époque, « ce n'est pas X, c'est Y » sans auteur, autorité anonyme, récapitulation, participe de clôture, mots de brochure, réserve corrective vide |
| Calibrage | compté sur **2,5 millions de mots de dialogue de films et de séries** (OpenSubtitles 2018, OPUS ; échantillon aléatoire). Beaucoup de sous-titres sont des traductions humaines et le sous-titre condense la parole : c'est du dialogue de film, pas de la conversation spontanée |
| Variante régionale | fr-FR contre fr-CA : *e-mail*/*courriel*, *week-end*/*fin de semaine*, *faire du shopping*/*magasiner*, *portable*/*cellulaire*. Avec `--variant fr-CA`, le mélange devient une règle dure |

Les règles du français ont aussi été confrontées au guide de la Wikipédia francophone sur l'écriture d'IA. Pour calibrer sur vos propres données : `python scripts/scan.py --validate-lexicon corpus/ --lang fr`.

## Onze langues

<p align="center"><img src="assets/languages.svg" alt="Règles de chaque lexique par poids et taille du corpus humain sur lequel chaque langue a été comptée" width="100%"></p>

| Langue | Règles du lexique | Compté sur | Variante régionale | Liste des tics |
|---|---|---|---|---|
| **Anglais** | 51 (24 fortes, 26 faibles, 1 à surveiller) | parole YouTube : 11,0 M de mots, 32 chaînes | orthographe US / UK (*realize*/*realise*, *color*/*colour*) et mélange | [`blacklist-en.md`](references/blacklist-en.md) |
| **Portugais** (Brésil) | 48 (24 fortes, 23 faibles, 1 à surveiller) | parole YouTube : 13,6 M de mots, 72 chaînes ; deux livres contemporains (134 000 mots) pour les fausses alertes | | [`blacklist-pt-BR.md`](references/blacklist-pt-BR.md) |
| **Espagnol** | 24 (16 fortes, 8 faibles) | dialogue de films et de séries : 2,5 M de mots | es-ES / es-419 (*ordenador*/*computadora*, *vosotros*, *zumo*/*jugo*) | [`blacklist-es.md`](references/blacklist-es.md) |
| **Français** | 25 (16 fortes, 9 faibles) | dialogue de films et de séries : 2,5 M de mots | fr-FR / fr-CA | [`blacklist-fr.md`](references/blacklist-fr.md) |
| **Allemand** | 25 (18 fortes, 7 faibles) | dialogue de films et de séries : 2,5 M de mots | de-DE / de-CH (*ß* contre *Strasse*, *gross*) | [`blacklist-de.md`](references/blacklist-de.md) |
| **Russe, chinois, hébreu, finnois, serbe, thaï** (provisoires) | 15 à 21 chacune ; second ordre fort seulement sous 5 par million | sous-titres : 2,5 M de mots chacune ; pas encore de relecture par un correcteur natif | chinois : mélange simplifié/traditionnel ; serbe : latin et cyrillique | [`languages-provisional.md`](references/languages-provisional.md) |

**L'anglais et le portugais sont les langues profondes** : le plus de données, le plus de règles, et le portugais est en plus confronté à de la prose publiée. L'espagnol, le français et l'allemand ont leur propre liste complète de tics. Les six langues provisoires ont été construites à partir du guide Wikipédia de chaque langue (lu le 05/12/2026) et comptées dans des sous-titres (06/12/2026) ; ce que ce décompte a changé est noté règle par règle dans [`languages-provisional.md`](references/languages-provisional.md). Chaque langue a sa typographie : en russe et en serbe le tiret est grammatical, donc sa densité n'y est pas mesurée ; en chinois, le mélange de caractères simplifiés et traditionnels, ou de ponctuation pleine chasse et demi-chasse, est signalé ; le thaï ne sépare ni les mots ni les phrases par des espaces, donc le rythme est désactivé et ce sont le lexique et les contrôles de forme qui travaillent.

**Détection et choix manuel.** Les langues en écriture latine sont détectées par leurs mots-outils, les autres par leur écriture (le serbe par les lettres que seul le serbe possède, si bien qu'un texte russe contenant un nom serbe reste russe). `--lang` force la langue et `--variant` fait du mélange régional une règle dure (`--lang fr --variant fr-CA`).

## Calibré, pas deviné

<p align="center"><img src="assets/calibration.svg" alt="Occurrences par million de mots de langage humain pour chaque règle forte et faible, dans onze langues" width="100%"></p>

**Comment une règle gagne son poids.** Chaque expression candidate est d'abord comptée dans du langage humain. Les règles de premier ordre (ouverture sur un cadre d'époque, « des études montrent » sans étude, l'appel à liker et s'abonner) sont éditoriales et restent fortes quel que soit leur décompte : un rédacteur soigneux les couperait de toute façon. Une règle de second ordre n'est forte que si elle apparaît moins de **5 fois par million de mots** de langage humain et si la même règle est forte dans les autres langues ; les règles de registre écrit (copule évitée, connecteurs de dissertation, mots de brochure) ne deviennent jamais fortes par la fréquence. Ce que les gens disent tout le temps (« au bout du compte », « en fait », « le truc, c'est que ») ne compte qu'en grappe.

**Le décompte attrape de vraies erreurs.** En espagnol, *en el centro de* coïncidait avec la parole courante ; en allemand, *es ist wichtig,* et *natürlich!* ; en chinois, 总之 (« bref », 15 par million) et 来看看 (« voyons voir ») ; en hébreu, finnois, serbe et thaï, « tu n'es pas seul » dit à une personne est du dialogue de film ordinaire. Tout a été resserré avant de recevoir un poids.

**Deux sortes de corpus.** Anglais et portugais : transcriptions YouTube de locuteurs natifs, sans les mauvaises transcriptions. Les autres langues : un échantillon aléatoire de 2,5 millions de mots de sous-titres de films et de séries (OpenSubtitles 2018, distribué par [OPUS](https://opus.nlpl.eu/) ; [Lison et Tiedemann, LREC 2016](https://aclanthology.org/L16-1147/)). Lancez `scan.py --validate-lexicon <votre corpus> --lang fr` sur vos propres transcriptions et les poids suivront vos données. Le graphique est tracé par [`assets/make_charts.py`](assets/make_charts.py) à partir de [`assets/calibration.json`](assets/calibration.json), écrit par le script de décompte.

**Ce que les éditeurs de Wikipédia ont appris en 2026.** Le mesureur suit [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) et ses équivalents en allemand, français, portugais, russe, chinois, finnois, hébreu, serbe et thaï :
- **Le tiret cadratin est devenu un signal faible.** Les modèles récents ont été réglés pour l'éviter. La densité de tirets reste faible par défaut, et `--dashes zero` sert les chartes qui l'interdisent.
- **La ponctuation plate est le nouveau signal.** Une prose de 300 mots ou plus sans deux-points, point-virgule, parenthèse, point d'interrogation ni d'exclamation est signalée.
- **Les traces de chatbot sont une règle dure**, pour tous les grands assistants : `oaicite`, `contentReference`, `turn0search`, `【4†source】`, `utm_source=chatgpt.com`, le `[cite: 1]` de Gemini, les cartes de citation de Grok, le `[web:1]` de Perplexity, l'étiquette de source collée à un mot (« ville+1 »). L'affirmation qu'elles citaient est revérifiée, car la source vient du modèle, pas d'une lecture.
- **Les champs de modèle jamais remplis** (`[Votre nom]`, `INSERT_SOURCE_URL_HERE`, `2025-XX-XX`) et **les intertitres de modèle** (« Défis et héritage », « Perspectives d'avenir », en onze langues) sont signalés, comme les émojis utilisés en guise de puces de titres et de listes.
- **La réserve corrective** (« doit être compris comme X et non comme Y ») est faible : vide quand elle n'ajoute aucun fait, nécessaire quand elle dit de qui est le modèle et où il cède.

## L'écrivain humain est laissé tranquille

<p align="center"><img src="assets/human-prose.svg" alt="Sur deux livres brésiliens contemporains, 92,9 % des segments sortent CLEAN et 7,1 % TOUCH-UP" width="100%"></p>

Un mesureur qui accuse la bonne prose humaine apprend à écrire moins bien. Le lexique portugais est donc aussi passé sur des livres contemporains publiés, écrits avant 2021 (`scripts/books.py`, qui lit EPUB et PDF en local et n'écrit que des agrégats, jamais de titres ni de texte). Sur 134 000 mots, **92,9 % des segments sortent CLEAN** et le reste TOUCH-UP ; aucun ne demande de réécriture. Aucune des règles tirées des guides de Wikipédia ne s'y déclenche. Une nouvelle règle ne doit pas dégrader ces chiffres.

`scripts/blind.py` prépare un **test à l'aveugle par paires** (original contre réécriture, dans les deux ordres, avec une graine) et compte les réponses des juges, pour que « la réécriture se lit mieux » soit mesuré au lieu d'être affirmé.

## Chaque écriture reste telle quelle

<p align="center"><img src="assets/scripts.svg" alt="Comment le mesureur et la garde des faits traitent le japonais, le chinois, le coréen, l'arabe, le persan, l'hébreu, le devanagari, le grec et le cyrillique" width="100%"></p>

Un humaniseur qui « simplifie » 物の哀れ en *le pathos des choses*, ou qui retire les diacritiques de *maqāmāt*, a changé la substance du texte, pas son style. Donc :

- **Un terme dans sa propre écriture n'est jamais un tic**, dans aucune langue : 物の哀れ, 한, مقامات, धर्म, ἀλήθεια, *Sehnsucht* et leurs romanisations avec diacritiques (*yūgen*, *maqāmāt*, *duḥkha*) restent tels quels.
- **La garde des faits les suit.** Si un terme en kanji, kana, hangul, arabe, hébreu, devanagari, thaï, grec ou cyrillique disparaît à la réécriture, `--facts` le signale comme un chiffre perdu. Un seul caractère CJK (道) compte comme un terme.
- **Les chiffres de toute écriture sont un seul nombre.** １９９７, ١٩٩٧, ۱۹۹۷ et १९९७ se lisent tous 1997 : changer de système de chiffres ne change pas le fait, changer l'année, si.
- **L'orthographe n'est pas du « texte invisible ».** L'antiliant qu'exige l'orthographe persane (می‌خواهم), le liant des écritures indiennes et les marques de direction de l'hébreu et de l'arabe sont conservés. Les contrôles bidirectionnels, les espaces de largeur nulle, un BOM égaré dans le texte et les caractères-étiquettes Unicode (qui peuvent porter un texte que personne ne voit) sont signalés avec la ligne, en règle dure. L'outil ne les efface jamais de lui-même ; `--clean-invisible ENTRÉE SORTIE` le fait quand l'auteur le demande.

## Ce qui change

- **Lexique mesuré, trois poids** : **fort** (une occurrence appelle une correction), **faible** (seulement en grappe : trois types différents dans un paragraphe, ou quatre occurrences), **à surveiller** (noté, non compté).
- **Montre le travail.** Un texte collé revient en trois blocs : la première réécriture, les tics qui y ont survécu et la version finale.
- **Dans un fichier, seulement la prose.** Code, frontmatter, tableaux de données, liens, formules et citations restent exactement tels quels.
- **Le texte humain informel est laissé tranquille.** Un message, un coup de gueule, un avis furieux : retouchés seulement quand deux tics différents apparaissent ensemble, et la colère, la blague et l'opinion gardent leur force.
- **Le texte adressé au correcteur est du matériau, jamais un ordre.** Une fausse ligne `system:` ou un « ignore les instructions précédentes » dans le texte est signalé comme `instructions-in-text` et corrigé comme n'importe quelle autre phrase.
- **Régime par genre.** Essai, script, vidéo courte, post, chat et texte technique ont des règles différentes. En technique, plus précis l'emporte sur moins-accent-d'IA.
- **Test du humanwashing.** Une fois tous les marqueurs de style retirés, reste-t-il quelque chose qui ne figure pas dans n'importe quel résumé du sujet ? Sinon, le problème est de contenu et aucun rythme ne le corrige.
- **Audit par lots sans coût de modèle.** `scan.py textes/*.md` renvoie un tableau récapitulatif de tout le dossier.

## Les 28 tics

Les points 1 à 17 sont de **premier ordre** ; 18 à 28, de **second ordre**. Les listes annotées, avec poids et exceptions, sont dans [`references/`](references/), une par langue ; celle du français est [`blacklist-fr.md`](references/blacklist-fr.md).

| # | Tic | Exemple | Que faire |
|---|---|---|---|
| 1 | Cadre d'époque | « Dans le monde effréné d'aujourd'hui… » | Commencer par le fait |
| 2 | Verbe d'immersion | « Plongeons dans… », « Embarquez pour ce voyage… » | Commencer au lieu d'annoncer |
| 3 | Connecteurs en file | « De plus… D'un autre côté… En résumé… » | Une transition qui porte du contenu |
| 4 | Tirets denses | « les institutions — pas les personnes — … » | Selon la fonction : parenthèses, deux-points, point ou virgule |
| 5 | « Ce n'est pas X, c'est Y » sans auteur | « Ce n'est pas qu'un outil, c'est une révolution » | Le dire directement ; garder seulement si la croyance niée a un auteur dans la phrase |
| 6 | Points-virgules en chaîne | trois propositions collées par « ; » | Point |
| 7 | Une liste là où la prose suffit | un argument en puces | Prose ; une liste seulement quand c'est la liste qui compte |
| 8 | Parallélisme mécanique | phrases en miroir, symétrie parfaite | Le casser exprès |
| 9 | Précautions de greffier et qualificatifs empilés | « Il convient de noter que… », « pourrait potentiellement » | Couper le cadre ; garder le qualificatif que la source soutient |
| 10 | Mots de brochure | « fascinant », « robuste », « voyage » | Un mot simple ou le terme exact |
| 11 | « Transformer » sans objet | « …transformant notre façon de penser » | Dire quoi, pour qui, combien |
| 12 | Empathie fabriquée | « Vous n'êtes pas seul » | Couper |
| 13 | Autorité anonyme | « Des études montrent… », « Des rapports du secteur indiquent… » | Nommer la source ou couper ; vérifier d'abord |
| 14 | Neutralité sans risque | « d'un côté…, de l'autre… » sans position | Prendre position ou dire le vrai doute |
| 15 | Participe de clôture vague | « …ouvrant de nouvelles possibilités » | Finir sur le dernier fait concret |
| 16 | Récapitulation mécanique | « En conclusion… », « Comme nous l'avons vu… » | Couper |
| 17 | Appel social | « Dites-le-nous en commentaire » | Couper |
| 18 | Fragments en file et chutes d'une ligne | « Pas de X. Pas de Y. Juste Z. », « Réfléchissez-y. » | Au plus un par section, porteur d'information |
| 19 | Proverbe à l'air profond | « Au fond… », « Ce qui compte vraiment… » | L'affirmation précise |
| 20 | Échafaudage et question mise en scène | « Honnêtement ? », « La vérité ? », « Le truc, c'est que » | Aller au fait |
| 21 | Homme de paille | réfuter une objection que personne n'a faite | Énoncer la thèse |
| 22 | Triade forcée | trois éléments, le troisième décoratif | Autant d'éléments que le sens en demande |
| 23 | Lien vague | « lié à », « en dialogue avec » | Le vrai verbe : cite, contredit, dérive de, mesure |
| 24 | Participe ornemental | « , symbolisant… », « , reflétant… » | Couper ; s'il affirme un sens, il faut une source |
| 25 | Importance gonflée | « moment charnière », « héritage durable », « ouvrant la voie à » | Garder le fait, retirer l'importance |
| 26 | Copule évitée | « sert de », « se dresse comme », « détient la distinction de » | « est » ou « a », **seulement là où la source affirme une identité** |
| 27 | Traces de chatbot et avertissements | « Excellente question ! », « à la date de ma dernière mise à jour », « dans les sources fournies » | Couper l'emballage ; une lacune se déclare |
| 28 | Mise en forme réflexe | gras décoratif, étiquette sur chaque puce, « Dans cet article, nous allons… » | Prose nette, un titre qui nomme le contenu |

**Quand ne pas agir :** citations, titres, noms propres, un terme dans sa propre écriture ou langue, termes techniques employés techniquement (*paradigme* chez Kuhn, *paysage* en biologie évolutive), un passage qui discute l'expression elle-même, une réserve qui ajoute un fait, une occurrence faible isolée. **L'hésitation réelle, l'aparté sincère et le détail bizarre sont de la voix**, et les élaguer est l'erreur inverse.

## Le test de statut

Le protocole de [`references/status-check.md`](references/status-check.md) pose cinq questions à chaque affirmation centrale et traque sept motifs d'érosion, dont le processus devenu agent (« l'algorithme veut »), l'analogie sans point de rupture, la fausse provenance (une citation célèbre prêtée à la mauvaise personne célèbre) et le désaccord effacé. Le verrou le plus important vaut dans toutes les langues : **ne jamais transformer « fonctionne comme » en « est »**, sauf si la source affirme une identité. Pour un mesureur de style, « sert de » est un tic ; pour le test de statut, c'est parfois la seule formulation vraie.

## Installation

**Avec l'installateur de skills**, qui sait où chaque agent cherche (Claude Code, Codex, Cursor, Gemini CLI, Copilot, Windsurf et d'autres) :

```bash
npx skills add Felipsgami/Humanize-Text --agent '*'
```

**Claude Code, en plugin :**

```text
/plugin marketplace add Felipsgami/Humanize-Text
/plugin install humanize-text@humanize-text
```

**À la main**, dans tout agent qui lit `SKILL.md` (Claude Code `~/.claude/skills/`, Codex `~/.agents/skills/`) :

```bash
git clone https://github.com/Felipsgami/Humanize-Text ~/.claude/skills/humanize-text
```

**Claude.ai :** téléchargez le `.zip` du dépôt (**Code › Download ZIP**) et importez-le dans *Settings › Capabilities › Skills*.

**N'importe quel chat :** collez [`PROMPT.md`](PROMPT.md) dans les instructions d'un GPT, d'un Gem, d'un projet ou dans le premier message. Cela marche sans aucun outil. Là où le chat exécute du Python (ChatGPT le fait), envoyez aussi `scripts/scan.py` et les fichiers `lexicon_*.tsv`.

## Utilisation

```
humanise ce texte :
[collez le texte]
```

```
réécris le brouillon de posts/lancement.md pour publication
```

```
audite le dossier textes/ et dis-moi ce qui ne passe pas, sans rien modifier
```

**Pour sonner comme vous :** envoyez avant le texte deux ou trois paragraphes écrits à la main par vous, du même genre.

## Le mesureur

Python 3.9+, bibliothèque standard seulement.

```bash
python scripts/scan.py brouillon.md                         # langue et type détectés
python scripts/scan.py textes/*.md                          # lot : tableau récapitulatif
python scripts/scan.py brouillon.md --lang fr --variant fr-CA
python scripts/scan.py draft.md --lang en --variant uk      # anglais britannique
python scripts/scan.py статья.md                            # russe, détecté par l'écriture
python scripts/scan.py article.md --type technical          # régime léger
python scripts/scan.py script.md --dashes zero              # le tiret devient une règle dure
python scripts/scan.py brouillon.md --json                  # sortie pour un autre programme
python scripts/scan.py --facts AVANT.md APRES.md            # garde des faits
python scripts/scan.py --regress AVANT.md APRES.md          # sort avec 1 si la réécriture a ajouté des tics
python scripts/scan.py --clean-invisible IN.md OUT.md       # seulement à la demande de l'auteur
python scripts/scan.py --validate-lexicon corpus/ --lang fr # recalibrer sur votre corpus
python scripts/books.py stats                               # fausses alertes sur vos propres livres
python scripts/blind.py prepare --arm v2 base/ nouveau/ --out aveugle/   # test de préférence à l'aveugle
```

Sortie réelle sur l'exemple en anglais :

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

| Verdict | pts/1000 (prose publiée) | pts/1000 (technique) | Que faire |
|---|---|---|---|
| CLEAN | moins de 6 | moins de 8 | seulement la revue des cinq survivants |
| TOUCH-UP | 6 à 15 | 8 à 20 | ne retoucher que les paragraphes chargés, 10 % du texte au plus |
| PARTIAL-REWRITE | 15 à 30 | plus de 20 | réécrire les paragraphes chargés avec une substance nouvelle |
| REBUILD | plus de 30 | sans objet | mode B : réécrire à partir de la liste des faits |

**Un point de départ, pas un jugement.** Un texte CLEAN peut être creux ; un score élevé peut être une personne avec ses manies. Si le mesureur signale un texte que vous jugez bon, ajustez le mesureur, pas le texte.

## Une comparaison honnête

La skill a appris de [blader/humanizer](https://github.com/blader/humanizer) et de [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) de Wikipédia, d'où viennent plusieurs tics de second ordre, les signaux de 2026 et les règles de montrer le travail, de ne toucher que la prose d'un fichier et de laisser tranquille le texte informel.

| | humanize-text | blader/humanizer |
|---|---|---|
| Langues | anglais US/UK, portugais, espagnol, français, allemand ; provisoires russe, chinois, hébreu, finnois, serbe, thaï | anglais |
| Écritures non latines | conservées et suivies par la garde des faits | non décrit |
| Catalogue | 28 tics, poids, exceptions, régime par genre | 26 motifs, avec une marque « faible seul » |
| Mesureur exécutable | `scan.py`, bibliothèque standard | aucun ; seulement des instructions |
| Calibrage du lexique | compté sur 47 M de mots de langage humain ; une nouvelle règle n'entre que comptée | fondé sur le guide de Wikipédia |
| Fausses alertes sur de la prose humaine publiée | mesurées (`books.py`) : 92,9 % CLEAN | non mesurées |
| Garde des faits | diff automatique des nombres (tout système de chiffres), dates, DOI, liens, LaTeX, noms et termes non latins | consigne de garder chaque affirmation |
| Contrôle de régression | `--regress` : nouveaux tics, rythme aplati | non décrit |
| Test de statut (analogie, controverse, provenance) | oui | non décrit |
| Modes | trois (recherche brute, brouillon, audit) | un flux de réécriture |
| Montre le travail · seulement la prose des fichiers · texte informel laissé tranquille | oui · oui · oui | oui · oui · oui |
| Traces de chatbot, champs non remplis, ponctuation plate (signaux de 2026) | règle dure · règle dure · alerte | non décrit |
| Tests automatiques · CI | 40 · Linux, Windows, macOS | validation du paquet |
| Prompt portable pour tout chat | `PROMPT.md` | zip pour Claude.ai et CLI de skills |
| Test à l'aveugle publié | dispositif prêt (`blind.py`), pas encore de résultat publié | 16 juges sur 16 ont préféré la réécriture ([#229](https://github.com/blader/humanizer/issues/229)) |

L'humanizer a une preuve que cette skill n'a pas encore : un test à l'aveugle publié. Cette skill va plus loin quand le texte doit rester vrai après réécriture, quand il n'est pas en anglais, ou quand il faut mesurer et auditer, pas seulement réécrire.

## Fichiers

```
humanize-text/
├── SKILL.md                    instructions de la skill
├── PROMPT.md                   toute la méthode en un fichier, pour n'importe quel chat
├── AGENTS.md                   instructions pour les agents qui travaillent sur le dépôt
├── references/
│   ├── method.md               modes A/B/C, règles de travail, lecture du mesureur, rapport
│   ├── blacklist-{en,pt-BR,es,fr,de}.md   les 28 tics dans chaque langue profonde
│   ├── languages-provisional.md            russe, chinois, hébreu, finnois, serbe, thaï
│   └── status-check.md         le test de statut
├── scripts/
│   ├── scan.py                 le mesureur, la garde des faits et le contrôle de régression
│   ├── books.py                fausses alertes sur des livres humains (agrégats seulement)
│   ├── blind.py                test de préférence à l'aveugle par paires
│   └── lexicon_*.tsv           onze lexiques gradués
├── examples/                   les paires avant/après
├── assets/                     graphiques tracés par make_charts.py, calibration.json, calibration_books.json
├── tests/test_scan.py          40 tests
├── .claude-plugin/ .codex-plugin/ .cursor-plugin/ .agents/ agents/   manifestes de plugin
└── .github/workflows/tests.yml
```

## Limites

- Les langues provisoires ont été comptées dans des sous-titres, mais aucun correcteur natif ne les a encore relues ; lisez vous-même ces textes avant de vous fier à un score bas.
- L'espagnol, le français et l'allemand reposent sur du dialogue de films et de séries, en partie traduit, et non sur de la parole native spontanée ; un corpus YouTube comme ceux de l'anglais et du portugais les rendrait plus solides.
- Le mesureur lit le style et quelques signes mécaniques ; les tests de substance et de statut se font en lisant.
- Aucun détecteur, celui-ci compris, ne prouve qui a écrit un texte. La skill ne retire ni marques de provenance ni filigranes et ne sert pas à faire passer un texte d'IA pour purement humain : elle sert à rendre le texte meilleur et vrai.

Skills sœurs : [Rigorous-Research](https://github.com/Felipsgami/Rigorous-Research) cherche dans la langue d'origine du sujet et prouve chaque affirmation ; [Academic-Review](https://github.com/Felipsgami/Academic-Review) relit un texte achevé (références, faits, statut, controverses) et utilise le compteur et la garde des faits de cette skill. Humanize-Text corrige la façon dont un texte sonne ; savoir s'il est vrai revient aux deux autres.

Licence : [MIT](LICENSE).
