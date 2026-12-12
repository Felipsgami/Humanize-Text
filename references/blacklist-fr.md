# Liste noire et règles de voix · français (France et Québec)

La partie qui dépend de la langue. Le déroulé est dans `method.md` ; le test de vérité (statut), dans `status-check.md`.

**Calibration : comptée sur du dialogue de films et de séries** (2,5 millions de mots, OpenSubtitles 2018, OPUS ; une règle de second ordre n'est `strong` que sous 5 occurrences par million ; les sous-titres sont en partie des traductions humaines). Sources : la page d'aide de Wikipédia en français *Identifier l'usage d'une IA générative* (sections de 1 à 3 paragraphes, gras, listes à puces, tirets cadratins, titres en forme de question, section finale « Conclusion » ou « Héritage », langue de bois, sur-attribution), la page anglaise adaptée au français, et la règle éditoriale. Pour recalibrer sur votre propre corpus de parole : `scan.py --validate-lexicon <dossier> --lang fr`.

## Les 28 items

**Ouvertures**
1. **Cadre d'époque :** « Dans un monde en constante évolution », « À l'ère du numérique », « Depuis la nuit des temps ». Commencez par le fait.
2. **Verbe d'immersion :** « Plongeons au cœur de », « Explorons ensemble », « Partons à la découverte ».

**Structure et transition**
3. **Connecteurs en série :** « De plus », « En outre », « Par ailleurs », « En somme ».
4. **Tiret cadratin en excès :** la page de Wikipédia le cite. Le dialogue en a l'usage légitime ; l'indice, c'est la densité dans la prose explicative.
5. **« Ce n'est pas X, c'est Y »** (« Il ne s'agit pas seulement de X, mais de Y », « Non seulement…, mais aussi… ») : admis seulement si la croyance niée a un auteur nommé.
6. **Point-virgule enchaîné** là où il fallait un point.
7. **Liste à puces à la place de la prose.**
8. **Parallélisme mécanique.**

**Ton et contenu**
9. **Précaution de fonctionnaire :** « Il est important de noter », « Il convient de souligner », « Force est de constater » ; et les **réserves empilées** (« pourrait éventuellement »). La réserve qui apporte un fait reste.
10. **Mot de brochure et langue de bois :** « fascinant », « incontournable », « écosystème », « riche patrimoine », « un enjeu majeur », « à la croisée des chemins ».
11. **« Transformer » sans objet.**
12. **Empathie fabriquée :** « Vous n'êtes pas seul ».
13. **Autorité anonyme :** « De nombreuses études montrent », « Les experts s'accordent ». Nommez la source, après vérification.
14. **Neutralité sans risque.**

**Clôtures**
15. **Gérondif de clôture vague :** « …ouvrant la voie à », « …façonnant l'avenir ».
16. **Récapitulation :** « En conclusion », « Comme nous l'avons vu ».
17. **Appel des réseaux :** « Dites-le-moi en commentaire », « Abonnez-vous ».

**Second ordre**
18. **Fragments en file et chute en une ligne :** « Pensez-y. », « Et ça change tout. »
19. **Proverbe profond :** « Au cœur de », « Ce qui compte vraiment », « En fin de compte ».
20. **Échafaudage et question mise en scène :** « Voici ce qu'il faut savoir », « La vérité ? », « Le piège ? ».
21. **Homme de paille.**
22. **Triade forcée.**
23. **Lien vague :** « lié à », « la relation entre », « résonne avec ». Dites lequel.
24. **Participe interprétatif :** « , symbolisant… », « , témoignant de… ». S'il affirme un sens, il faut une source.
25. **Importance gonflée :** « moment charnière », « héritage durable » ; la page de Wikipédia signale la section finale « Héritage ».
26. **Copule évitée :** « sert de », « s'impose comme », « constitue ». « Fonctionne comme » est un marqueur de statut et reste.
27. **Résidu de chatbot :** « Excellente question ! », « J'espère que cela vous aide », « En tant que modèle de langage ».
28. **Mise en forme réflexe :** gras décoratif, « **''mot''** » (signalé par Wikipédia), titres en question, majuscules superflues dans les titres, texte qui parle de lui-même.

**Motif de 2026 :** la réserve corrective vide, « doit être compris comme X et non comme Y », « les informations disponibles ne permettent pas ». Poids faible : si elle apporte un fait, elle reste.

## Quand ne pas agir
Citation, titre, nom propre, terme dans son écriture ou sa langue d'origine (物の哀れ, مقامات, धर्म) ou sa romanisation avec diacritiques, terme technique au sens technique, passage qui discute l'expression, réserve qui apporte un fait, occurrence faible isolée. **L'hésitation réelle, l'aparté sincère et le détail étrange sont de la voix.**

## Variantes et typographie
`--variant fr-FR` ou `--variant fr-CA` signale les marques lexicales de l'autre côté (week-end/fin de semaine, e-mail/courriel, faire du shopping/magasiner). Guillemets français « … », espaces insécables avant ; : ! ? en France. L'apostrophe typographique mêlée à l'apostrophe droite dans un même texte est un indice que la page de Wikipédia cite.

## Test du humanwashing
Une fois effacées toutes les marques de style, reste-t-il quelque chose qui ne figure dans aucun résumé du sujet ? Sinon, le problème est le contenu.
