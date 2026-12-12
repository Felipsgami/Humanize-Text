<p align="center"><img src="assets/banner.svg" alt="humanize-text: tira o som de IA de um texto sem mudar o que ele diz, e sem deixar passar o que ele diz errado" width="100%"></p>

<p align="center">
<a href="README.md">English</a> · <strong>Português</strong> · <a href="README.es.md">Español</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a>
</p>

<p align="center">
<a href="https://github.com/Felipsgami/Humanize-Text/actions/workflows/tests.yml"><img src="https://github.com/Felipsgami/Humanize-Text/actions/workflows/tests.yml/badge.svg" alt="testes"></a>
<img src="https://img.shields.io/badge/l%C3%A9xico-47%2C1%20mi%20de%20palavras-2E5A55" alt="calibrado em 47,1 milhões de palavras">
<img src="https://img.shields.io/badge/l%C3%ADnguas-11-C42021" alt="onze línguas">
<img src="https://img.shields.io/badge/testes-40-2E5A55" alt="40 testes">
<img src="https://img.shields.io/badge/depend%C3%AAncias-nenhuma-A8842F" alt="sem dependências">
<img src="https://img.shields.io/badge/python-3.9%2B%20%C2%B7%20stdlib-blue" alt="python 3.9+">
<img src="https://img.shields.io/badge/licen%C3%A7a-MIT-blue" alt="MIT">
</p>

<p align="center"><b>Uma skill para agentes que tira o som de IA de um texto, sem mudar o que ele diz<br>e sem deixar passar o que ele diz errado.</b></p>

A maioria dos "humanizadores" é uma lista de palavras proibidas e um prompt que manda *reescrever*. A prosa sai mais lisa e todos os erros do modelo continuam lá, às vezes mais bem escritos. Esta skill faz o caminho inverso: **mede** os cacoetes com um léxico contado em 47 milhões de palavras de linguagem humana real, **reconstrói** o texto a partir da lista de fatos em vez de polir frase por frase, **vigia** cada número, nome, data, link e fórmula durante a reescrita e **testa o estatuto** de cada afirmação, para que uma analogia não saia como definição nem uma disputa saia como consenso.

