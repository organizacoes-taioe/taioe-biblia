# Josué: mapa das fontes (pré-pesquisa de 2026-11-28)

Mapa do livro de Josué (24 capítulos) para a pesquisa de cada capítulo. Feito antes do primeiro capítulo, a pedido do Gere
(«faça o próximo livro da Bíblia todo», 28/11/2026).

- **Onde estão os textos**: `josue/<ccc>/base/<autor>-<obra>.md` (cabeçalho do `COMO-PESQUISAR.md`); o índice de cada capítulo é
  `josue/<ccc>/BASE.md` (gerado por `ferramentas/base-indice.py`). Em cada `base/`, os `_ausentes-<grupo>.md` (quem se conferiu que
  não comenta) e os `_pistas-<grupo>.md` (onde ainda procurar). O que veio de outros livros e capítulos: `josue/proximos.md`.
- **Como refazer**: `systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-tudo.py`
  roda os 22 scripts `js-*.py` e o `base-indice.py --todos`. Cada script baixa uma vez para `pesquisa/cache/josue/` (fora do git, no D:;
  os PDFs são apagados depois de extraídos, fica o `.txt`); o módulo comum é `_josue_comum.py` (Corpus Corporum, `pdftotext`, Nova
  Vulgata e LXX de Josué para achar o capítulo de um trecho, gravação). O `js-mod-pistas.py` precisa de `baixar` antes de `gravar`.
- **A pré-pesquisa só baixa e corta**: não traduz nem escolhe.

## 1. Numeração

Nova Vulgata = hebraico = Vulgata de Jerônimo nos 24 capítulos. A LXX (que Orígenes, Teodoreto, Procópio e Cirilo seguem) põe Js 8,30-35
depois de 9,2 («Jos 9,2a-f»), ordena 19,47-48 de outro modo e acrescenta 21,42a-d (as facas de pedra no sepulcro de Josué), 24,31a e
24,33a-b. Orígenes, H26, §§ 1–2, comenta esse acréscimo (está em Js 24).

## 2. Quantos textos por capítulo

330 textos (125 orientais). Fracos: **Js 12** (6), **Js 20** (5), **Js 23** (5); médios: Js 16, 17, 18 (10), 13, 15, 22 (11).
Nenhum Padre comenta de propósito Js 12, 20 e 23: ali há Lápide, Rábano, o Onomástico de Jerônimo (12 e 20), Efrém (12, 20),
Agostinho (*Locutiones*; *Quaestiones* em 23) e Teodoreto (23).

| Js | textos | orientais | | Js | textos | orientais | | Js | textos | orientais |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 19 | 6 | | 9 | 15 | 5 | | 17 | 10 | 3 |
| 2 | 19 | 7 | | 10 | 19 | 7 | | 18 | 10 | 3 |
| 3 | 18 | 4 | | 11 | 15 | 5 | | 19 | 12 | 5 |
| 4 | 15 | 4 | | 12 | 6 | 1 | | 20 | 5 | 1 |
| 5 | 22 | 8 | | 13 | 11 | 4 | | 21 | 14 | 6 |
| 6 | 19 | 7 | | 14 | 15 | 6 | | 22 | 11 | 5 |
| 7 | 17 | 6 | | 15 | 11 | 5 | | 23 | 5 | 1 |
| 8 | 17 | 7 | | 16 | 10 | 2 | | 24 | 15 | 7 |

## 3. As obras

### 3.1 Latinos (Corpus Corporum, salvo indicação)

