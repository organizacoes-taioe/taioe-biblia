# Jó: mapa das fontes (pré-pesquisa de 2026-12-23)

Mapa de Jó (42 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo (branch `jo-base`), dos relatórios dos
quatro grupos (Gregório Magno; latinos corridos; gregos e orientais; passagens e modernos), copiados abaixo e guardados em
`pesquisa/cache/jo/relatorios/` (com o `PEDIDO.md`).

- **Onde estão os textos**: `jo/<ccc>/base/<autor>-<obra>.md`; índice `jo/<ccc>/BASE.md` (`ferramentas/base-indice.py`); em cada
  `base/`, os `_ausentes-<grupo>*.md` e `_pistas-<grupo>*.md`. 994 textos ao todo.
- **Scripts**: `pesquisa/ferramentas/base/jo-{lat,gregos,ori,mod}-*.py`. Módulos: `_jo_comum.py` (Nova Vulgata «Liber Iob», LXX `Job`,
  gravação; sem `KW_LAT`: corta-se pelo lema), `jo-lat-comum.py`, `jo-lat-gregorio-comum.py`, `jo-gregos-comum.py`, `jo-mod-comum.py`.
  Refazer tudo: `jo-tudo.py` (não rodado inteiro; cada script rodou sozinho em 2026-12-23).
- **Numeração**: nossa = NV = hebraico; Vg 40,20–41,25 = hebr. 40,25–41,26, e já antes nossos 40,1-5 = Vg 39,31-35 e 40,6-24 = Vg 40,1-19; a LXX é mais curta. Os cortes automáticos (lema da NV,
  pontuação na LXX) são quase todos **aproximados** (campo «Cobre»): conferir na fonte antes de citar.
- **Principais**: Gregório, *Moralia* (os 42, por lema; o maior volume); Tomás, *Expositio*; Filipe Presbítero; Glosa com Lira;
  Dionísio; Caetano; Pineda; Bruno de Segni; Crisóstomo, *Commentarius* (sem o 41); Olimpiodoro (os 42); Dídimo (1–16); Efrém.
- **Textos por capítulo**: 1: 48 02: 32 03: 31 04: 26 05: 27 06: 27 07: 30 08: 20 09: 30 10: 33 11: 19 12: 21 13: 23 14: 29 15: 25 16: 22 17: 18 18: 15 19: 26 20: 21 21: 26 22: 19 23: 17 24: 21 25: 15 26: 19 27: 23 28: 24 29: 24 30: 21 31: 26 32: 22 33: 20 34: 17 35: 17 36: 17 37: 16 38: 28 39: 21 40: 29 41: 21 42: 28. Mais fracos: 18, 25, 37, 23, 34–36.
- **Ruído**: `medievais-passagens-sobre-iob.md` (grupo mod; ~170 obras, 2 trechos por obra e capítulo) tem muito falso positivo.


## Relatório do grupo LAT-A: Gregório Magno, *Moralia in Iob* (Jó, 42 capítulos), pré-pesquisa de 2026-12-23

Scripts em `pesquisa/ferramentas/base/`: `jo-lat-gregorio.py` (Moralia), `jo-lat-gregorio-pistas.py` (pistas e ausentes), módulo `jo-lat-gregorio-comum.py` (registro). Rodados um por vez, com `systemd-run ... pesado.slice`.
Progresso: `progresso-lat-a.md`; achados: `achados-lat-a.json` (esta pasta). Textos em `jo/<ccc>/base/`.

### Texto cortado

| script | obra e fonte | corte | capítulos |
|---|---|---|---|
| jo-lat-gregorio.py | Gregório Magno, *Moralia in Iob* I–XVI (PL 75, 509–1162; Corpus 21427, https://mlat.uzh.ch/browser/cps_2.GreI.Morali) e XVII–XXXV (PL 76, 9–782; Corpus 8054, .../cps_2.GreI.Morali2); arquivo `gregorio-magno-moralia-in-iob.md` | Migne abre cada seção com o versículo («VERS. N.-- …», «IBID.-- …»); 1145 lemas resolvidos pela Nova Vulgata (`C.lema`), 1126 aceitos (subsequência de capítulos não decrescente; 19 descartados), corte no primeiro lema de cada capítulo; o cabeçalho de cada LIBER (com o sumário) vai com o capítulo seguinte; **carta a Leandro e Praefatio no cap. 1** | 1–42 (todos) |

Tamanho por capítulo (kB; livros das Moralia): 1: 259 (I–II); 2: 99 (III); 3: 183 (IV–V); 4: 86; 5: 132; 6: 125; 7: 90; 8: 63; 9: 111; 10: 65; 11: 81; 12: 70; 13: 44; 14: 52; 15: 49; 16: 43; 17: 28; 18: 41; 19: 78; 20: 61; 21: 55; 22: 45; 23: 33; 24: 73; **25: 13 (o mais curto)**; 26: 46; 27: 72; 28: 143; 29: 119; 30: 123; 31: 184; 32: 54; 33: 129; 34: 145; 35: 50; 36: 140; 37: 89; **38: 315 (o maior; XXVIII–XXX)**; 39: 256; 40: 205; 41: 162; 42: 95.

Pontos a conferir (corte automático):
- O corte começa no primeiro lema reconhecido; em vários capítulos ele é o v. 2–6 (4, 6, 9, 15, 25 etc.), então os versículos iniciais, se Gregório os comenta, podem estar no fim do capítulo anterior (a nota do arquivo avisa). Em 25 só aparecem os vv. 3–6 (Gregório passa depressa por 25,1-2).
- Gregório comenta três sentidos (histórico, alegórico, moral) e repete o versículo; livros I–II e IV–V tratam muito poucos capítulos (Jó 1 ocupa dois livros; Jó 2, um; Jó 3, dois).
- O livro 35 (cap. 42) abre com um *anacephalaeosis* (retomada de toda a obra): fica no cap. 42.
- A numeração dos versículos é da Vulgata; capítulo e versículo foram conferidos pelo lema na NV (hebr. 40,25–41,26 = Vg 40,20–41,25: o cap. 41 começa em «Ecce spes eius frustrabitur eum», Vg 40,28).
- As notas de Migne (remissões bíblicas) ficam no texto; OCR do Corpus bom, com marcas de coluna `[col. NNNN]`.

### Pistas e ausentes

- `_pistas-lat-gregorio` (Moralia): 96 remissões «(Job. N, V)» das notas de Migne a OUTRO capítulo de Jó que o comentado no trecho (Migne só anotou ~100 citações de Jó nas Moralia; as demais citações, sem nota, estão no corpo do texto). Por capítulo: 1: 12, 2: 12, 3: 2, 4: 1, 5: 1, 6: 3, 7: 5, 8: 1, 9: 5, 10: 1, 13: 4, 14: 1, 15: 1, 16: 2, 19: 3, 21: 3, 23: 2, 24: 2, 25: 2, 27: 2, 28: 2, 29: 2, 30: 4, 31: 6, 32: 1, 33: 1, 35: 1, 38: 2, 40: 1, 41: 5, 42: 6 (os demais, 0).
- `_pistas-lat-gregorio-outras`: 33 remissões «(Job. N)» de Migne em *Homiliae in Evangelia* (10), *Homiliae in Ezechielem* (17), *Regula pastoralis* (5) e *Dialogi* (1) (Corpus 8053, 21412, 21435, 8063).
- `_ausentes-lat-gregorio-outras` (cap. 1): **Paterio**, *Liber testimoniorum* (Corpus 8106, PL 79): não tem seção sobre Jó (o prólogo diz que Jó ficou de fora por causa das Moralia). **Odo de Cluny**, *Epitome Moralium* (PL 133) e **Latcheno**, *Egloga de Moralibus in Iob* (CCSL 145): não obtidos (nem no Corpus Corporum nem no cache; busca rápida no archive.org sem resultado); só pista: dependem do texto de Gregório e não foram cortados.

### O que não deu / falhou

- Odo, Latcheno e Paterio-Epitome: sem texto baixado (acima). Outras homilias de Gregório que citam Jó (sem nota de Migne com «Job») não foram varridas; só as remissões das notas.
- Nenhuma falha de rede: tudo veio do cache de outros livros (nada baixado nesta rodada além da NV de Jó, já no cache).

### Contagem por capítulo

Textos: 1 arquivo de Gregório em cada um dos 42 capítulos (total 42). Pistas: ver acima (Moralia 96, outras obras 33). Ausentes: cap. 1 (Paterio, Odo/Latcheno).

### Para a pesquisa dos capítulos

- Gregório é a fonte mais rica em todos os capítulos; para citar, ler a seção do versículo (lema) e a exposição moral (3.º sentido) de cada trecho, e conferir a ordem das seções pelo número de parágrafo da edição (os números 1, 2, 3 correm por livro, não por capítulo de Jó).
- Cap. 1 (primeira seção): a *Epistola* a Leandro e a *Praefatio* trazem o plano da obra, útil para a nota do livro inteiro.
- Cap. 38–41 (Deus responde; Beemot e Leviatã): Gregório dedica 7 livros (XXVIII–XXXIV); o corte do 38 (315 kB) e do 39 (256 kB) é o maior; pode-se subdividir pelos lemas na hora da pesquisa.

## Relatório do grupo LAT-B: comentários corridos latinos menos Gregório, Jó (42 capítulos), pré-pesquisa de 2026-12-23

Scripts em `pesquisa/ferramentas/base/jo-lat-*.py` (módulo do grupo `jo-lat-comum.py`: `registrar`, `cortar_vocab`, `por_capitulo`; usam `_jo_comum.py`; `cortar_ocr` de `2mc-lat-comum.py` só testado no Dionísio e descartado): tomas, agostinho-adnotationes, glosa, dionisio, caetano, bruno-segni, pedro-blois, pineda, filipe, pistas (10 scripts, rodados um por vez).
Progresso: `progresso-lat-b.md` (tomas e dionisio aparecem repetidos: foram rodados mais de uma vez); achados: `achados-lat-b.json` (esta pasta). Textos em `jo/<ccc>/base/`.
Cada obra grava seus `_ausentes-lat-b-<obra>.md`; `_pistas-lat-b-pistas.md` e `_ausentes-lat-b-pistas.md` ficam no cap. 1 e valem para o livro todo.
**Corpus Corporum (mlat.uzh.ch) fora do ar o dia todo** (sem resposta na porta; Wayback sem cópia): tudo veio do archive.org, do augustinus.it, do Corpus Thomisticum e do Documenta Catholica Omnia (DCO).

### Textos cortados

| script | obra e fonte | corte | caps | fracos / avisos |
|---|---|---|---|---|
| jo-lat-tomas.py | Tomás de Aquino, *Expositio super Iob ad litteram* (Corpus Thomisticum, ed. Leonina; `cio00…cio42.html`) | exato, pelo título «Super Iob, cap. N» do próprio Corpus (numeração da Vg; prólogo no cap. 1) | 1–42 | texto limpo; cap. 25 curto (4,6 mil caracteres); conferir 40–41 (Vg ≠ NV) |
| jo-lat-agostinho-adnotationes.py | Agostinho, *Annotationes (Adnotationes) in Iob* (PL 34, 825–886; augustinus.it) | exato: cada nota vem «N. (cap, vv)» | 1–39 | obra breve de fichas, numeração da Vetus Latina; sem 40–42 (`_ausentes-lat-b-agostinho`) |
| jo-lat-glosa.py | Glossa ordinária com a Postilla de Lira (Veneza 1603, t. 3; OCR archive.org `bibliorumsacroru03strauoft`, l. 412–62623) | cabeçalhos de página «Cap. N» do OCR; caps. 2, 3, 25, 38 fixados à mão | 1–42 | OCR ruim, colunas misturadas, ±1 página; o t. 4 usado em II Macabeus não tem Jó; PL 113 não usada |
| jo-lat-dionisio.py | Dionísio Cartuxo, *Enarratio in Iob* (Colônia 1551; OCR `bub_gb_5Y9z9osxBkQC`, cache `esdras`, l. 3308–26404) | vocabulário da NV + DP (blocos de 40 linhas); aproximado | 1–42 | OCR muito ruim; cap. 1 leva o Prooemium e os artigos introdutórios (2040 linhas), cap. 42 o fecho (1938), cap. 25 só 40 linhas; ±1–2 caps. |
| jo-lat-caetano.py | Caetano, *In librum Iob commentarii* (Roma, Blado, 1535; OCR `bub_gb_U8le5EYU6b0C`) | vocabulário da NV + DP; aproximado | 1, 3–17, 19–24, 26–42 | **sem trecho próprio nos caps. 2 (está no 1), 18 (talvez no 17) e 25 (talvez no 24)**; tradução latina própria «iuxta hebraicam veritatem», OCR ruim; apêndice «Responsio» fora |
| jo-lat-bruno-segni.py | Bruno de Segni, *Expositio in Iob* (PL 164, 551–696; OCR `patrologiaecur164mign`) | títulos «CAPUT N» do OCR; 8 perdidos (3, 11, 20, 21, 25, 29, 31, 33) pelo lema da NV | 1–42 | texto razoável; cap. 1 leva a Admonitio de Marchesi e o prefácio (586 linhas); cap. 25 curto |
| jo-lat-pedro-blois.py | Pedro de Blois, *Compendium in Iob* (PL 207, 795–826; OCR `patrologiaecursu0207mign`) | só os títulos «Cap. I», «Cap. III», «Cap. XLII»; o cap. 2 é o fim do trecho do cap. 1 (corte aproximado) | 1, 2, 3, 42 | resumo da vida de Jó ao rei Henrique II, não comentário corrido; 4–41 em `_ausentes-lat-b-blois` |
| jo-lat-pineda.py | Juan de Pineda, *Commentariorum in Iob libri tredecim* (ed. 1619; `bub_gb_0gRiGtnuTOAC` = Tomus prior, caps. 1–17; `bub_gb_aoKGUDp52ocC` = Tomus posterior, 18–42) | vocabulário da NV + DP (blocos de 150 linhas); aproximado | 1–24, 26–42 | **imenso** (2 a 14 mil linhas por capítulo; cap. 1 = 14 mil); OCR de duas colunas muito ruim; sem trecho próprio no cap. 25; os 13 «livros» não coincidem com os capítulos; o prefácio geral do Tomus prior (l. 340–18799) não cortado |
| jo-lat-filipe.py | Filipe Presbítero, *Commentarii in librum Iob* (PL 26, 619–802; PDF em imagem do DCO, **OCR local** com tesseract inglês) | vocabulário da NV + título «CAPUT» mais próximo (±90 linhas); prólogo no cap. 1 | 1–42 | OCR de duas colunas intercaladas, letras trocadas; col. exata da PL a conferir; cap. 2 curto (60 linhas), 38 e 39 longos (1398 e 1065) |

### Pistas e ausentes (`_ausentes-lat-b-pistas`, `_pistas-lat-b-pistas`, cap. 1)

- **Lápide não comentou Jó** (nem os Salmos); o t. II de Lyon (Josué a Macabeus) não o traz; afirmação geral dos manuais, conferir na edição de Antuérpia.
- Hugo de São Vítor: nada sobre Jó (as *Adnotationes elucidatoriae* da PL 175 são só do Pentateuco; conferido).
- **Hugo de São Caro**, *Postilla in Iob*: tomo da ed. Lyon 1645/1669 não achado no archive.org (só os tomos 4 e 6). Sem texto.
- **Alberto Magno**, *Super Iob* (ed. Weiss 1904; Colônia t. XVIII): sem edição em domínio público online; o Borgnet t. XVIII traz *De muliere forti*, Threni, Baruch e Daniel, sem Jó. Sem texto.
- Só pista (não vai ao site): Juliano de Eclano, *Expositio libri Iob* (CCSL 88, com direitos) e o anônimo ariano (PG 17; ed. Hagedorn). Odo, Latcheno, Patério: lat-a. Nicolau de Lira vem dentro da Glossa de 1603.
- Não verificados: Stephen Langton, Pedro Cantor; Dionísio e Pineda são bom índice de fontes antigas e modernas dos caps. 4–37.

### O que não deu / falhou

- **Corpus Corporum fora do ar**: por isso a Glossa da PL 113 não foi baixada, e Bruno de Segni, Pedro de Blois e Filipe vieram de OCR (PL 164 e 207 do archive.org; PL 26 do DCO).
- Os 4 textos de OCR de impresso do séc. XVI (Dionísio, Caetano, Pineda, Glossa) têm corte aproximado (as traduções latinas e os artigos próprios não coincidem com os capítulos); conferir cada fronteira na imagem antes de citar.
- Caetano e Pineda: sem trecho próprio em alguns capítulos (acima); nesses casos o capítulo ausente está embutido no vizinho.
- Nenhuma falha de rede, exceto o Corpus Corporum e um erro 500 passageiro do archive.org.

### Contagem por capítulo (textos latinos lat-b)

Caps. 1 e 3: 9 textos; a maioria dos demais: 8; caps. 18, 40 e 41: 7; cap. 25: 6. Tomás e Filipe, Glossa, Dionísio, Bruno nos 42; Pineda em 41; Caetano em 39; Agostinho em 39 (1–39); Pedro de Blois em 4 (1, 2, 3, 42). Total: 333 textos latinos.

### Para a pesquisa dos capítulos

- Os comentários mais úteis e legíveis: **Tomás** (literal, limpo), **Bruno de Segni** (versículo a versículo, alegórico-moral) e **Agostinho** (notas curtas, só 1–39). Filipe é alegórico e longo; Glossa/Lira (OCR) traz a Postilla literal de Lira.
- Pineda é uma mina (cada capítulo com colóquios e «certamina») mas o OCR exige ler na imagem; Dionísio e Caetano idem.
- Numeração: capítulos iguais em hebraico, NV e Vg; versículos da Vg diferem no fim (hebr. 40,25–41,26 = Vg 40,20–41,25). Agostinho cita pela Vetus Latina.
- Fracos: caps. 25 e 2, 18 (Caetano), 40–42 (Agostinho não tem), e os caps. 4–41 de Pedro de Blois.

## Relatório gregos/orientais, Jó (grupos `gregos` e `ori`)

Numeração: os Padres gregos citam pela LXX (Rahlfs); os cortes por capítulo seguem os capítulos 1–42 da LXX, que coincidem com os do hebraico (NV) salvo no fim (LXX 40,25–32 e 41 = hebr. 40,25–41,26; conferir caso a caso). Tudo o que não é por marca do próprio texto é aproximado (LXX, 4-gramas, DP monótono).

### Textos cortados por capítulo (`pesquisa/jo/<ccc>/base/`)

| Script | Obra | Arquivo | Caps | Corte |
|---|---|---|---|---|
| jo-gregos-crisostomo | Crisóstomo, *Commentarius in Iob* (Hagedorn, PTA 35, 1990; texto digital com marcas «cap,v» da LXX) | `crisostomo-comm-iob.md` | 1–40, 42 (sem 41: o comentário não tem marca de cap. 41) | pelas marcas do texto (seguro); prefácio no cap. 1; edição moderna: citação curta |
| jo-gregos-crisostomo | Crisóstomo (atribuído), *Fragmenta in Iob* (PG 64, 505–656; catena) | `crisostomo-fragm-iob.md` | 1–10, 12–16, 19, 20, 23, 26, 29–32, 35, 38–40, 42 | pela LXX (aproximado) |
| jo-gregos-olimpiodoro | Olimpiodoro de Alexandria, *Commentarii in Iob* (PG 93, 13–470; Hagedorn, PTA 24) | `olimpiodoro-comm-iob.md` | 1–42 | pela LXX (aproximado; bem conferido em Jó 20); edição moderna: citação curta |
| jo-gregos-didimo | Dídimo, o Cego, *In Iob* (papiros de Tura; Henrichs, PTA) | `didimo-comm-iob-tura.md` | 1–16 (o papiro só vai até aí) | pela LXX (aproximado); edição moderna: citação curta |
| jo-gregos-didimo | Dídimo, fragmentos de catena (PG 39, 1119–1154) | `didimo-iob-catena.md` | 1–4, 6–16, 21 | pelas marcas «ΚΕΦ.» |
| jo-gregos-origenes | Orígenes, *Enarrationes in Iob* (PG 17, 57–106; catena) | `origenes-enarr-iob.md` | 1–3, 19–24, 27–29, 32, 35, 40–42 | pelas marcas «ΚΕΦ.» |
| jo-gregos-origenes | Orígenes (atribuído), *Homiliae in Iob* (PG 12; catena) | `origenes-hom-iob.md` | 1, 2, 7, 10, 12–16, 19–24, 27–35, 38–42 | pelas marcas «Κεφ.» |
| jo-gregos-atanasio | Atanásio, *Scholia in Iob* (PG 27, 1344–1348) | `atanasio-scholia-iob.md` | 1, 4, 9 | pela LXX |
| jo-gregos-citacoes | Passagens que citam a LXX de Jó em ~530 obras da PG do cache (Crisóstomo, Basílio, Atanásio, Nisseno, Nazianzeno, Cirilo, Teodoreto, Damasceno, Eusébio, Orígenes, Dídimo, Clemente, Epifânio, Constituições Apostólicas, Hesíquio etc.) | `<autor>-passagens.md` (129 arquivos, 20 autores) | 34 capítulos (sem 13, 16–18, 23, 25, 34, 37) | região = ≥5 4-gramas da LXX num intervalo de 40 palavras; contexto de ~700 caracteres |
| jo-ori-efrem | Efrém (atribuído), *In librum Iob Explanatio* (Assemani, Roma 1740, t. II; OCR do archive.org, latim) | `efrem-in-iob.md` | 1–42 (mas só 10 âncoras: caps. 1, 2, 3, 5, 14, 16, 26, 29, 32, 34; o mesmo trecho serve ao intervalo entre âncoras, dito no arquivo) | por lema da Vulgata; muito aproximado |
| jo-ori-siriaco | Dionísio bar Salibi, *Comentário a Jó* (Digital Syriac Corpus 233) | `dionisio-bar-salibi-iob.md` (cap. 1) | livro inteiro no cap. 1 | `Uso: só pista (fora da comunhão com Roma; não vai ao site)` |

Capítulos de `passagens` por autor: Damasceno 25 (*Sacra parallela* etc.), Eusébio 13, Didimo (Salmos, Zacarias etc.) 14, Crisóstomo 10, Basílio 10, Cirilo de Alexandria 9, Orígenes 8, Epifânio 5, Clemente 5, Cirilo de Jerusalém 5, Teodoreto 4, Const. Apostólicas 4, Atanásio 4, Nisseno 3, Hesíquio 2, Nazianzeno 1, Justino 1, pseudo-Macário 1, Evágrio 1 (`Uso: só pista`: condenado em 553).

### Pistas e ausentes (`_pistas-gregos-*.md`, `_pistas-ori-siriaco.md`, cap. 1)

- **Catena grega de Nicetas de Heracleia (Júnio, Londres 1637)**: três scans no archive.org (`bub_gb_foIYWSkcYzMC`, `bub_gb_qxkxbvXdpTUC`, `bub_gb_Hlz1LR_j4T0C`), mas o OCR lê o grego como lixo e as legendas de capítulo saem trocadas: **não deu para cortar por capítulo**. Os fragmentos de Orígenes e Dídimo que a catena traz já estão em `origenes-*` e `didimo-iob-catena` (PG 17 e 39).
- Polícrônio, Zacarias, Ecumênio, Olimpiodoro na catena, e a catena moderna de Hagedorn (PTA, com direitos): sem texto digital livre.
- **Hesíquio de Jerusalém**: comentário só em armênio, em tradução moderna: não baixado (no grego, nenhuma homilia sobre Jó no PG 93).
- **Juliano ariano** e o «Anônimo ariano» do PG 17: só pista, não baixados. **Teodoro de Mopsuéstia**: só fragmentos de catena. Teodoreto e Cirilo de Alexandria: sem comentário a Jó.
- Crisóstomo, *De patientia* 1 e 2 (PG 60, 723 e 729; espúrios): só citam Jó de passagem. Atanásio, *Sermo de patientia*: uma menção.
- 45 obras do cache que nomeiam Jó ≥ 6 vezes (a mais alta, as *Eclogae ex diversis homiliis* de Crisóstomo, 47×), listadas em `_pistas-gregos-catena.md` para a pesquisa do capítulo varrer à mão.
- Siríacos (`_pistas-ori-siriaco.md`): 38 textos do Digital Syriac Corpus nomeiam Jó (por nome, sem capítulo; o corpus não traz a Peshitta de Jó). Os de fora da comunhão (Dionísio bar Salibi, Narsai, Filoxeno, Isaac de Nínive, Bar Hebreu, Moisés bar Kefa, Antão de Tagrit, Crônica de Zuqnin) levam «SÓ PISTA». Afraates, Jacó de Sarug e Efrém (hinos de Nisibis e da Natividade) nomeiam Jó de passagem.
- Não comentam Jó (confirmado): Basílio, Gregório de Nissa, Gregório de Nazianzo, Teodoreto, Cirilo de Alexandria (só passagens).

### O que falhou ou ficou fraco

- Catena de Júnio (acima) e Hesíquio armênio: sem texto utilizável.
- **Efrém**: o latim de Assemani quase não coincide com a Vulgata, e as legendas «CAP.» do OCR são ilegíveis; só 10 âncoras confiáveis; entre elas o mesmo trecho vai a todos os capítulos do intervalo (a nota de cada arquivo diz qual). Conferir nas imagens do archive.org (`assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-2`).
- Crisóstomo, *Commentarius*: o texto digital não tem marca para o cap. 41 (o comentário a Leviatã vai até o cap. 40 e salta ao 42).
- Os cortes por LXX (Olimpiodoro, Dídimo-Tura, Fragmenta, Atanásio) são aproximados; o `conferir_caps` não achou capítulo suspeito. Obras modernas (Hagedorn, Henrichs) vão como citação curta.
- As `passagens` incluem paralelos de Salmos e Provérbios e falsos positivos possíveis; a atribuição de autor de ~10 obras `g-*` do cache foi por título (a conferir).
- Corpus Corporum e khazarzar estavam no ar; nenhum Wayback foi preciso.

### Contagem de arquivos por capítulo (gregos, sem orientais; inclui `passagens`)

1:30; 2:20; 3:16; 4:14; 5:14; 6:14; 7:16; 8:9; 9:16; 10:18; 11:8; 12:9; 13:10; 14:16; 15:13; 16:9; 17:5; 18:5; 19:12; 20:9; 21:14; 22:7; 23:6; 24:9; 25:6; 26:7; 27:11; 28:12; 29:13; 30:9; 31:15; 32:11; 33:9; 34:6; 35:6; 36:4; 37:4; 38:16; 39:9; 40:18; 41:11; 42:14 (total 480).

Orientais por capítulo: 1 com 3 arquivos (Efrém, Dionísio bar Salibi, `_pistas-ori-siriaco.md`), os demais com 1 (Efrém, trecho compartilhado).

Capítulos fracos (menos de 5 arquivos de gregos): 36 e 37 (só Crisóstomo, Olimpiodoro e passagens esparsas). Sempre há, em todos os 42, ao menos um comentário corrido (Olimpiodoro e Crisóstomo, exceto Crisóstomo no 41).

Scripts: `jo-gregos-{comum,crisostomo,olimpiodoro,didimo,origenes,atanasio,citacoes,catena}.py` e `jo-ori-{efrem,siriaco}.py` em `pesquisa/ferramentas/base/` (refazer na ordem que se quiser; `comum` é módulo auxiliar). Progresso: `progresso-gregos.md`, `progresso-ori.md`; `achados-gregos.json`, `achados-ori.json`.

## Relatório do grupo `mod` (Jó), 2026-12-23

Scripts em `pesquisa/ferramentas/base/jo-mod-*.py` (módulo comum `jo-mod-comum.py`); saídas em `pesquisa/jo/<ccc>/base/`; progresso em `progresso-mod.md` e `achados-mod.json`.
Método (todos os cortes de latim PL): parágrafo que traz citação de Migne «(Job. N, v)» (nota ou texto) ou 7 palavras seguidas da Nova Vulgata de Jó que só ocorrem num capítulo. **Cortes APROXIMADOS**: o capítulo pode errar e há ruído (sobretudo `medievais`). Não há palavras-chave (em Jó o nome do livro aparece em todo lugar). Numeração de Migne = Vulgata = nossa até 40,19; depois hebr. 40,25–41,26 = Vg 40,20–41,25. Nada foi traduzido nem escolhido; nada commitado; `base-indice.py` não rodado.

### Textos cortados (arquivo em `base/`)
| script | arquivo | caps | trechos |
|---|---|---|---|
| jo-mod-ambrosio | `ambrosio-passagens-sobre-iob.md` (De officiis, Cartas, Expositio Lucae, De bono mortis etc.) | 32 caps (1–10, 13–22, 24, 26–29, 31, 33, 38–42) | 198 |
| jo-mod-ambrosio | `ambrosio-de-interpellatione-iob-et-david.md` (PL 14, 797–850, obra dedicada a Jó; só os parágrafos com nota de Migne «Job.» ou frase da Vulgata) | 21 caps (2–7, 9, 10, 13–17, 19–21, 24, 26–28, 39) | 56 |
| jo-mod-zenao | `zenao-tratado-15-de-job.md` (Tractatus I, 15, inteiro, PL 11, 440–): gira em Jó 1–2; tudo no cap. 1 (as notas de Migne só citam Jó 1; ler o fim também para Jó 2,7); pista no cap. 2 | 1 | 8 blocos |
| jo-mod-zenao | `zenao-tratado-6-de-patientia.md` (Jó como exemplo) | 1 | 2 blocos |
| jo-mod-zenao | `maximo-de-turim-passagens-sobre-iob.md` (Máximo e pseudo-Máximo) | 1, 2, 7 | 3 |
| jo-mod-jeronimo | `jeronimo-passagens-sobre-iob.md` (cartas, comentários aos profetas, Adv. Iovinianum etc.; sem o «Commentarius in Iob», que é do pseudo-Jerônimo: lat-b) | 31 caps | 175 |
| jo-mod-agostinho | `agostinho-passagens-sobre-iob.md` (Enarrationes in Psalmos, De civ. Dei, Epistolae, Sermones, Contra Iulianum etc.; as Adnotationes são do lat-b) | 25 caps | 261 |
| jo-mod-padres | `padres-passagens-sobre-iob.md` (Tertuliano, Cipriano, Hilário, Cassiano, Leão, Crisólogo, Fulgêncio, Cassiodoro, Isidoro, Cesário…) | 36 caps | 241 |
| jo-mod-bernardo | `bernardo-passagens-sobre-iob.md` (145 sermões/cartas, PL 182–184, varridos por idno 11186–11330) | 31 caps | 145 |
| jo-mod-medievais | `medievais-passagens-sobre-iob.md` (Beda, Alcuíno, Rábano, Pedro Damião, Ruperto, Hugo de S. Vítor, Honório, Hildeberto, Gerhoh, Pedro Cantor, Pedro de Blois etc.; ~170 obras, 2 trechos por obra e capítulo) | 42 caps | 1416 (RUÍDO provável; 22 MB no total em `jo/`) |
| jo-mod-poetas | `poetas-passagens-sobre-iob.md` (Prudêncio, Dracôncio, Sedúlio, Venâncio, Paulino, Aldelmo) | 3, 6, 9, 10, 16, 19, 30, 36, 37 | 19 |
| jo-mod-escriva | `escriva-pontos-que-citam-iob.md` (12 citações do índice bíblico: Camino 306; Forja 105, 429; Amigos de Dios 57, 104, 217, 305; En diálogo 36, 89; Cartas I nn. 4, 19, 33; espanhol, link, autorizado pelo Opus Dei) | 1, 5, 7, 10, 22 | 12 pontos |
| jo-mod-liturgia | `liturgia.md` (Lecionário 1981: Jó 1; 3; 9; 19,21-27; 38 e 40; 42 na 26.ª semana, ano par, e Jó 7 e 38 nos 5.º e 12.º domingos B; Matutino dos Defuntos: nove lições de Jó, indicação da tradição, A CONFERIR; texto latino da Nova Vulgata) | 1, 3, 7, 9, 10, 13, 14, 17, 19, 38, 40, 42 | 12 arquivos |
| jo-mod-catecismo | `catecismo.md` (citação curta, texto pt-PT em cache: nn. com «(Job 12,10)», «(Job 36,26)», «(Job 42,2)») | 12, 36, 42 | 3 |
| jo-mod-papas | `joao-paulo-ii-salvifici-doloris-10.md` (cap. 1) e `-11.md` (cap. 42): citação curta de *Salvifici doloris* 10–11 | 1, 42 | 2 |

### Pistas (sem corte)
- Suma de Santo Tomás (`jo-mod-suma`): 118 citações «Iob N, v» em 32 capítulos, uma linha por peça em `_pistas-mod-suma.md` (rótulo, versículo, contexto, link do Corpus Thomisticum); mais pistas em `_pistas-mod-catecismo.md` (4 notas de rodapé do Catecismo) e `_pistas-mod-papas.md` (SD 12 e notas a Jó 16,13; 19,25-26; 30,27 nos caps. 1, 19 e 30).
- Zenão: pista no cap. 2 (o tratado XV todo está no arquivo do cap. 1). Jerônimo: pista no cap. 1 (prólogo da Vulgata de Jó, PL 28). Escriva: 1 menção por nome sem citação formal (`_pistas-mod-escriva.md`).
- Siríacos fora da comunhão e hereges: não entram neste grupo.

### Quem não comenta / ausentes
`_ausentes-mod-<obra>.md` em cada capítulo sem passagem. Sem passagem em nenhum capítulo: **nenhum** grupo; capítulos mais fracos do `mod`: Jó 35 (só 1 arquivo), 11, 23 (2 cada), 33 (3). Ambrósio, *De interpellatione*: só entram os parágrafos com nota de Migne «Job.» ou frase da Vulgata; os caps. sem arquivo dele (1, 8, 11, 12, 18, 22, 23, 25…) podem ter trecho sem citação explícita: ler a obra (https://mlat.uzh.ch/browser/cps_2.AmbMed.DeInJoE).
Zenão, Máximo, Bernardo e a Suma são curtos em Jó (Zenão só trata Jó 1–2). Gregório (outras obras, homilias) e as *Moralia* resumidas: grupo lat-a.

### O que falhou ou não foi feito
- **Liturgia das Horas** (Ofício das Leituras de Jó, semanas do Tempo Comum, Ofício dos Defuntos pós-conciliar) NÃO varrida; as nove lições do Matutino e o «Credo quod Redemptor» / «Parce mihi, Domine» vão por indicação da tradição, sem conferir em edição.
- Missa pelos defuntos (Lecionário: Jó 19,1.23-27a; 14,1-6 etc.): só indicação (extras nos caps. 14 e 19).
- Papas: só *Salvifici doloris* 10–11 (citação curta). Não varridos: Bento XVI, Francisco, Leão XIV, João XXIII, Gregório Magno como papa (lat-a), Leão Magno em Jó (os sermões estão em `padres`).
- São Josemaria: só as 12 citações do índice do escriva.org (os 4546 pontos baixados foram varridos por «Job»: 1 menção a mais); o site inteiro não.
- Santo Tomás: a *Expositio super Iob* é do lat-b; a Suma foi só como pista.
- Poetas: pouco rende em verso (as paráfrases não casam com a Vulgata); Dracôncio (*De Deo*) e Prudêncio merecem leitura direta.
- Agostinho: sermões e cartas por citação de Migne e Vulgata; trechos que comentam Jó sem citar o versículo ficam de fora (conferir *Epistolae* e sermões sobre a paciência). Jerônimo e Ambrósio idem.
- Não foi feito: Boaventura, Lombardo (*Sententiae*), Belarmino, Francisco de Sales, Ligório (não estão no Corpus Corporum); os 4-gramas de Jó 1 e 2 se repetem e o corte pela Vulgata ignora esses capítulos (ficam só as citações explícitas).
- O texto de Máximo/pseudo-Máximo e Isidoro foi cortado só por citação/frase (as *Allegoriae* de Isidoro citam Jó sem número; conferir `padres-passagens-sobre-iob.md`, Isidoro).
- Nenhum site fora do ar nesta rodada (Corpus Corporum, vatican.va, catholic-resources.org, corpusthomisticum responderam). Os 145 sermões de Bernardo e os ~170 medievais vieram quase todos do cache de outros livros.

### Contagem por capítulo (arquivos `base/` do grupo `mod`)
1: 13, 2: 8, 3: 9, 4: 7, 5: 7, 6: 8, 7: 10, 8: 4, 9: 9, 10: 10, 11: 2, 12: 4, 13: 7, 14: 8, 15: 7, 16: 6, 17: 6, 18: 4, 19: 9, 20: 5, 21: 7, 22: 4, 23: 2, 24: 6, 25: 5, 26: 5, 27: 5, 28: 7, 29: 6, 30: 5, 31: 6, 32: 5, 33: 3, 34: 4, 35: 1, 36: 4, 37: 4, 38: 7, 39: 6, 40: 7, 41: 5, 42: 8 (total 255; mais as pistas).
