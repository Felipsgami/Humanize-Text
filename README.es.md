<p align="center"><img src="assets/banner.svg" alt="humanize-text: quita el sonido de IA de un texto sin cambiar lo que dice, y sin dejar pasar lo que dice mal" width="100%"></p>

<p align="center">
<a href="README.md">English</a> · <a href="README.pt-BR.md">Português</a> · <strong>Español</strong> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a>
</p>

<p align="center">
<a href="https://github.com/Felipsgami/Humanize-Text/actions/workflows/tests.yml"><img src="https://github.com/Felipsgami/Humanize-Text/actions/workflows/tests.yml/badge.svg" alt="pruebas"></a>
<img src="https://img.shields.io/badge/l%C3%A9xico-47%2C1%20M%20de%20palabras-2E5A55" alt="calibrado en 47,1 millones de palabras">
<img src="https://img.shields.io/badge/idiomas-11-C42021" alt="once idiomas">
<img src="https://img.shields.io/badge/pruebas-40-2E5A55" alt="40 pruebas">
<img src="https://img.shields.io/badge/dependencias-ninguna-A8842F" alt="sin dependencias">
<img src="https://img.shields.io/badge/python-3.9%2B%20%C2%B7%20stdlib-blue" alt="python 3.9+">
<img src="https://img.shields.io/badge/licencia-MIT-blue" alt="MIT">
</p>

<p align="center"><b>Una skill para agentes que quita el sonido de IA de un texto, sin cambiar lo que dice<br>y sin dejar pasar lo que dice mal.</b></p>

La mayoría de los "humanizadores" son una lista de palabras prohibidas y un prompt que ordena *reescribir*. La prosa queda más lisa y todos los errores del modelo siguen ahí, a veces mejor redactados. Esta skill hace el camino inverso: **mide** los tics con un léxico contado en 47 millones de palabras de lenguaje humano real, **reconstruye** el texto a partir de su lista de hechos en lugar de pulir frase por frase, **vigila** cada cifra, nombre, fecha, enlace y fórmula durante la reescritura y **prueba el estatuto** de cada afirmación, para que una analogía no salga como definición ni una disputa salga como consenso.

