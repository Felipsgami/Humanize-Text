# Lista negra y reglas de voz · español (España y América Latina)

La parte que depende del idioma. El flujo está en `method.md`; la prueba de verdad (estatuto), en `status-check.md`.

**Calibración: contada en diálogo de cine y televisión.** La Wikipedia en español no tiene una guía propia sobre escritura con IA. Esta lista adapta al español la guía en inglés (*Signs of AI writing*) y la regla editorial. El léxico (`scripts/lexicon_es.tsv`) se contó en 2,5 millones de palabras de subtítulos (OpenSubtitles 2018, OPUS): una regla de segundo orden es `strong` solo por debajo de 5 apariciones por millón. Los subtítulos son en parte traducción humana; con su propio corpus de habla, `scan.py --validate-lexicon <carpeta> --lang es` da el peso medido en sus datos.

## Los 28 ítems

**Aperturas**
1. **Marco de época:** «En un mundo cada vez más…», «En la era digital», «Desde tiempos inmemoriales». Empiece por el hecho.
2. **Verbo de inmersión:** «Vamos a sumergirnos», «Adentrémonos en», «Embárcate en este viaje». Anunciar en vez de empezar.

**Estructura y transición**
3. **Conectores en serie:** «Además», «Asimismo», «Por otro lado», «En definitiva» encadenados por reflejo.
4. **Raya en exceso:** en español la raya es legítima en incisos y diálogos; el indicio es la densidad. Sustituya por función: inciso largo → paréntesis; revelación → dos puntos; pausa → punto.
5. **«No es X, es Y»** («No solo X, sino Y», «Más que X, es Y»): permitido solo si la creencia negada tiene dueño en la frase.
6. **Punto y coma encadenando** lo que pedía punto.
7. **Lista donde cabía prosa.**
8. **Paralelismo mecánico** y simetría perfecta.

**Tono y contenido**
9. **Muletilla de funcionario:** «Es importante destacar», «Cabe señalar», «Huelga decir»; y **calificadores apilados**: «podría eventualmente», «quizá pueda». La salvedad que aporta un dato se queda.
10. **Palabra de folleto:** «fascinante», «revolucionario», «robusto», «viaje», «ecosistema», «tapiz», «sinfonía de».
11. **«Transformar» sin objeto:** «…transformando la forma en que pensamos».
12. **Empatía fabricada:** «No estás solo», «Está bien sentir…».
13. **Autoridad anónima:** «Los estudios muestran», «Los expertos coinciden». Nombre la fuente o córtela; antes, verifique.
14. **Neutralidad sin riesgo:** «por un lado…, por otro…» sin postura.

**Cierres**
15. **Gerundio de cierre vago:** «…allanando el camino», «…abriendo nuevas posibilidades».
16. **Recapitulación:** «En conclusión», «Como hemos visto», «En definitiva».
17. **Llamada de redes:** «Déjalo en los comentarios», «Suscríbete».

**Segundo orden**
18. **Fragmentos en fila y cierre de una línea:** «Sin X. Sin Y. Solo Z.», «Piénsalo.», «Y eso lo cambia todo.»
19. **Proverbio profundo:** «En el corazón de…», «Lo que realmente importa…».
20. **Andamio y pregunta escenificada:** «Esto es lo que necesitas saber», «¿La verdad?», «¿El truco?».
21. **Hombre de paja:** refutar lo que nadie dijo.
22. **Tríada forzada.**
23. **Conexión vaga:** «vinculado a», «la relación entre», «en diálogo con». Diga cuál: cita, contradice, deriva de, mide.
24. **Gerundio de adorno:** «, simbolizando…», «, reflejando…». Si afirma sentido, necesita fuente.
25. **Significancia inflada:** «momento crucial», «legado duradero», «punto de inflexión».
26. **Cópula evitada:** «sirve como», «se erige como», «constituye». Cambie a «es» solo si la fuente afirma identidad; «funciona como» es marcador de estatuto y se queda.
27. **Residuo de chatbot y límite de conocimiento:** «¡Excelente pregunta!», «Espero que te ayude», «Hasta mi última actualización».
28. **Formato por reflejo:** negrita decorativa, listas con rótulo en negrita, títulos repetidos, texto que habla de sí mismo («En este artículo veremos…»).

**Patrón de 2026 (guía de Wikipedia en inglés):** la salvedad correctiva vacía, «debe entenderse como X y no como Y», «la información disponible no permite afirmar». Peso débil: si trae un dato (de quién es el modelo, de qué año, dónde falla), es contenido.

## Cuándo no actuar
Cita, título, nombre propio, término en su escritura o lengua original (物の哀れ, مقامات, धर्म) o su romanización con diacríticos, término técnico en su sentido técnico, pasaje que discute la expresión, salvedad que aporta un dato, una sola aparición débil. **La duda real, el inciso genuino y el detalle raro son voz.**

## Variantes
`--variant es-ES` o `--variant es-419` señala marcas léxicas del otro lado (ordenador/computadora, móvil/celular, zumo/jugo, gafas/lentes, vosotros). Mezclar las dos en un mismo texto es indicio de texto cosido. Signos de apertura «¿» y «¡» siempre.

## Prueba de humanwashing
Borradas todas las marcas de estilo, ¿queda algo que no esté en cualquier resumen del tema? Si no, el problema es de contenido.