| Obra | O que é e como se divide → Js NV | Edição | Fonte | Script | base/ |
|---|---|---|---|---|---|
| **Orígenes**, *Homiliae in Iesu Nave* (Rufino) | 26 homilias (tabela 4.1); sem homilia sobre Js 12, 20, 23 | GCS 30 (Baehrens 1921), pp. 286–~470; PG 12 | https://archive.org/details/origenes-werke.-bd-7-1921 (OCR `_djvu.txt`, posições 838361–1304100) | `js-lat-origenes.py` | 21: Js 1–11, 13–19, 21, 22, 24 |
| **Santo Agostinho**, *Quaestiones in Heptateuchum* VI | 30 questões; q. → Js: 1–2→1; 3→3; 4–5→4; 6–7→5; 8–9→7; 10–11→8; 12–13→9; 14–15→10; 16–18→11; 19→16; 20→19; 21–22→21; 23→22; 24→23; 25–30→24 | PL 34, 775 ss.; CSEL 28/2 | texto 7312 | `js-lat-agostinho.py` | 15 |
| **Santo Agostinho**, *Locutiones in Heptateuchum* VI | notas de gramática da Vetus Latina; «[Ib. 21.]» sem capítulo continua no último citado | PL 34, 537 ss. | texto 7311 | `js-lat-agostinho.py` | 17 |
| Agostinho em outras obras (só pistas) | *Contra Faustum* XII e XVI, 19–20; *De civ. Dei* XVI, 43 e XVIII; *Enarrationes* (86, 4–5: Raab); Sermões (352, 4, PL 39, 1553–1554); Cartas | PL 33–42 | textos 7432, 21364, 7329, 21385, 7334, 7335, 7342, 21440, 7300 | `js-lat-agostinho-outras.py` | `_pistas-agostinho-outras.md`, 46 linhas em Js 1–6, 10, 15, 18, 22, 24 |
| **Santo Isidoro**, *Quaestiones in VT*, In Iosue | 18 capítulos alegóricos próprios, sem referência de Migne; corte por assunto (tabela 4.2) | PL 83, 371–380 | texto 21433 | `js-lat-isidoro.py` | 18: Js 1–14, 16–18, 21 |
| **pseudo-Beda**, *Quaestiones super librum Iesu Nave* | cópia de Isidoro, os mesmos 18 capítulos | PL 93, 417 ss. | texto 8486 | `js-lat-pseudobeda.py` | 18 |
| **Rábano Mauro**, *Commentaria in librum Iosue* | 3 livros (I = Js 1–8; II = 9–12; III = 13–24), versículo a versículo, com Orígenes/Rufino («Ex Adamantio»), Agostinho, Isidoro, Gregório; corte pelos lemas «[n]« … »» na NV, conferido com as notas «(CAP. X.)» de Migne | PL 108, 1001–1108 | texto 8894 | `js-lat-rabano.py` | 24: Js 1–24 (365 KB) |
| **Ruperto de Deutz**, *De Trinitate*, In librum Iosue | 23 capítulos curtos: I–IX → 1; X–XII → 2; XIII → 3; XIV → 4; XV–XVIII → 5; XIX–XX → 6; XXI → 7; XXII → 10; XXIII (a partilha) → 13, 14, 18 (aproximado) | PL 167, 999–1024 | texto 10873 | `js-lat-ruperto.py` | 11 |
| **Paterius** (Gregório Magno), *Liber testimoniorum* | só 2 excertos, no fim do livro V: Js 15,19 (Axa: as duas compunções, *Diálogos* III) e Js 16,10 (*Moralia* IV) | PL 79, 783–786 | texto 8106 | `js-lat-paterio.py` | 2: Js 15, 16 |
| **Santo Hilário**, *Tractatus mysteriorum* II, 5–10 («De Iesu Naue») | §§ 5–6 → 1; § 6 → 3, 4, 5; § 7 → 3; §§ 8–10 → 2, 6 (aproximado) | CSEL 65 (Feder 1916), pp. 32–36 | https://archive.org/details/CSEL65 | `js-lat-hilario.py` | 6: Js 1–6 |
| Pseudo-Agostinho (provável **São Cesário de Arles**), *Sermones suppositii de Scripturis* XXXIV e XXXV | S34 → 1; S35 §1 → 1 e 3, §2 → 2, §3 → 4, §4 → 3, §§5–6 → 6 | PL 39, Appendix | texto 7338 | `js-lat-cesario.py` | 5: Js 1, 2, 3, 4, 6 |
| **Santo Ambrósio** (passagens) | sem comentário a Josué; parágrafos de *In Lucam*, *De fide*, *De officiis*, *De virginibus*, *De Spiritu Sancto*; por palavra-chave (aproximado) | PL 15–16 | Corpus | `js-lat-ambrosio.py` | 8: Js 1, 2, 3, 5, 6, 7, 9, 10 |
| **São Jerônimo** (passagens e Onomástico) | Ep. 22, 53, 55, 108; *Adv. Iov.* I, 21–22 e II; *Dial. c. Pelag.* II, 37; *In Matth.*; e *De situ et nominibus locorum* («De libro Iesu»: 435 entradas, 139 atribuídas pelo nome do lugar) | PL 22–26; PL 23 (texto 7154) | Corpus | `js-lat-jeronimo.py` | 16 + 17 |
| Hugo de São Vítor (passagens) | sem comentário a Josué; *Adnotationes* (Dt 27, o altar de Ebal → Js 8) e *De sacramentis* (circuncisão → Js 5). Beda autêntico não comentou Josué | PL 175–176 | Corpus | `js-lat-hugo-beda.py` | 2 |
| **Cornélio a Lápide**, *Commentaria in Iosue* | 24 capítulos, cada um com SYNOPSIS e comentário versículo a versículo | ed. **Lyon** (Pelagaud), t. II (Josué a Macabeus), pp. ~7–94 (±3) | https://archive.org/details/commentariainscr02lapi | `js-lat-lapide.py` | 24: Js 1–24 |