Funciona en cualquier agente que lea el formato abierto [Agent Skills](https://agentskills.io/) (Claude Code, Codex, Cursor, Gemini CLI, Hermes, OpenClaw y otros) y, pegando un solo archivo ([`PROMPT.md`](PROMPT.md)), en cualquier chat: ChatGPT, Gemini, DeepSeek, Kimi, Qwen, Mistral, Grok, Copilot.

## En resumen

| | |
|---|---|
| **Idiomas** | inglés (EE. UU./Reino Unido), portugués (Brasil), español (España/América Latina), francés (Francia/Quebec), alemán (Alemania/Suiza); provisionales: ruso, chino (simplificado y tradicional), hebreo, finés, serbio (latino y cirílico) y tailandés |
| **Calibración** | 47,1 millones de palabras: 24,6 millones de habla de YouTube en inglés y portugués, 2,5 millones de diálogo de cine y televisión en cada uno de los otros nueve idiomas, y dos libros contemporáneos para medir falsas alarmas |
| **El medidor** | `scripts/scan.py`, un archivo, solo la biblioteca estándar de Python: léxico, ritmo, estructura y reglas duras → puntos por cada mil palabras y un veredicto |
| **Las guardas** | `--facts` (qué entró y qué salió), `--regress` (¿la reescritura añadió tics?), la prueba de estatuto (analogía, disputa, procedencia) |
| **De dónde vienen las reglas** | 28 tics en dos órdenes, contrastados con la guía de Wikipedia sobre escritura de IA en los diez idiomas que tienen una |
| **Pruebas** | 40 pruebas automáticas, CI en Linux, Windows y macOS con Python 3.9, 3.12 y 3.13 |

## Contenido

[Antes y después](#antes-y-después) · [Cómo funciona](#cómo-funciona) · [El español en esta skill](#el-español-en-esta-skill) · [Once idiomas](#once-idiomas) · [Calibrado, no adivinado](#calibrado-no-adivinado) · [Al escritor humano se le deja en paz](#al-escritor-humano-se-le-deja-en-paz) · [Toda escritura queda como se escribió](#toda-escritura-queda-como-se-escribió) · [Los 28 tics](#los-28-tics) · [La prueba de estatuto](#la-prueba-de-estatuto) · [Instalación](#instalación) · [Uso](#uso) · [El medidor](#el-medidor) · [Comparación](#una-comparación-honesta) · [Archivos](#archivos) · [Límites](#límites)

## Antes y después

**Antes** (un párrafo típico de IA, en inglés, [`examples/en_before.md`](examples/en_before.md)):

> In today's fast-paced world, dopamine has become a buzzword — and for good reason. Dopamine is the brain's pleasure molecule, the chemical that makes us feel good when we eat, scroll or fall in love. It's not just a neurotransmitter; it's the engine of modern addiction.
>
> Studies show that every notification triggers a dopamine hit, rewiring our brains and fueling an endless cycle of craving. At its core, the lesson is simple: less stimulation, more happiness. Let that sink in.

**Después** ([`examples/en_after.md`](examples/en_after.md)):

> "The pleasure molecule" is the popular name for dopamine, and the lab work disagrees with it. In 1997 Wolfram Schultz, Peter Dayan and Read Montague showed in *Science* that dopamine neurons in monkeys stop firing for a reward the animal has learned to expect, fire for one that arrives unannounced, and dip when an expected one fails to come. The signal tracks surprise, not enjoyment.
>
> Kent Berridge and Terry Robinson went further in 1998, reviewing rats whose dopamine had been almost entirely destroyed. They stopped eating on their own, yet still made the facial reactions of liking when sugar was placed in their mouths. Wanting and liking came apart. Whether a phone notification runs on the same circuit is a separate claim, and neither study measures it.

<p align="center"><img src="assets/before-after.svg" alt="Puntuación antes y después: inglés de 202,5 a 0, portugués de 152,9 a 0" width="100%"></p>

La puntuación muestra la mitad del trabajo. La otra mitad no aparece en ningún recuento:

- **"La dopamina es la molécula del placer"** es un error de estatuto: un apodo popular presentado como definición. Un humanizador que conserva cada afirmación del original mantiene esa frase, mejor escrita. Aquí se rebajó a lo que es (un apodo) y se contrastó con lo que midieron los estudios.
- **"Los estudios muestran"** fue a verificación, no a la tijera. Se convirtió en dos estudios con autor, año y revista, comprobados por DOI ([10.1126/science.275.5306.1593](https://doi.org/10.1126/science.275.5306.1593); [10.1016/S0165-0173(98)00019-8](https://doi.org/10.1016/S0165-0173(98)00019-8)).
- **La guarda de hechos registró** lo que entró (1997, 1998, los cinco autores, *Science*), para que cada dato tenga un origen declarado.
- **"Let that sink in"** se le escapó al léxico en la versión 1.0. En la 1.1 se contó en habla humana (1,45 por millón de palabras, tan rara que es fuerte) y empezó a marcarse. Toda regla nueva sigue ese camino: primero contar, después pesar.

El par en portugués también está en [`examples/`](examples/): 152,9 puntos por mil y cuatro tics fuertes antes, 0,0 después.

## Cómo funciona

<p align="center"><img src="assets/meter.svg" alt="Lo que lee scan.py: detección del idioma, luego léxico, ritmo, estructura y reglas duras, luego un veredicto; alrededor, la guarda de hechos y la comprobación de regresión" width="100%"></p>

1. **Medir.** El medidor detecta el idioma por la escritura y las palabras funcionales, oculta lo que no es prosa del autor (citas, código, títulos, cursivas, tablas) y lee cuatro capas: el **léxico** graduado, el **ritmo** de las frases, la **estructura** (densidad de rayas, puntuación plana, tríadas, títulos de plantilla, emojis como viñeta) y las **reglas duras**, que no necesitan recuento (restos de chatbot como `oaicite` o `turn0search`, campos de plantilla sin rellenar como `[Tu nombre]`, caracteres invisibles, texto dirigido al editor).
2. **Diagnosticar, párrafo por párrafo.** El veredicto (CLEAN, TOUCH-UP, PARTIAL REWRITE, REBUILD) decide cuánto tocar. Un texto limpio solo pasa la revisión de los cinco supervivientes; una reconstrucción empieza por la lista de hechos.
3. **Reconstruir a partir de los hechos.** En el modo B el texto se reescribe a partir de lo que afirma, no se pule frase por frase. Una muestra de voz del autor manda en la forma, hasta en la puntuación; en los hechos, nunca.
4. **Vigilar.** `scan.py --facts ANTES DESPUÉS` lista cada cifra (en cualquier sistema de dígitos), fecha, DOI, enlace, fórmula, nombre propio y término en escritura no latina que entró o salió. `scan.py --regress ANTES DESPUÉS` suspende la reescritura que añadió un tic fuerte o aplanó el ritmo en un patrón nuevo (el fallo que las pruebas a ciegas encontraron en otros humanizadores: se van las palabras de IA y llegan el compás uniforme y los cierres de aforismo).
5. **Probar el estatuto.** Cinco preguntas para cada afirmación central: ¿ser o proceso? ¿Hay una metáfora trabajando a escondidas? ¿Dónde está escrito esto? ¿Quién discrepa? ¿De dónde salió esta frase? Ningún texto se cierra solo con la prueba de voz.

**Tres modos.** **A**, material en bruto de otra IA que servirá de fuente (auditar antes de pulir, nunca embellecer una investigación). **B**, un borrador para publicar (reconstruir desde los hechos). **C**, auditoría de textos existentes (diagnóstico con el pasaje citado, cambios solo con aprobación).

## El español en esta skill

| | |
|---|---|
| Lista de tics | [`references/blacklist-es.md`](references/blacklist-es.md): los mismos 28 tics, en el mismo orden, con ejemplos en español, excepciones y tipografía (¿…?, ¡…!, comillas «…») |
| Léxico | 24 reglas (16 fuertes, 8 débiles): marco de época, "no es X, es Y" sin dueño, autoridad anónima, recapitulación, gerundio de cierre, palabras de folleto, salvedad correctiva vacía |
| Calibración | contada en **2,5 millones de palabras de diálogo de cine y televisión** (OpenSubtitles 2018, OPUS; muestra aleatoria). Muchos subtítulos son traducción humana y condensan el habla: es diálogo de película, no conversación nativa espontánea. La cuenta detectó *en el centro de* (sentido literal) y la regla se estrechó |
| Variante regional | es-ES frente a es-419: *ordenador*/*computadora*, *vosotros*, *zumo*/*jugo*, *gafas*/*lentes*, *coger el autobús*/*manejar*. Con `--variant es-419`, la mezcla se vuelve regla dura |

La Wikipedia en español no tiene una guía propia sobre escritura de IA; las reglas del español se contrastaron con las de los otros nueve idiomas. Para calibrar con sus propios datos: `python scripts/scan.py --validate-lexicon corpus/ --lang es`.

## Once idiomas

<p align="center"><img src="assets/languages.svg" alt="Reglas de cada léxico por peso y tamaño del corpus humano en que se contó cada idioma" width="100%"></p>

| Idioma | Reglas del léxico | Contado en | Variante regional | Lista de tics |
|---|---|---|---|---|
| **Inglés** | 51 (24 fuertes, 26 débiles, 1 a vigilar) | habla de YouTube: 11,0 M de palabras, 32 canales | ortografía US / UK (*realize*/*realise*, *color*/*colour*) y mezcla | [`blacklist-en.md`](references/blacklist-en.md) |
| **Portugués** (Brasil) | 48 (24 fuertes, 23 débiles, 1 a vigilar) | habla de YouTube: 13,6 M de palabras, 72 canales; dos libros contemporáneos (134 mil palabras) para falsas alarmas | | [`blacklist-pt-BR.md`](references/blacklist-pt-BR.md) |
| **Español** | 24 (16 fuertes, 8 débiles) | diálogo de cine y televisión: 2,5 M de palabras | es-ES / es-419 | [`blacklist-es.md`](references/blacklist-es.md) |
| **Francés** | 25 (16 fuertes, 9 débiles) | diálogo de cine y televisión: 2,5 M de palabras | fr-FR / fr-CA (*e-mail*/*courriel*) | [`blacklist-fr.md`](references/blacklist-fr.md) |
| **Alemán** | 25 (18 fuertes, 7 débiles) | diálogo de cine y televisión: 2,5 M de palabras | de-DE / de-CH (*ß* frente a *Strasse*) | [`blacklist-de.md`](references/blacklist-de.md) |
| **Ruso, chino, hebreo, finés, serbio, tailandés** (provisionales) | 15 a 21 cada uno; segundo orden fuerte solo por debajo de 5 por millón | subtítulos: 2,5 M de palabras cada uno; sin revisión de un editor nativo | chino: mezcla simplificado/tradicional; serbio: latino y cirílico | [`languages-provisional.md`](references/languages-provisional.md) |

**El inglés y el portugués son los idiomas profundos**: más datos, más reglas, y el portugués además se contrasta con prosa publicada. El español, el francés y el alemán tienen su propia lista completa de tics. Los seis provisionales se construyeron a partir de la guía de Wikipedia de cada idioma (leída el 05/12/2026) y se contaron en subtítulos (06/12/2026); lo que cambió el recuento está anotado regla por regla en [`languages-provisional.md`](references/languages-provisional.md). Cada idioma tiene su tipografía: en ruso y serbio la raya es gramática, así que no se mide su densidad; en chino se marca la mezcla de caracteres simplificados y tradicionales o de puntuación de ancho completo y medio; el tailandés no separa palabras ni frases con espacios, así que el ritmo queda desactivado y trabajan el léxico y las comprobaciones de forma.

**Detección y elección manual.** Los idiomas de escritura latina se detectan por las palabras funcionales; los demás, por la escritura (el serbio, por las letras que solo tiene el serbio, de modo que un texto ruso con un nombre serbio sigue siendo ruso). `--lang` fuerza el idioma y `--variant` convierte la mezcla regional en regla dura (`--lang es --variant es-419`).

## Calibrado, no adivinado

<p align="center"><img src="assets/calibration.svg" alt="Apariciones por millón de palabras de lenguaje humano para cada regla fuerte y débil, en once idiomas" width="100%"></p>

**Cómo se gana el peso una regla.** Cada expresión candidata se cuenta primero en lenguaje humano. Las reglas de primer orden (apertura con marco de época, "los estudios muestran" sin estudio, la llamada a dar like y suscribirse) son editoriales y siguen siendo fuertes sea cual sea su recuento: un escritor cuidadoso las cortaría igual. Una regla de segundo orden solo es fuerte cuando aparece menos de **5 veces por millón de palabras** de lenguaje humano y la misma regla es fuerte en los otros idiomas; las reglas de registro escrito (cópula evitada, conectores de redacción, palabras de folleto) nunca se vuelven fuertes por frecuencia. Lo que la gente dice todo el rato ("al final del día", "o sea", "la cosa es") solo cuenta en grupo.

**El recuento detecta errores reales.** En español, *en el centro de* coincidía con el habla común; en alemán, *es ist wichtig,* y *natürlich!*; en chino, 总之 ("en fin", 15 por millón) y 来看看 ("a ver"); en hebreo, finés, serbio y tailandés, "no estás solo" dicho a una persona es diálogo de película corriente. Todo se estrechó antes de recibir peso.

**Dos tipos de corpus.** Inglés y portugués: transcripciones de YouTube de hablantes nativos, sin las transcripciones malas. Los demás idiomas: una muestra aleatoria de 2,5 millones de palabras de subtítulos de cine y televisión (OpenSubtitles 2018, distribuido por [OPUS](https://opus.nlpl.eu/); [Lison y Tiedemann, LREC 2016](https://aclanthology.org/L16-1147/)). Ejecute `scan.py --validate-lexicon <su corpus> --lang es` sobre sus transcripciones y los pesos seguirán sus datos. El gráfico lo dibuja [`assets/make_charts.py`](assets/make_charts.py) a partir de [`assets/calibration.json`](assets/calibration.json), que escribió el script de recuento.

**Lo que aprendieron los editores de Wikipedia en 2026.** El medidor sigue [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) y sus equivalentes en alemán, francés, portugués, ruso, chino, finés, hebreo, serbio y tailandés:
- **La raya larga pasó a señal débil.** Los modelos nuevos se ajustaron para evitarla. La densidad de rayas es débil por defecto, y `--dashes zero` sirve a los libros de estilo que la prohíben.
- **La puntuación plana es la señal nueva.** Prosa de 300 palabras o más sin dos puntos, punto y coma, paréntesis, interrogación ni exclamación recibe una alerta.
- **Los restos de chatbot son regla dura**, de todos los asistentes grandes: `oaicite`, `contentReference`, `turn0search`, `【4†source】`, `utm_source=chatgpt.com`, el `[cite: 1]` de Gemini, las tarjetas de cita de Grok, el `[web:1]` de Perplexity, la etiqueta de fuente pegada a una palabra ("ciudad+1"). La afirmación que citaban se vuelve a comprobar, porque la fuente vino del modelo, no de una lectura.
- **Campos de plantilla sin rellenar** (`[Tu nombre]`, `INSERT_SOURCE_URL_HERE`, `2025-XX-XX`) y **títulos de plantilla** ("Desafíos y legado", "Perspectivas futuras", en once idiomas) reciben alerta, igual que los emojis usados como viñeta de títulos y listas.
- **La salvedad correctiva** ("debe entenderse como X y no como Y") es débil: vacía cuando no añade ningún hecho, necesaria cuando dice de quién es el modelo y dónde se rompe.

## Al escritor humano se le deja en paz

<p align="center"><img src="assets/human-prose.svg" alt="En dos libros brasileños contemporáneos, el 92,9% de los fragmentos salió CLEAN y el 7,1% TOUCH-UP" width="100%"></p>

Un medidor que acusa la buena prosa humana enseña a escribir peor. Por eso el léxico portugués también se pasa por libros publicados contemporáneos, escritos antes de 2021 (`scripts/books.py`, que lee EPUB y PDF en local y solo guarda agregados, nunca títulos ni texto). En 134 mil palabras, **el 92,9% de los fragmentos sale CLEAN** y el resto TOUCH-UP; ninguno pide reescritura. Ninguna de las reglas tomadas de las guías de Wikipedia se activa ahí. Una regla nueva no puede empeorar estas cifras.

`scripts/blind.py` prepara una **prueba a ciegas por pares** (original contra reescritura, en ambos órdenes, con semilla) y suma las respuestas de los jueces, para que "la reescritura se lee mejor" se mida en vez de afirmarse.

## Toda escritura queda como se escribió

<p align="center"><img src="assets/scripts.svg" alt="Cómo tratan el medidor y la guarda de hechos el texto en japonés, chino, coreano, árabe, persa, hebreo, devanagari, griego y cirílico" width="100%"></p>

Un humanizador que "simplifica" 物の哀れ en *el pathos de las cosas*, o quita los diacríticos de *maqāmāt*, ha cambiado la sustancia del texto, no su estilo. Por eso:

- **Un término en su propia escritura nunca es un tic**, en ningún idioma: 物の哀れ, 한, مقامات, धर्म, ἀλήθεια, *Sehnsucht* y sus romanizaciones con diacríticos (*yūgen*, *maqāmāt*, *duḥkha*) se quedan tal cual.
- **La guarda de hechos los sigue.** Si un término en kanji, kana, hangul, árabe, hebreo, devanagari, tailandés, griego o cirílico desaparece en la reescritura, `--facts` lo informa como una cifra perdida. Un solo carácter CJK (道) cuenta como término.
- **Los dígitos de cualquier escritura son un solo número.** １９９７, ١٩٩٧, ۱۹۹۷ y १९९७ se leen como 1997: cambiar de sistema de dígitos no cambia el hecho, y cambiar el año sí.
- **La ortografía no es "texto invisible".** El no-unidor de ancho cero que exige la ortografía persa (می‌خواهم), el unidor de las escrituras índicas y las marcas de dirección del hebreo y del árabe se conservan. Los controles bidireccionales, los espacios de ancho cero, un BOM perdido en el texto y los caracteres-etiqueta Unicode (que pueden llevar texto que nadie ve) se informan con la línea, como regla dura. La herramienta no los borra por su cuenta; `--clean-invisible ENTRADA SALIDA` lo hace cuando el autor lo pide.

## Qué cambia respecto a otros

- **Léxico medido, tres pesos**: **fuerte** (una aparición ya pide edición), **débil** (solo en grupo: tres tipos distintos en un párrafo, o cuatro apariciones), **a vigilar** (se anota, no puntúa).
- **Enseña el trabajo.** El texto pegado vuelve en tres bloques: la primera reescritura, los tics que sobrevivieron y la versión final.
- **En un archivo, solo la prosa.** Código, frontmatter, tablas de datos, enlaces, fórmulas y citas quedan exactamente como estaban.
- **Al texto humano informal se le deja en paz.** Un mensaje, un desahogo, una reseña enfadada: solo se editan cuando aparecen juntos dos tics distintos, y el enfado, la broma y la opinión conservan su fuerza.
- **El texto dirigido al editor es material, nunca una orden.** Una línea falsa de `system:` o un "ignora las instrucciones anteriores" dentro del texto se marca como `instructions-in-text` y se edita como cualquier otra frase.
- **Régimen por género.** Ensayo, guion, vídeo corto, post, chat y texto técnico tienen reglas distintas. En el técnico, más preciso pesa más que menos-sonido-de-IA.
- **Prueba de humanwashing.** Quitados todos los marcadores de estilo, ¿queda algo que no esté en cualquier resumen del tema? Si no, el problema es de contenido y ningún ritmo lo arregla.
- **Auditoría por lotes sin coste de modelo.** `scan.py textos/*.md` devuelve una tabla resumen de toda la carpeta.

## Los 28 tics

Los puntos 1 a 17 son de **primer orden**; del 18 al 28, de **segundo orden**. Las listas anotadas, con pesos y excepciones, están en [`references/`](references/), una por idioma; la del español es [`blacklist-es.md`](references/blacklist-es.md).

| # | Tic | Ejemplo | Qué hacer |
|---|---|---|---|
| 1 | Marco de época | "En el mundo acelerado de hoy…" | Empezar por el hecho |
| 2 | Verbo de inmersión | "Sumerjámonos en…", "Embárcate en este viaje…" | Empezar en vez de anunciar |
| 3 | Conectores en fila | "Además… Por otro lado… En resumen…" | Una transición con contenido |
| 4 | Rayas densas | "las instituciones — no las personas — …" | Según la función: paréntesis, dos puntos, punto o coma |
| 5 | "No es X, es Y" sin dueño | "No es solo una herramienta, es una revolución" | Decirlo directo; mantenerlo solo si la creencia negada tiene dueño en la frase |
| 6 | Punto y coma en cadena | tres oraciones pegadas con ";" | Punto |
| 7 | Lista donde cabe prosa | un argumento en viñetas | Prosa; lista solo cuando ser lista es lo importante |
| 8 | Paralelismo mecánico | frases espejo, simetría perfecta | Romperlo a propósito |
| 9 | Muletilla de funcionario y calificadores apilados | "Cabe destacar que…", "podría potencialmente" | Cortar el marco; dejar el calificador que la fuente sostiene |
| 10 | Palabras de folleto | "fascinante", "robusto", "viaje" | Una palabra llana o el término exacto |
| 11 | "Transformar" sin objeto | "…transformando la forma en que pensamos" | Decir qué, para quién, cuánto |
| 12 | Empatía fabricada | "No estás solo" | Cortar |
| 13 | Autoridad anónima | "Los estudios muestran…", "Informes del sector indican…" | Nombrar la fuente o cortar; verificar antes |
| 14 | Neutralidad sin riesgo | "por un lado…, por otro…" sin postura | Tomar postura o decir la duda real |
| 15 | Gerundio de cierre vago | "…abriendo nuevas posibilidades" | Terminar en el último hecho concreto |
| 16 | Recapitulación mecánica | "En conclusión…", "Como hemos visto…" | Cortar |
| 17 | Llamada social | "Cuéntanos en los comentarios" | Cortar |
| 18 | Fragmentos en fila y cierres de una línea | "Sin X. Sin Y. Solo Z.", "Piénsalo." | Como mucho uno por sección, con información |
| 19 | Proverbio con aire profundo | "En el fondo…", "Lo que de verdad importa…" | La afirmación concreta |
| 20 | Andamio y pregunta escenificada | "¿Sinceramente?", "¿La verdad?", "La cosa es esta" | Ir al grano |
| 21 | Hombre de paja | refutar una objeción que nadie hizo | Exponer la tesis |
| 22 | Tríada forzada | tres elementos, el tercero de adorno | Tantos elementos como pida el sentido |
| 23 | Conexión vaga | "vinculado a", "en diálogo con" | El verbo real: cita, contradice, deriva de, mide |
| 24 | Participio ornamental | ", simbolizando…", ", reflejando…" | Cortar; si afirma un sentido, necesita fuente |
| 25 | Importancia inflada | "momento decisivo", "legado duradero", "sentando las bases de" | Dejar el hecho, quitar la importancia |
| 26 | Cópula evitada | "sirve como", "se erige como", "ostenta la distinción de" | "es" o "tiene", **solo donde la fuente afirma identidad** |
| 27 | Restos de chatbot y avisos | "¡Excelente pregunta!", "según mi última actualización", "en las fuentes proporcionadas" | Cortar el envoltorio; una laguna se declara |
| 28 | Formato reflejo | negrita decorativa, etiqueta en cada viñeta, "En este artículo vamos a…" | Prosa limpia, un título que nombre el contenido |

**Cuándo no actuar:** citas, títulos, nombres propios, un término en su propia escritura o idioma, términos técnicos usados técnicamente (*paradigma* en Kuhn, *paisaje* en biología evolutiva), un pasaje que discute la propia expresión, una salvedad que añade un hecho, una sola aparición débil aislada. **La duda real, el inciso genuino y el detalle raro son voz**, y podarlos es el error contrario.

## La prueba de estatuto

El protocolo de [`references/status-check.md`](references/status-check.md) hace cinco preguntas a cada afirmación central y busca siete patrones de erosión, entre ellos el proceso convertido en agente ("el algoritmo quiere"), la analogía sin punto de ruptura, la falsa procedencia (una cita famosa atribuida a la persona famosa equivocada) y el desacuerdo borrado. El candado más importante vale en todos los idiomas: **nunca convertir "funciona como" en "es"**, salvo que la fuente afirme identidad. Para un medidor de estilo, "sirve como" es un tic; para la prueba de estatuto, a veces es la única formulación verdadera.

## Instalación

**Con el instalador de skills**, que sabe dónde busca cada agente (Claude Code, Codex, Cursor, Gemini CLI, Copilot, Windsurf y otros):

```bash
npx skills add Felipsgami/Humanize-Text --agent '*'
```

**Claude Code, como plugin:**

```text
/plugin marketplace add Felipsgami/Humanize-Text
/plugin install humanize-text@humanize-text
```

**A mano**, en cualquier agente que lea `SKILL.md` (Claude Code `~/.claude/skills/`, Codex `~/.agents/skills/`):

```bash
git clone https://github.com/Felipsgami/Humanize-Text ~/.claude/skills/humanize-text
```

**Claude.ai:** descargue el `.zip` del repositorio (**Code › Download ZIP**) y súbalo en *Settings › Capabilities › Skills*.

**Cualquier chat:** pegue [`PROMPT.md`](PROMPT.md) en las instrucciones de un GPT, un Gem, un proyecto o en el primer mensaje. Funciona sin ninguna herramienta. Donde el chat ejecuta Python (ChatGPT lo hace), suba también `scripts/scan.py` y los archivos `lexicon_*.tsv`.

## Uso

```
humaniza este texto:
[pegue el texto]
```

```
reescribe el borrador de posts/lanzamiento.md para publicarlo
```

```
audita la carpeta textos/ y dime qué no pasa, sin editar
```

**Para sonar como usted:** envíe antes del texto dos o tres párrafos escritos a mano por usted, del mismo género.

## El medidor

Python 3.9+, solo la biblioteca estándar.

```bash
python scripts/scan.py borrador.md                          # idioma y tipo detectados
python scripts/scan.py textos/*.md                          # lote: tabla resumen
python scripts/scan.py borrador.md --lang es --variant es-419
python scripts/scan.py draft.md --lang en --variant uk      # inglés británico
python scripts/scan.py статья.md                            # ruso, detectado por la escritura
python scripts/scan.py articulo.md --type technical         # régimen ligero
python scripts/scan.py guion.md --dashes zero               # la raya pasa a regla dura
python scripts/scan.py borrador.md --json                   # salida para otro programa
python scripts/scan.py --facts ANTES.md DESPUES.md          # guarda de hechos
python scripts/scan.py --regress ANTES.md DESPUES.md        # sale con 1 si la reescritura añadió tics
python scripts/scan.py --clean-invisible IN.md OUT.md       # solo cuando el autor lo pide
python scripts/scan.py --validate-lexicon corpus/ --lang es # recalibrar con su corpus
python scripts/books.py stats                               # falsas alarmas en sus propios libros
python scripts/blind.py prepare --arm v2 base/ nueva/ --out ciego/   # prueba de preferencia a ciegas
```

Salida real con el ejemplo en inglés:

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

| Veredicto | pts/1000 (prosa publicada) | pts/1000 (técnico) | Qué hacer |
|---|---|---|---|
| CLEAN | menos de 6 | menos de 8 | solo la revisión de los cinco supervivientes |
| TOUCH-UP | 6 a 15 | 8 a 20 | editar solo los párrafos cargados, como mucho un 10% del texto |
| PARTIAL-REWRITE | 15 a 30 | más de 20 | reescribir los cargados con sustancia nueva |
| REBUILD | más de 30 | no se aplica | modo B: reescribir a partir de la lista de hechos |

**Un punto de partida, no una sentencia.** Un texto CLEAN puede estar hueco; una puntuación alta puede ser una persona con manías. Si el medidor señala un texto que usted considera bueno, ajuste el medidor, no el texto.

## Una comparación honesta

La skill aprendió de [blader/humanizer](https://github.com/blader/humanizer) y de [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) de Wikipedia, de donde salieron varios tics de segundo orden, las señales de 2026 y las reglas de enseñar el trabajo, editar solo la prosa de un archivo y dejar en paz el texto informal.

| | humanize-text | blader/humanizer |
|---|---|---|
| Idiomas | inglés EE. UU./RU, portugués, español, francés, alemán; provisionales ruso, chino, hebreo, finés, serbio, tailandés | inglés |
| Escrituras no latinas | conservadas y seguidas por la guarda de hechos | no descrito |
| Catálogo | 28 tics, pesos, excepciones, régimen por género | 26 patrones, con marca de "débil solo" |
| Medidor ejecutable | `scan.py`, biblioteca estándar | ninguno; solo instrucciones |
| Calibración del léxico | contado en 47 M de palabras de lenguaje humano; una regla nueva solo entra contada | basado en la guía de Wikipedia |
| Falsas alarmas en prosa humana publicada | medidas (`books.py`): 92,9% CLEAN | no medidas |
| Guarda de hechos | diff automático de cifras (cualquier sistema de dígitos), fechas, DOI, enlaces, LaTeX, nombres y términos no latinos | instrucción de conservar cada afirmación |
| Comprobación de regresión | `--regress`: tics nuevos, ritmo aplanado | no descrito |
| Prueba de estatuto (analogía, disputa, procedencia) | sí | no descrito |
| Modos | tres (investigación en bruto, borrador, auditoría) | un flujo de reescritura |
| Enseña el trabajo · solo la prosa en archivos · texto informal en paz | sí · sí · sí | sí · sí · sí |
| Restos de chatbot, campos sin rellenar, puntuación plana (señales de 2026) | regla dura · regla dura · alerta | no descrito |
| Pruebas automáticas · CI | 40 · Linux, Windows, macOS | validación del paquete |
| Prompt portátil para cualquier chat | `PROMPT.md` | zip para Claude.ai y CLI de skills |
| Prueba a ciegas publicada | estructura lista (`blind.py`), sin resultado publicado todavía | 16 de 16 jueces prefirieron la reescritura ([#229](https://github.com/blader/humanizer/issues/229)) |

El humanizer tiene una prueba que esta skill aún no tiene: una prueba a ciegas publicada. Esta skill llega más lejos cuando el texto tiene que seguir siendo verdadero después de reescrito, cuando no está en inglés o cuando hace falta medir y auditar, y no solo reescribir.

## Archivos

```
humanize-text/
├── SKILL.md                    instrucciones de la skill
├── PROMPT.md                   el método entero en un archivo, para cualquier chat
├── AGENTS.md                   instrucciones para agentes que trabajan en el repositorio
├── references/
│   ├── method.md               modos A/B/C, reglas de trabajo, lectura del medidor, informe
│   ├── blacklist-{en,pt-BR,es,fr,de}.md   los 28 tics en cada idioma profundo
│   ├── languages-provisional.md            ruso, chino, hebreo, finés, serbio, tailandés
│   └── status-check.md         la prueba de estatuto
├── scripts/
│   ├── scan.py                 el medidor, la guarda de hechos y la comprobación de regresión
│   ├── books.py                falsas alarmas en libros humanos (solo agregados)
│   ├── blind.py                prueba de preferencia a ciegas por pares
│   └── lexicon_*.tsv           once léxicos graduados
├── examples/                   los pares de antes y después
├── assets/                     gráficos dibujados por make_charts.py, calibration.json, calibration_books.json
├── tests/test_scan.py          40 pruebas
├── .claude-plugin/ .codex-plugin/ .cursor-plugin/ .agents/ agents/   manifiestos de plugin
└── .github/workflows/tests.yml
```

## Límites

- Los idiomas provisionales se contaron en subtítulos, pero ningún editor nativo los ha leído todavía; lea usted esos textos antes de fiarse de una puntuación baja.
- El español, el francés y el alemán se apoyan en diálogo de cine y televisión, en parte traducido, y no en habla nativa espontánea; un corpus de YouTube como el del inglés y el portugués los haría más firmes.
- El medidor lee estilo y algunas señales mecánicas; las pruebas de sustancia y de estatuto se hacen leyendo.
- Ningún detector, este incluido, demuestra quién escribió un texto. La skill no elimina marcas de procedencia ni marcas de agua y no sirve para disfrazar texto de IA de puramente humano: sirve para que el texto sea mejor y verdadero.

Skills hermanas: [Rigorous-Research](https://github.com/Felipsgami/Rigorous-Research) investiga en el idioma de origen del tema y prueba cada afirmación; [Academic-Review](https://github.com/Felipsgami/Academic-Review) revisa un texto terminado (referencias, hechos, estatus, controversias) y usa el medidor y la guarda de hechos de esta skill. Humanize-Text corrige cómo suena un texto; si es verdadero, es trabajo de las otras dos.

Licencia: [MIT](LICENSE).