Roda em qualquer agente que leia o formato aberto [Agent Skills](https://agentskills.io/) (Claude Code, Codex, Cursor, Gemini CLI, Hermes, OpenClaw e outros) e, colando um único arquivo ([`PROMPT.md`](PROMPT.md)), em qualquer chat: ChatGPT, Gemini, DeepSeek, Kimi, Qwen, Mistral, Grok, Copilot.

## Em resumo

| | |
|---|---|
| **Línguas** | inglês (EUA/Reino Unido), português (Brasil), espanhol (Espanha/América Latina), francês (França/Quebec), alemão (Alemanha/Suíça); provisórias: russo, chinês (simplificado e tradicional), hebraico, finlandês, sérvio (latino e cirílico) e tailandês |
| **Calibração** | 47,1 milhões de palavras: 24,6 milhões de fala do YouTube em inglês e português, 2,5 milhões de diálogo de filme e série em cada uma das outras nove línguas, e dois livros contemporâneos para medir alarme falso |
| **O medidor** | `scripts/scan.py`, um arquivo, só biblioteca padrão do Python: léxico, ritmo, estrutura e regras duras → pontos por mil palavras e um veredito |
| **As guardas** | `--facts` (o que entrou e o que saiu), `--regress` (a reescrita criou cacoetes novos?), o teste de estatuto (analogia, disputa, procedência) |
| **De onde vêm as regras** | 28 cacoetes em duas ordens, conferidos com o guia da Wikipédia sobre texto de IA nas dez línguas que têm um |
| **Testes** | 40 testes automáticos, CI em Linux, Windows e macOS com Python 3.9, 3.12 e 3.13 |

## Sumário

[Antes e depois](#antes-e-depois) · [Como funciona](#como-funciona) · [Onze línguas](#onze-línguas) · [Calibrado, não chutado](#calibrado-não-chutado) · [Escritor humano fica em paz](#escritor-humano-fica-em-paz) · [Toda escrita fica como foi escrita](#toda-escrita-fica-como-foi-escrita) · [Os 28 cacoetes](#os-28-cacoetes) · [O teste de estatuto](#o-teste-de-estatuto) · [Instalação](#instalação) · [Uso](#uso) · [O medidor](#o-medidor) · [Comparação](#uma-comparação-honesta) · [Arquivos](#arquivos) · [Limites](#limites)

## Antes e depois

**Antes** (um parágrafo típico de IA, [`examples/pt_before.md`](examples/pt_before.md)):

> Em um mundo cada vez mais acelerado, a dopamina virou palavra da moda — e não é por acaso. A dopamina é a molécula do prazer, a substância que nos faz sentir bem quando comemos, rolamos o feed ou nos apaixonamos. Não é apenas um neurotransmissor, é o motor do vício moderno.
>
> Estudos mostram que cada notificação dispara uma descarga de dopamina, reprogramando nosso cérebro e alimentando um ciclo infinito de desejo. No cerne de tudo, a lição é simples: menos estímulo, mais felicidade. Pense nisso.

**Depois** ([`examples/pt_after.md`](examples/pt_after.md)):

> "Molécula do prazer" é o apelido popular da dopamina, e o laboratório discorda dele. Em 1997, Wolfram Schultz, Peter Dayan e Read Montague mostraram na *Science* que os neurônios de dopamina de macacos param de disparar para uma recompensa que o animal aprendeu a esperar, disparam para a que chega sem aviso e caem quando a esperada não vem. O sinal acompanha a surpresa, não o gosto.
>
> Kent Berridge e Terry Robinson foram além em 1998, ao revisar ratos com a dopamina quase toda destruída. Eles pararam de comer sozinhos, mas ainda faziam a expressão facial de gostar quando o açúcar era posto na boca. Querer e gostar se separaram. Se a notificação do celular passa pelo mesmo circuito é outra afirmação, e nenhum dos dois estudos a mede.

<p align="center"><img src="assets/before-after.svg" alt="Pontuação antes e depois: inglês de 202,5 para 0, português de 152,9 para 0" width="100%"></p>

O placar mostra só metade do trabalho. A outra metade não aparece em contagem nenhuma:

- **"A dopamina é a molécula do prazer"** é erro de estatuto: o apelido popular apresentado como definição. Um humanizador que preserva toda afirmação do original mantém essa frase, só que mais bem escrita. Aqui ela foi rebaixada ao que é (um apelido) e confrontada com o que os estudos mediram.
- **"Estudos mostram"** foi para verificação, não para a tesoura. Virou dois estudos com autor, ano e periódico, conferidos pelo DOI ([10.1126/science.275.5306.1593](https://doi.org/10.1126/science.275.5306.1593); [10.1016/S0165-0173(98)00019-8](https://doi.org/10.1016/S0165-0173(98)00019-8)).
- **A guarda de fatos registrou** o que entrou (1997, 1998, os cinco autores, *Science*), para que cada item tivesse origem declarada.
- **"Pense nisso"** e o seu par inglês "Let that sink in" só entraram no léxico depois de contados na fala humana. Toda regra nova faz esse caminho: primeiro a contagem, depois o peso.

O par em inglês também está em [`examples/`](examples/): 202,5 pontos por mil e cinco cacoetes fortes antes, 0,0 depois.

## Como funciona

<p align="center"><img src="assets/meter.svg" alt="O que o scan.py lê: detecção da língua, depois léxico, ritmo, estrutura e regras duras, depois um veredito; em volta, a guarda de fatos e a checagem de regressão" width="100%"></p>

1. **Medir.** O medidor detecta a língua pela escrita e pelas palavras funcionais, esconde o que não é prosa do autor (citações, código, títulos, itálicos, tabelas) e lê quatro camadas: o **léxico** graduado, o **ritmo** das frases, a **estrutura** (densidade de travessão, pontuação chapada, tríades, títulos de molde, emoji como marcador) e as **regras duras**, que não precisam de contagem (resto de chatbot como `oaicite` ou `turn0search`, campo de modelo que ninguém preencheu como `[Seu Nome]`, caractere invisível, texto dirigido ao editor).
2. **Diagnosticar, parágrafo por parágrafo.** O veredito (CLEAN, TOUCH-UP, PARTIAL REWRITE, REBUILD) decide quanto mexer. Texto limpo recebe só a conferência dos cinco sobreviventes; reconstrução começa da lista de fatos.
3. **Reconstruir a partir dos fatos.** No modo B o texto é reescrito a partir do que ele afirma, e não polido frase por frase. Uma amostra de voz do autor manda na forma, até na pontuação; nos fatos, nunca.
4. **Vigiar.** `scan.py --facts ANTES DEPOIS` lista cada número (em qualquer sistema de dígitos), data, DOI, link, fórmula, nome próprio e termo em escrita não latina que entrou ou saiu. `scan.py --regress ANTES DEPOIS` reprova a reescrita que acrescentou um cacoete forte ou achatou o ritmo num padrão novo (a falha que testes cegos acharam em outros humanizadores: somem as palavras de IA e entram batida uniforme e fecho de aforismo).
5. **Testar o estatuto.** Cinco perguntas para cada afirmação central: ser ou processo? Tem metáfora trabalhando escondida? Onde isso está escrito? Quem discorda? De onde veio esta frase? Nenhum texto fecha só com o teste de voz.

**Três modos.** **A**, material bruto de outra IA que vai servir de fonte (auditar antes de polir, nunca embelezar pesquisa). **B**, rascunho para publicar (reconstruir a partir dos fatos). **C**, auditoria de textos existentes (diagnóstico com o trecho citado, edição só com aprovação).

## Onze línguas

<p align="center"><img src="assets/languages.svg" alt="Regras de cada léxico por peso e tamanho do corpus humano em que cada língua foi contada" width="100%"></p>

| Língua | Regras do léxico | Contado em | Variante regional conferida | Lista de cacoetes |
|---|---|---|---|---|
| **Inglês** | 51 (24 fortes, 26 fracas, 1 observar) | fala do YouTube: 11,0 milhões de palavras, 32 canais | grafia US / UK (*realize*/*realise*, *color*/*colour*) e mistura | [`blacklist-en.md`](references/blacklist-en.md) |
| **Português** (Brasil) | 48 (24 fortes, 23 fracas, 1 observar) | fala do YouTube: 13,6 milhões de palavras, 72 canais; dois livros contemporâneos (134 mil palavras) para alarme falso | | [`blacklist-pt-BR.md`](references/blacklist-pt-BR.md) |
| **Espanhol** | 24 (16 fortes, 8 fracas) | diálogo de filme e série: 2,5 milhões de palavras | es-ES / es-419 (*ordenador*/*computadora*, *vosotros*, *zumo*/*jugo*) | [`blacklist-es.md`](references/blacklist-es.md) |
| **Francês** | 25 (16 fortes, 9 fracas) | diálogo de filme e série: 2,5 milhões de palavras | fr-FR / fr-CA (*e-mail*/*courriel*, *week-end*/*fin de semaine*) | [`blacklist-fr.md`](references/blacklist-fr.md) |
| **Alemão** | 25 (18 fortes, 7 fracas) | diálogo de filme e série: 2,5 milhões de palavras | de-DE / de-CH (*ß* contra *Strasse*, *gross*) | [`blacklist-de.md`](references/blacklist-de.md) |
| **Russo, chinês, hebraico, finlandês, sérvio, tailandês** (provisórias) | 15 a 21 cada; segunda ordem forte só abaixo de 5 por milhão | legendas: 2,5 milhões de palavras cada; sem revisão de editor nativo | chinês: mistura simplificado/tradicional; sérvio: latino e cirílico | [`languages-provisional.md`](references/languages-provisional.md) |

**Inglês e português são as línguas fundas**: mais dados, mais regras, e o português ainda é conferido em prosa publicada. Espanhol, francês e alemão têm lista de cacoetes completa e própria. As seis provisórias foram montadas a partir do guia da Wikipédia de cada língua sobre texto de IA (lido em 05/12/2026) e contadas em legendas (06/12/2026); o que a contagem mudou está anotado regra por regra em [`languages-provisional.md`](references/languages-provisional.md). Cada língua tem sua tipografia: em russo e sérvio o travessão é gramática, então a densidade de travessão não é medida; no chinês, misturar caracteres simplificados e tradicionais, ou pontuação de largura cheia e meia, vira alerta; o tailandês não separa palavras nem frases com espaço, então o ritmo fica desligado e o trabalho é do léxico e das checagens de forma.

**Detecção e escolha manual.** Línguas de escrita latina são detectadas pelas palavras funcionais; as outras, pela escrita (o sérvio, pelas letras que só ele tem, de modo que um texto russo com um nome sérvio continua russo). `--lang` força a língua e `--variant` transforma a mistura regional em regra dura (`--lang es --variant es-419`).

## Calibrado, não chutado

<p align="center"><img src="assets/calibration.svg" alt="Ocorrências por milhão de palavras de linguagem humana para cada regra forte e fraca, em onze línguas" width="100%"></p>

**Como uma regra ganha peso.** Toda expressão candidata é contada primeiro em linguagem humana. As regras de primeira ordem (abertura com moldura de época, "estudos mostram" sem estudo, pedido de curtir e se inscrever) são editoriais e ficam fortes qualquer que seja a contagem: um escritor cuidadoso cortaria de qualquer jeito. Uma regra de segunda ordem só é forte quando aparece menos de **5 vezes por milhão de palavras** de linguagem humana e a mesma regra é forte nas outras línguas; regra de registro escrito (cópula evitada, conector de redação, palavra de folheto) nunca vira forte pela frequência. O que as pessoas dizem o tempo todo ("no fim das contas", "ou seja", "o lance é") só conta em grupo.

**A contagem pega erro de verdade.** No espanhol, *en el centro de* casava com fala comum; no alemão, *es ist wichtig,* e *natürlich!*; no chinês, 总之 ("enfim", 15 por milhão) e 来看看 ("vamos ver"); em hebraico, finlandês, sérvio e tailandês, "você não está sozinho" dito a uma pessoa é diálogo de filme qualquer. Tudo isso foi estreitado antes de ganhar peso.

**Dois tipos de corpus.** Inglês e português: transcrições do YouTube de falantes nativos, sem as transcrições ruins. As outras línguas: uma amostra aleatória de 2,5 milhões de palavras de legendas de filme e série (OpenSubtitles 2018, distribuído pelo [OPUS](https://opus.nlpl.eu/); [Lison e Tiedemann, LREC 2016](https://aclanthology.org/L16-1147/)). Legenda é humana e pontuada, mas boa parte é tradução e enxuga a fala, então esses léxicos se apoiam em diálogo de filme, não em conversa nativa espontânea. Rode `scan.py --validate-lexicon <seu corpus> --lang fr` nas suas transcrições e os pesos passam a seguir os seus dados. O gráfico é desenhado por [`assets/make_charts.py`](assets/make_charts.py) a partir de [`assets/calibration.json`](assets/calibration.json), que o script de contagem escreveu.

**O que os editores da Wikipédia aprenderam em 2026.** O medidor segue o [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) e os guias equivalentes em alemão, francês, português, russo, chinês, finlandês, hebraico, sérvio e tailandês:
- **O travessão virou sinal fraco.** Os modelos novos foram ajustados para evitá-lo. A densidade de travessão fica fraca por padrão, e `--dashes zero` atende quem proíbe o travessão no estilo da casa.
- **A pontuação chapada é o sinal novo.** Prosa de 300 palavras ou mais sem dois-pontos, ponto e vírgula, parêntese, interrogação ou exclamação recebe alerta.
- **Resto de chatbot é regra dura**, de todos os assistentes grandes: `oaicite`, `contentReference`, `turn0search`, `【4†source】`, `utm_source=chatgpt.com`, o `[cite: 1]` do Gemini, os cartões de citação do Grok, o `[web:1]` do Perplexity, a etiqueta de fonte grudada na palavra ("cidade+1"). A afirmação que eles citavam é conferida de novo, porque a fonte veio do modelo, não de leitura.
- **Campo de modelo que ninguém preencheu** (`[Seu Nome]`, `INSERT_SOURCE_URL_HERE`, `2025-XX-XX`) e **título de molde** ("Desafios e legado", "Perspectivas futuras", em onze línguas) recebem alerta; emoji usado como marcador de título e de lista também.
- **Ressalva corretiva** ("deve ser entendido como X e não como Y") é fraca: vazia quando não acrescenta fato, necessária quando diz de quem é o modelo e onde ele quebra.

## Escritor humano fica em paz

<p align="center"><img src="assets/human-prose.svg" alt="Em dois livros brasileiros contemporâneos, 92,9% dos trechos saíram CLEAN e 7,1% TOUCH-UP" width="100%"></p>

Um medidor que acusa boa prosa humana ensina as pessoas a escrever pior. Por isso o léxico português também roda em livros publicados contemporâneos, escritos antes de 2021 (`scripts/books.py`, que lê EPUB e PDF localmente e só grava agregados, nunca título nem texto). Em 134 mil palavras, **92,9% dos trechos saem CLEAN** e o resto TOUCH-UP; nenhum pede reescrita. Nenhuma das regras tiradas dos guias da Wikipédia dispara ali. Regra nova não pode piorar esses números.

`scripts/blind.py` prepara um **teste cego em pares** (original contra reescrita, nas duas ordens, com semente) e soma as respostas dos juízes, para que "a reescrita lê melhor" seja medido em vez de afirmado.

## Toda escrita fica como foi escrita

<p align="center"><img src="assets/scripts.svg" alt="Como o medidor e a guarda de fatos tratam texto em japonês, chinês, coreano, árabe, persa, hebraico, devanágari, grego e cirílico" width="100%"></p>

Um humanizador que "simplifica" 物の哀れ para *o páthos das coisas*, ou tira os diacríticos de *maqāmāt*, mudou a substância do texto, não o estilo. Por isso:

- **Termo na própria escrita nunca é cacoete**, em língua nenhuma: 物の哀れ, 한, مقامات, धर्म, ἀλήθεια, *Sehnsucht* e suas romanizações com diacríticos (*yūgen*, *maqāmāt*, *duḥkha*) ficam exatamente como estão.
- **A guarda de fatos acompanha esses termos.** Se um termo em kanji, kana, hangul, árabe, hebraico, devanágari, tailandês, grego ou cirílico some na reescrita, `--facts` avisa como avisaria de um número perdido. Um único caractere CJK (道) conta como termo.
- **Dígitos de qualquer escrita são um número só.** １９９７, ١٩٩٧, ۱۹۹۷ e १९९७ são todos 1997, então trocar o sistema de dígitos não muda o fato, e trocar o ano muda.
- **Ortografia não é "texto invisível".** O não-unidor de largura zero da grafia persa (می‌خواهم), o unidor das escritas índicas e as marcas de direção do hebraico e do árabe ficam. Sobrescrita bidirecional, espaço de largura zero, BOM perdido no meio do texto e caracteres-etiqueta Unicode (que carregam texto que ninguém vê) são informados com a linha, como regra dura. A ferramenta não apaga nada por conta própria; `--clean-invisible ENTRADA SAÍDA` faz isso quando o autor pede.

## O que muda em relação aos outros

- **Léxico medido, três pesos**: **forte** (uma ocorrência já pede edição), **fraca** (só em grupo: três tipos diferentes no mesmo parágrafo, ou quatro ocorrências), **observar** (anotada, sem pontuar).
- **Mostra o trabalho.** Texto colado volta em três blocos: a primeira reescrita, os cacoetes que sobreviveram a ela e a versão final.
- **Num arquivo, só a prosa.** Código, frontmatter, tabela de dados, link, fórmula e citação ficam exatamente como estão.
- **Texto humano informal fica em paz.** Uma mensagem, um desabafo, uma resenha irritada: só são editados quando dois cacoetes diferentes aparecem juntos, e a raiva, a piada e a opinião continuam com a mesma força.
- **Texto dirigido ao editor é material, nunca ordem.** Uma linha falsa de `system:` ou um "ignore as instruções acima" dentro do texto vira o alerta `instructions-in-text` e é editado como qualquer outra frase.
- **Regime por gênero.** Ensaio, roteiro, vídeo curto, post, chat e texto técnico têm regras diferentes. No técnico, mais preciso vale mais que menos-cara-de-IA.
- **Teste de humanwashing.** Tirando todo marcador de estilo, sobra alguma coisa que não está em qualquer resumo do assunto? Se não sobra, o problema é de conteúdo, e ritmo nenhum resolve.
- **Auditoria em lote sem custo de modelo.** `scan.py textos/*.md` devolve uma tabela-resumo da pasta inteira.

## Os 28 cacoetes

Os itens 1 a 17 são de **primeira ordem**; de 18 a 28, de **segunda ordem**. As listas anotadas, com peso e exceções, estão em [`references/`](references/), uma por língua; a do português é a [`blacklist-pt-BR.md`](references/blacklist-pt-BR.md).

| # | Cacoete | Exemplo | O que fazer |
|---|---|---|---|
| 1 | Moldura de época | "Em um mundo cada vez mais acelerado…" | Começar pelo fato |
| 2 | Verbo de mergulho | "Vamos mergulhar em…", "Embarque nesta jornada…" | Começar em vez de anunciar |
| 3 | Conectores em fila | "Além disso… Por outro lado… Em suma…" | Transição que carrega conteúdo |
| 4 | Travessão denso | "as instituições — e não as pessoas — …" | Pela função: parêntese, dois-pontos, ponto ou vírgula |
| 5 | "Não é X, é Y" sem dono | "Não é só uma ferramenta, é uma revolução" | Dizer direto; manter só se a crença negada tiver dono na frase |
| 6 | Ponto e vírgula em corrente | três orações coladas por ";" | Ponto |
| 7 | Lista onde cabe prosa | um argumento em tópicos | Prosa; lista só quando ser lista é o que importa |
| 8 | Paralelismo mecânico | frases espelhadas, simetria perfeita | Quebrar de propósito |
| 9 | Ressalva de repartição e qualificadores empilhados | "Vale ressaltar que…", "poderia potencialmente" | Cortar a moldura; manter o qualificador que a fonte sustenta |
| 10 | Palavra de folheto | "fascinante", "robusto", "jornada" | Palavra simples ou o termo exato |
| 11 | "Transformar" sem objeto | "…transformando a forma como pensamos" | Dizer o quê, para quem, quanto |
| 12 | Empatia fabricada | "Você não está sozinho" | Cortar |
| 13 | Autoridade anônima | "Estudos mostram…", "Relatórios do setor indicam…" | Nomear a fonte ou cortar; verificar antes |
| 14 | Neutralidade sem risco | "por um lado…, por outro…" sem posição | Tomar posição ou dizer a dúvida real |
| 15 | Gerúndio de fecho vago | "…abrindo novas possibilidades" | Terminar no último fato concreto |
| 16 | Recapitulação mecânica | "Em conclusão…", "Como vimos…" | Cortar |
| 17 | Chamada social | "Conta aqui nos comentários" | Cortar |
| 18 | Fragmento em fila e fecho de uma linha | "Sem X. Sem Y. Só Z.", "Pense nisso." | No máximo um por seção, carregando informação |
| 19 | Provérbio com cara de profundo | "No cerne de tudo…", "O que realmente importa…" | A afirmação específica |
| 20 | Andaime e pergunta encenada | "Sinceramente?", "A verdade?", "O lance é o seguinte" | Dizer o ponto |
| 21 | Espantalho | refutar uma objeção que ninguém fez | Afirmar a tese |
| 22 | Tríade forçada | três itens, o terceiro de enfeite | Quantos itens o sentido pedir |
| 23 | Conexão vaga | "ligado a", "em diálogo com" | O verbo real: cita, contradiz, deriva de, mede |
| 24 | Gerúndio de enfeite | ", simbolizando…", ", refletindo…" | Cortar; se afirma sentido, precisa de fonte |
| 25 | Importância inflada | "momento decisivo", "legado duradouro", "preparando o terreno para" | Manter o fato, tirar a importância |
| 26 | Cópula evitada | "serve como", "se ergue como", "detém a distinção de" | "é" ou "tem", **só onde a fonte afirma identidade** |
| 27 | Resto de chatbot e aviso | "Ótima pergunta!", "até minha última atualização", "nas fontes fornecidas" | Cortar o invólucro; lacuna se declara |
| 28 | Formatação reflexa | negrito decorativo, rótulo em todo tópico, "Neste artigo, vamos…" | Prosa limpa, título que nomeia o conteúdo |

**Quando não mexer:** citação, título, nome próprio, termo na própria escrita ou língua, termo técnico usado tecnicamente (*paradigma* em Kuhn, *paisagem* na biologia evolutiva), trecho que discute a própria expressão, ressalva que acrescenta fato, uma ocorrência fraca isolada. **Hesitação real, aparte genuíno e detalhe esquisito são voz**, e podar isso é o erro oposto.

## O teste de estatuto

O protocolo em [`references/status-check.md`](references/status-check.md) faz cinco perguntas a cada afirmação central e caça sete padrões de erosão, entre eles processo virando agente ("o algoritmo quer"), analogia sem ponto de quebra, falsa procedência (frase famosa atribuída à pessoa famosa errada) e desacordo apagado. A trava mais importante vale em toda língua: **nunca transformar "funciona como" em "é"**, a menos que a fonte afirme identidade. Para um medidor de estilo, "serve como" é cacoete; para o teste de estatuto, às vezes é a única formulação verdadeira.

## Instalação

**Com o instalador de skills**, que sabe onde cada agente procura (Claude Code, Codex, Cursor, Gemini CLI, Copilot, Windsurf e outros):

```bash
npx skills add Felipsgami/Humanize-Text --agent '*'
```

**Claude Code, como plugin:**

```text
/plugin marketplace add Felipsgami/Humanize-Text
/plugin install humanize-text@humanize-text
```

**À mão**, em qualquer agente que leia `SKILL.md` (Claude Code `~/.claude/skills/`, Codex `~/.agents/skills/`):

```bash
git clone https://github.com/Felipsgami/Humanize-Text ~/.claude/skills/humanize-text
```

**Claude.ai:** baixe o `.zip` do repositório (**Code › Download ZIP**) e envie em *Settings › Capabilities › Skills*.

**Qualquer chat:** cole o [`PROMPT.md`](PROMPT.md) nas instruções de um GPT, de um Gem, de um projeto ou na primeira mensagem. Funciona sem ferramenta nenhuma. Onde o chat roda Python (o ChatGPT roda), envie também o `scripts/scan.py` e os arquivos `lexicon_*.tsv`.

## Uso

```
humanize este texto:
[cole o texto]
```

```
reescreva o rascunho em posts/lancamento.md para publicar
```

```
audite a pasta textos/ e me diga o que não passa, sem editar
```

**Para soar como você:** mande antes do texto dois ou três parágrafos escritos à mão por você, no mesmo gênero.

## O medidor

Python 3.9+, só biblioteca padrão.

```bash
python scripts/scan.py rascunho.md                          # língua e tipo detectados
python scripts/scan.py textos/*.md                          # lote: tabela-resumo
python scripts/scan.py draft.md --lang en --variant uk      # inglês britânico
python scripts/scan.py borrador.md --lang es --variant es-419
python scripts/scan.py статья.md                            # russo, detectado pela escrita
python scripts/scan.py artigo.md --type technical           # regime leve
python scripts/scan.py roteiro.md --dashes zero             # travessão vira regra dura
python scripts/scan.py rascunho.md --json                   # saída para outro programa
python scripts/scan.py --facts ANTES.md DEPOIS.md           # guarda de fatos
python scripts/scan.py --regress ANTES.md DEPOIS.md         # sai com 1 se a reescrita criou cacoete
python scripts/scan.py --clean-invisible IN.md OUT.md       # só quando o autor pede
python scripts/scan.py --validate-lexicon corpus/ --lang pt # recalibrar no seu corpus
python scripts/books.py stats                               # alarme falso nos seus próprios livros
python scripts/blind.py prepare --arm v2 base/ nova/ --out cego/   # teste cego de preferência
```

Saída real no exemplo em inglês:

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

| Veredito | pts/1000 (prosa publicada) | pts/1000 (técnico) | O que fazer |
|---|---|---|---|
| CLEAN | abaixo de 6 | abaixo de 8 | só a conferência dos cinco sobreviventes |
| TOUCH-UP | 6 a 15 | 8 a 20 | editar só os parágrafos carregados, no máximo uns 10% do texto |
| PARTIAL-REWRITE | 15 a 30 | acima de 20 | reescrever os carregados com substância nova |
| REBUILD | acima de 30 | não se aplica | modo B: reescrever a partir da lista de fatos |

**Ponto de partida, não sentença.** Um texto CLEAN pode ser oco; uma pontuação alta pode ser uma pessoa com manias. Se o medidor acusa um texto que você acha bom, ajuste o medidor, não o texto.

## Uma comparação honesta

A skill aprendeu com o [blader/humanizer](https://github.com/blader/humanizer) e com o [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) da Wikipédia, de onde vieram vários cacoetes de segunda ordem, os sinais de 2026 e as regras de mostrar o trabalho, editar só a prosa de um arquivo e deixar texto informal em paz.

| | humanize-text | blader/humanizer |
|---|---|---|
| Línguas | inglês EUA/RU, português, espanhol, francês, alemão; provisórias russo, chinês, hebraico, finlandês, sérvio, tailandês | inglês |
| Escritas não latinas | mantidas, e acompanhadas pela guarda de fatos | não descrito |
| Catálogo | 28 cacoetes, pesos, exceções, regime por gênero | 26 padrões, com marca de "fraco sozinho" |
| Medidor executável | `scan.py`, biblioteca padrão | nenhum; só instruções |
| Calibração do léxico | contado em 47 milhões de palavras de linguagem humana; regra nova só entra contada | baseado no guia da Wikipédia |
| Alarme falso em prosa humana publicada | medido (`books.py`): 92,9% CLEAN | não medido |
| Guarda de fatos | diff automático de números (qualquer sistema de dígitos), datas, DOIs, links, LaTeX, nomes e termos não latinos | instrução de manter toda afirmação |
| Checagem de regressão na reescrita | `--regress`: cacoete novo, ritmo achatado | não descrito |
| Teste de estatuto (analogia, disputa, procedência) | sim | não descrito |
| Modos | três (pesquisa bruta, rascunho, auditoria) | um fluxo de reescrita |
| Mostra o trabalho · só a prosa em arquivo · texto informal em paz | sim · sim · sim | sim · sim · sim |
| Resto de chatbot, campo não preenchido, pontuação chapada (sinais de 2026) | regra dura · regra dura · alerta | não descrito |
| Testes automáticos · CI | 40 · Linux, Windows, macOS | validação do pacote |
| Prompt portátil para qualquer chat | `PROMPT.md` | zip para o Claude.ai e CLI de skills |
| Teste cego publicado | estrutura pronta (`blind.py`), sem resultado publicado ainda | 16 de 16 juízes preferiram a reescrita ([#229](https://github.com/blader/humanizer/issues/229)) |

O humanizer tem uma prova que esta skill ainda não tem: um teste cego publicado. Esta skill vai mais longe quando o texto precisa continuar verdadeiro depois de reescrito, quando não está em inglês ou quando você precisa medir e auditar, e não só reescrever.

## Arquivos

```
humanize-text/
├── SKILL.md                    instruções da skill
├── PROMPT.md                   o método inteiro em um arquivo, para qualquer chat
├── AGENTS.md                   instruções para agentes que trabalham no repositório
├── references/
│   ├── method.md               modos A/B/C, regras de trabalho, leitura do medidor, relatório
│   ├── blacklist-{en,pt-BR,es,fr,de}.md   os 28 cacoetes em cada língua funda
│   ├── languages-provisional.md            russo, chinês, hebraico, finlandês, sérvio, tailandês
│   └── status-check.md         o teste de estatuto
├── scripts/
│   ├── scan.py                 o medidor, a guarda de fatos e a checagem de regressão
│   ├── books.py                alarme falso em livros humanos (só agregados)
│   ├── blind.py                teste cego de preferência em pares
│   └── lexicon_*.tsv           onze léxicos graduados
├── examples/                   os pares de antes e depois acima
├── assets/                     gráficos desenhados por make_charts.py, calibration.json, calibration_books.json
├── tests/test_scan.py          40 testes
├── .claude-plugin/ .codex-plugin/ .cursor-plugin/ .agents/ agents/   manifestos de plugin
└── .github/workflows/tests.yml
```

## Limites

- As línguas provisórias foram contadas em legendas, mas nenhum editor nativo as leu ainda; leia esses textos você mesmo antes de confiar numa pontuação baixa.
- Espanhol, francês e alemão se apoiam em diálogo de filme e série, em parte traduzido, e não em fala nativa espontânea; um corpus do YouTube como o do inglês e do português os deixaria mais firmes.
- O medidor lê estilo e alguns sinais mecânicos; os testes de substância e de estatuto são feitos lendo.
- Nenhum detector, este incluído, prova quem escreveu um texto. A skill não remove marca de procedência nem marca d'água e não serve para disfarçar texto de IA de puramente humano: serve para deixar o texto melhor e verdadeiro.

Skills irmãs: a [Rigorous-Research](https://github.com/Felipsgami/Rigorous-Research) pesquisa na língua de origem do assunto e prova cada afirmação; a [Academic-Review](https://github.com/Felipsgami/Academic-Review) revisa um texto pronto (referências, fatos, estatuto, controvérsias) e usa o medidor e a guarda de fatos desta skill. A Humanize-Text corrige como um texto soa; se ele é verdadeiro, é trabalho das outras duas.

Licença: [MIT](LICENSE).