### 3.2 Gregos e orientais

| Obra | O que é e como se divide → Js NV | Edição | Fonte | Script | base/ |
|---|---|---|---|---|---|
| **Teodoreto de Ciro**, *Quaestiones in Octateuchum*: In Iesum Nave | proêmio + 20 perguntas: pr, I, II → 1; III–VI → 5; VII, IX → 6; VIII (Raab) → 2 e 6; X → 7; XI → 8; XII → 8 e 10; XIII → 9; XIV → 10; XV → 11; XVI → 13–15; XVII → 14–15; XVIII → 19; **XIX → 21–24** (uma resposta só); XX → 24 | PG 80; o PDF segue Fernández Marcos–Sáenz-Badillos 1979 (sem colunas: **citação curta**) | khazarzar `Theodoretus of Cyrrhus_PG 80-84/Quaestiones in Octateuchum.pdf` | `js-grc-teodoreto.py` | 17 |
| **Procópio de Gaza**, *Commentarii in Octateuchum*: In Iosue | catena (Orígenes, Cirilo, Teodoreto) com o latim de Clauser; comenta Js 1–19, 21, 22 (pula 12 e 20, nada de 23–24); Js 1–6 por palavras-chave e LXX, de Js 7 em diante fronteiras lidas à mão (`BORDAS`): **aproximado** | PG 87/1, 993–1042 | https://archive.org/details/patrologiaecurs267unkngoog (OCR, linhas 59572–63425) | `js-grc-procopio.py` | 20 |
| **Orígenes** (grego), *Adnotationes*, *Selecta in Iesum Nave* e fragmentos gregos das homilias | Adnotationes: Js 3,14; 6,16-17; 8,2.18. Selecta (PG 12, 820–824): Js 1; 2; 4,13; 5,2; 5,14; 6; 14,11. Fragmentos com a paginação da GCS | PG 17, 36–37; PG 12, 820–824 | khazarzar `Origenes_PG 11-17/` | `js-grc-origenes.py` | 17 |
| **São Cirilo de Alexandria**, *De adoratione* | só as falas que citam Josué (por frases-chave): Js 5 (PG 68, 257), 6 (357, 500), 7 (357, 364), 9 (476). A *Glaphyra* só vai até o Deuteronômio | PG 68 | khazarzar `Cyril of Alexandria_PG 68-77/` | `js-grc-cirilo.py` | 4 |
| **São João Crisóstomo**, *In Hebr.* hom. 27 | Hb 11,30-31: Jericó, Raab e o sol parado | PG 63, 184–189 | khazarzar `John Chrysostom_PG 47-64/` | `js-grc-pistas.py` | 3: Js 2, 6, 10 |
| pseudo-Crisóstomo, *In Jordanem fluvium* | homilia da Teofania sobre a travessia do Jordão (atribuição duvidosa: «só pista») | PG 61, 725 ss. | khazarzar | `js-grc-pistas.py` | 1: Js 3 |
| **Santo Efrém** (atribuído), *In librum Iosue Explanatio* | cadeia siríaca em latim; as marcas «CAP. N.» do OCR vêm da coluna siríaca e não valem: fronteiras lidas à mão de Js 6 em diante, antes por palavras-chave: **aproximado** | Assemani, Roma 1737, t. I, pp. ~290–309 | https://archive.org/details/assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1 (OCR, linhas 55224–58262) | `js-sir-efrem.py` | 20: Js 1–15, 18, 20–22, 24 |
| **Afraates**, *Demonstrações* (pelo Digital Syriac Corpus) | busca por 4-gramas da Peshitta de Josué em 630 textos; só Afraates passou (Dem. 1, 2, 3, 6, 8, 10, 11, 13, 14, 15, 16, 18, 23); Dem. 3 e 14 listam as façanhas de Josué; Dem. 11 é a circuncisão (Js 5). Falso positivo possível | Parisot, PS I (1894) | https://syriaccorpus.org/<n> | `js-ori-siriaco.py gravar` | 34 arquivos em 18 capítulos |

