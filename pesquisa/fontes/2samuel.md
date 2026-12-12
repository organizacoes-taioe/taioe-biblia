# II Samuel: mapa das fontes (pré-pesquisa de 2026-12-12)

Mapa de II Samuel (24 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo (branch `2samuel-base`), dos
relatórios dos três grupos (latinos; gregos e orientais; passagens e modernos).

- **Onde estão os textos**: `2samuel/<ccc>/base/<autor>-<obra>.md`; índice `2samuel/<ccc>/BASE.md` (`ferramentas/base-indice.py`);
  em cada `base/`, os `_ausentes-<grupo>*.md` e `_pistas-<grupo>*.md`.
- **Scripts**: `pesquisa/ferramentas/base/2sm-{lat,gregos,ori,mod}-*.py` (34 + o módulo `2sm-lat-comum.py`, corte dos latinos por
  4-gramas da NV). Módulos: `_2samuel_comum.py` (Nova Vulgata, LXX `2Sam/K`, `KW_LAT` dos 24, gravação; o `baixar` reusa o cache
  de I Samuel) e `_2samuel_mod_passagens.py` (notas de Migne «(II Reg. N, v)» convertidas à NV, mais palavras-chave por capítulo).
  Refazer tudo: `2sm-tudo.py`. Num cache limpo, ter antes `pesquisa/cache/1samuel/` (na worktree, link para o da pasta principal).
- **A pré-pesquisa só baixa e corta**; quase todos os cortes são **aproximados** (campo «Cobre»): conferir na fonte antes de citar.
- **khazarzar.skeptik.net fora do ar**: PDFs da PG pelo Wayback (`web.archive.org/web/2024id_/<url>`; o 1º pedido às vezes falha,
  repetir resolve).

## 1. Numeração

Nova Vulgata = hebraico. Vulgata/Clementina: «II Regum»; LXX: 2 Reinos (Βασιλειῶν Β); Migne cita «II Reg.». Hebr. 19,1 = Vg/LXX
18,33 (o pranto por Absalão); daí em diante o cap. 19 da Vg corre um versículo atrás. Os arquivos estão pelo capítulo da NV.

## 2. Quantos textos por capítulo

540 textos (135 orientais), contados em `base/` (sem os `_ausentes`/`_pistas`).

| 2 Sm | textos | orient. | 2 Sm | textos | orient. | 2 Sm | textos | orient. |
|---|---|---|---|---|---|---|---|---|
| 1 | 24 | 4 | 9 | 13 | 2 | 17 | 24 | 8 |
| 2 | 21 | 4 | 10 | 17 | 4 | 18 | 25 | 7 |
| 3 | 19 | 4 | 11 | 35 | 12 | 19 | 24 | 7 |
| 4 | 16 | 1 | 12 | 36 | 16 | 20 | 16 | 4 |
| 5 | 22 | 5 | 13 | 19 | 6 | 21 | 21 | 6 |
| 6 | 24 | 5 | 14 | 16 | 3 | 22 | 19 | 3 |
| 7 | 31 | 8 | 15 | 29 | 8 | 23 | 25 | 4 |
| 8 | 19 | 3 | 16 | 23 | 6 | 24 | 22 | 5 |

Fracos: 2 Sm 9 (Mefiboset, 13), 4, 14 e 20 (16), 10 (17). Nos gregos: 4 (só Efrém), 9, 8, 14, 20, 22. Nos modernos: 9, 10, 14, 20
(sem Agostinho, Ambrósio, Bernardo). Reforço natural: Nicolau de Lira (Postilla), Pedro Damião, Hugo de São Caro; para o 22, os
Padres sobre o Sl 18 (hebr.). Os 11 e 12 têm muito, mas repetido: Crisóstomo e o Sl 50 entram nos dois.

## 3. Latinos (`2sm-lat-*`)

- `rabano` In libros Regum II (PL 109), `glosa` Glossa (PL 113), `angelomo` (PL 115): 1–24, exatos pelo CAPUT (Angelômo junta
  14–15: divisão aproximada).
- `isidoro` Quaestiones (6 caps. alegóricos fora de ordem: 7, 11–12, 15 e 18, 22 = Sl 17, 23). `beda-quaestiones`: Beda XXX q.
  (q. 7–10: 1, 8, 23) e Pseudo-Beda (7, 11, 12, 15, 18, 22, 23, dependente de Isidoro). `hugo` Adnotatiunculae (10 notas: 1, 5, 7,
  11, 14, 15, 17, 21, 23, 24). `ruperto` De Trinitate L. II c. 20–39 (13 caps.; fronteiras 7/8, 10/11, 15/17 incertas; c. 39 =
  Urias e recenseamento, posto no 24). `aurora` (só 4 dísticos de Betsabeia, no 11). `comestor` (1–24, ±6 linhas; 7, 8, 10 curtos).
- `lapide` (Lyon t. II; 1–24, ±1 página), `dionisio` (1552, OCR ruim, blocos de 70 linhas: pode errar 1–2 caps.), `caetano`
  (1533, OCR ruim; 3, 4, 14 acertados à mão). Conferir na imagem antes de citar.
- Sem nada para 2 Sm: Beda In Samuelem (acaba em 1 Sm 31), Ps.-Gregório In I Regum (1 Sm 1–16).
- Alegoria cristã concentrada em: 7 (a casa de Davi), 11 (Betsabeia), 22 (Sl 17), 23 (a cisterna de Belém e os valentes).

## 4. Gregos e orientais (`2sm-gregos-*`, `2sm-ori-*`)

- `teodoreto` Quaestiones in II Regnorum (PG 80, ~592–668; 45 perguntas): 1–3, 5–24. As longas (ΚΔʹ = 10–12, ΚΗʹ = 13–15,
  ΜΓʹ = 21–23) entram inteiras em cada capítulo.
- `procopio` Commentarii (PG 87/1, OCR archive.org): 21 caps. (sem 4, 9, 20), aproximado; muito é Teodoreto.
- `origenes` Fragmenta in I Regn. 15–18 (são de 2 Sm): 5, 16, 21; o frag. 19 (Semei, de 1 Rs 2) só como pista em 16 e 19.
- `cirilo` Fragmenta in Regum Βʹ (PG 69, 685–688): 14 fragmentos em 5, 11, 12, 15, 16, 17, 19.
- `crisostomo` (só 11 e 12): De poenitentia hom. 2 e excerto da 7; De jejunio, de Davide (atribuído); De Davide et uxore Uriae e
  as hom. 1–2 sobre o Sl 50 (espúrias). Não há homilia sobre Semei, Absalão, Mical, Oza ou o recenseamento.
- `padres`: janelas de Nissa (In inscr. Psalm.), Basílio, Atanásio (Expositiones, Ad Marcellinum), Nazianzo (Or. 2) e a Synopsis
  do Ps.-Atanásio (2, 11, 15, 23, 24); só o trecho achado, por máquina (3, 6, 11–13, 15–18).
- `ori-efrem` In II Samuelis (Assemani, latim): 1–24, aproximado. `ori-siriaco` (Digital Syriac Corpus, 4-gramas da Peshitta):
  23 arquivos (Afraates, Tito de Bostra, Rábula, José Hazzaya, memra anônimo), com falsos positivos; bar Salibi, Isho'dad,
  bar Koni, Moisés bar Cefa só como pistas.
- Pistas não seguidas: Teodoreto e Eusébio sobre os Salmos, Hesíquio, Dídimo (Tura) para os títulos (11, 12, 15–17); Jacó de Sarug
  sobre a arca e Absalão.

## 5. Passagens e modernos (`2sm-mod-*`)

Ambrósio (19 caps.; Apologias de Davi), Agostinho (21; Enarrationes inteiras: Sl 3 → 15; 7 → 16–17; 17 → 22; 50 → 11–12; 59 → 8;
88 → 7; 131 → 6–7; 142 → 15), Jerônimo (24), Pseudo-Jerônimo, Quaestiones hebraicae (23 caps., falta o 22; tradições judaicas:
tratar como pseudo), Gregório Magno (19), outros Padres (22), medievais (24), Bernardo (10), Suma (7: 1, 2, 5, 6, 12, 19, 23),
Catena aurea (7: Lc 1,32; 11: Mt 1,6), liturgia (14 caps.: 1–7, 11, 12, 15, 16, 18, 19, 24; 2 Sm 5 no Cristo Rei C). Pistas:
Catecismo §§ 215, 238, 441, 709, 1481, 1736, 2465, 2538, 2579; santos modernos (Sales, Afonso, Granada) e Bossuet não varridos
(6, 11, 12, 16, 18, 24); Francisco, audiência de 24/6/2020, e Bento XVI (4º Advento B) a conferir. Palavras-chave podem errar o
capítulo (Absalão e Davi nos 13–19, Tamar exige Absalão ou Amnon por perto).