### 3.3 Liturgia, Catecismo, Papas, santos modernos (`js-mod-pistas.py`)

- **Missa** (Lecionário de 1981): Js 5,9a.10-12 (4º domingo da Quaresma C); Js 24,1-2a.15-17.18b (21º domingo do TC B); Js 3,7-10a.11.13-17,
  24,1-13 e 24,14-29 (quinta a sábado da 19ª semana do TC, ano I); Js 24 na iniciação cristã; Js 8,30-35 na dedicação do altar. Js 10 nunca na Missa.
  Palavra do Dia do Vatican News: 2025/03/30 (Js 5), 2024/08/25 (Js 24), 2023/08/17–19 (Js 3, 24).
- **Ofício das Leituras**: Josué na 10ª semana do TC (Js 1; 2; 3–5; 5,13–6,21; 10–11; 24). Breviário antigo: Josué não é lido nas Matinas.
- `liturgia.md` em Js 1, 2, 3, 4, 5, 6, 8, 10, 11, 24.
- **Catecismo**: § 2112 (Js 3,10); § 1539 (Js 13,33); §§ 120 e 707 só citam o nome. **Escrivá**: nenhuma citação de Josué (o cego de Jericó é Lc 18).
- **Papas**: só Bento XVI, audiência de 2/5/2012, de passagem. A busca interna do vatican.va não funciona por script: buscar à mão antes de Js 2, 6 e 24 (Js 24,15).
- **Tomás**: *Suma* I-II q. 105 a. 1 (Js 1); II-II q. 40 a. 2 (as trombetas, Js 6) e a. 3 (as emboscadas, Js 8). Nos outros santos modernos de
  domínio público (Afonso, Francisco de Sales, Bossuet, Newman, Belarmino) não se achou passagem localizada.

### 3.4 Só pista

- Siríacos fora da comunhão com Roma: Dionísio bar Salibi, *Comentário literal a Josué* (https://syriaccorpus.org/234); Isho`dad de Merv
  e Teodoro bar Koni (fora do corpus).
- Jacó de Sarug: os memre de Bedjan não foram conferidos (o corpus só tem 39).
- Hinografia bizantina da Teofania (Js 3,7-8.15-17 nas Vésperas): Cosme e André de Creta só em imagens do archive.org; não transcritos.
- Crisóstomo, *In Matth.* (Raab em Mt 1,5), não conferido.

## 4. Tabelas de correspondência

### 4.1 Orígenes, *Homiliae in Iesu Nave*

H1 (abertura: o nome de Jesus; cita Js 5,9 e 11,23) → 1 · H2 (Js 1,1-3, a morte de Moisés) → 1 · H3 §§1–2 (1,12-18) → 1, §§3–5 (Raab) → 2 ·
H4 → 3 · H5 → 4 · H6 §§1–3 (circuncisão, o príncipe do exército) → 5, §4 ss. → 6 · H7 §§1–5 (Jericó, Raab) → 6, §§6–7 (o pecado de um só, a
«língua de ouro» de Acã) → 7 · H8 (Hai, o rei no madeiro) → 8 · H9 (o altar de Ebal, «Jos 9,2» LXX) → 8 · H10 → 9 · H11–H13 → 10 · H14–H15 → 11 ·
H16 («Jesus era velho») → 13 · H17 (os levitas sem herança) → 13 · H18 → 14 · H19 → 15 · H20 (Caleb, Hebron, Axa) → 14 e 15 (inteira nos dois) ·
H21 (os jebuseus) → 15 · H22 §§1–3 → 16, §§4–6 → 17 · H23 → 18 · H24 → 19 · H25 → 21 · H26 §§1–2 (as facas de pedra no sepulcro) → 24, §3 ss. → 22.

### 4.2 Isidoro e pseudo-Beda

I → 1 · II → 2 · III → 3 · IV (as duas tribos e meia) → 1, 4 · V (as doze pedras) → 4 · VI (circuncisão, Páscoa, o príncipe do exército) → 5 ·
VII (Jericó, Raab) → 6 · VIII (Acã e o rei de Hai) → 7, 8 · IX (o altar, o Deuteronômio escrito) → 8 · X (Garizim e Ebal) → 8 · XI (os gabaonitas)
→ 9 · XII (o sol, os cinco reis) → 10 · XIII (as nações extintas, a sorte) → 11, 12, 13 · XIV → 13, 14 · XV (os levitas sem herança) → 13, 14, 18 ·
XVI–XVII (as cidades dos levitas) → 21 · XVIII (o cananeu tributário) → 16, 17. Aproximado nos IV, XIII–XV e XVIII.

## 5. Armadilhas

- **Orígenes (OCR da GCS)**: os títulos «HOMILIA …» saem com o numeral errado (a 2.ª «HOMILIA I», «Moyses famulus meus defunctus est»,
  é a H2; «II» é a H3; os dois «VI» são a H7 e a H8) e faltam os de H6, H10, H11 e H23. As posições estão no script, conferidas por frase.
  Rufino não nomeia Acã (é «quem furtou do anátema a língua de ouro»): buscar por *anathem*, *lingua aurea*. Página P = imagem n(P+36).
- **Lápide**: a `commentariainscr02lapi_0` é a Vivès, t. II (Lv–Dt), e não serve; Josué está na de Lyon (`commentariainscr02lapi`).
  O OCR perdeu a SYNOPSIS dos caps. V e XVIII (achadas à mão); página P = imagem n(P+7).
- **Hilário**: fora do Corpus Corporum e da PL (achado em 1887); OCR do CSEL 65 muito ruim («Hanb» = Raab, «Hiesu» = Iesu), com o aparato
  misturado; sem quebras de página no `_djvu.txt`. Conferir no volume antes de citar.
- **Cesário**: a PL dá os dois sermões a Agostinho («suppositii»); a atribuição a Cesário (Morin) não se conferiu (o CCSL tem direito).
- **Efrém**: «s longo» no OCR (`longo_s=True`); as marcas «CAP. N.» são da coluna siríaca.
- **khazarzar**: o texto do `pdftotext` vem em Unicode não normalizado: NFC antes de procurar frases gregas. Teodoreto e Nissa seguem
  edições modernas: citação curta. No Ubuntu não há PyMuPDF; o `_josue_comum.py` usa `pdftotext`.
- **Cirilo**: a pontuação pela LXX dá falso positivo com as listas de Nm e Dt: a seleção é por frases-chave.
- **Jerônimo, Onomástico**: 296 das 435 entradas «De libro Iesu» ficaram sem capítulo (lista em `josue/001/base/_pistas-jeronimo.md`).
- **Agostinho, pistas**: dois trechos do Bom Samaritano («de Jerusalém a Jericó») caíram em Js 6: falso positivo. Carta da PL 33, 183–185
  (Jericó e o anátema) não identificada.
- **vatican.va**: o HTML grava «Josu&eacute;»: buscar por «Josu».
- Gregório de Nissa (*Vida de Moisés*, *In diem luminum*) e as homilias da Teofania de Crisóstomo não falam de Josué.
