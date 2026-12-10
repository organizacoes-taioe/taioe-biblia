# I Samuel: mapa das fontes (pré-pesquisa de 2026-12-10)

Mapa de I Samuel (31 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo (branch `1samuel-base`), dos
relatórios dos três grupos (latinos; gregos e orientais; passagens e modernos).

- **Onde estão os textos**: `1samuel/<ccc>/base/<autor>-<obra>.md`; índice `1samuel/<ccc>/BASE.md` (`ferramentas/base-indice.py`);
  em cada `base/`, os `_ausentes-<grupo>*.md` e `_pistas-<grupo>*.md`.
- **Scripts**: `pesquisa/ferramentas/base/1sm-{lat,gregos,ori,mod}-*.py` (37). Módulos: `_1samuel_comum.py` (Nova Vulgata, LXX
  `1Sam/K`, `KW_LAT` dos 31, gravação), `1sm-lat-comum.py` (corte dos latinos por 4-gramas da NV) e `_1samuel_mod_passagens.py`
  (notas de Migne «(I Reg. N, v)» convertidas à NV). Ainda falta um `1sm-tudo.py` que rode todos em ordem (moldes: `rt-tudo.py`).
- **A pré-pesquisa só baixa e corta**; quase todos os cortes são **aproximados** (campo «Cobre»): conferir na fonte antes de citar.
- **khazarzar.skeptik.net fora do ar** (DNS, 10/12): os PDFs da PG vieram do Wayback (`web.archive.org/web/2024id_/<url>`);
  os cabeçalhos trazem as duas URLs.

## 1. Numeração

Nova Vulgata = hebraico. Vulgata/Clementina: «I Regum»; LXX: 1 Reinos (Βασιλειῶν Α); Migne cita «I Reg.». Hebr. 21,1 = Vg 20,43;
hebr. 24,1 = Vg 23,29. Os arquivos estão pelo capítulo da NV.

## 2. Quantos textos por capítulo

698 textos (118 orientais), contados em `base/` (sem os `_ausentes`/`_pistas`).

| 1 Sm | textos | orient. | 1 Sm | textos | orient. | 1 Sm | textos | orient. |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 5 | 12 | 20 | 3 | 23 | 16 | 1 |
| 2 | 31 | 5 | 13 | 23 | 4 | 24 | 23 | 4 |
| 3 | 25 | 5 | 14 | 23 | 3 | 25 | 23 | 4 |
| 4 | 28 | 8 | 15 | 28 | 6 | 26 | 23 | 4 |
| 5 | 19 | 4 | 16 | 28 | 4 | 27 | 14 | 1 |
| 6 | 22 | 4 | 17 | 28 | 4 | 28 | 26 | 7 |
| 7 | 22 | 3 | 18 | 27 | 5 | 29 | 9 | 1 |
| 8 | 24 | 5 | 19 | 23 | 4 | 30 | 15 | 2 |
| 9 | 25 | 4 | 20 | 18 | 3 | 31 | 20 | 1 |
| 10 | 21 | 3 | 21 | 28 | 4 | | | |
| 11 | 16 | 5 | 22 | 21 | 2 | | | |

Fracos: 1 Sm 29 (9), 27 (14), 30 (15), 23 e 11 (16). Para eles: títulos davídicos dos Salmos (Sl 34, 52, 54, 56, 57, 142) em
Cassiodoro, Hilário, Teodoreto e Crisóstomo; Nicolau de Lira (Postilla), Pedro Damião (Collectanea, CC 10066), Hugo de São Caro.

## 3. Latinos (`1sm-lat-*`)

- `beda` In primam partem Samuhelis (CCSL 119): 1–31, ±6 linhas. Principal.
- `gregorio-reg` (Pseudo-)Gregório / Pedro de Cava, In librum primum Regum (PL 79): 1–16 (acaba em 16,13); arquivos enormes.
- `rabano` In libros Regum I (PL 109): 1–28, 30, 31, exato pelos CAPUT. `glosa` Glossa (PL 113): 1–31, exato.
- `angelomo` Angelômo de Luxeuil (CC 9034): 1–28, 31 (o caput XXVII cobre 27–30).
- `hugo` Adnotationes: 14 notas (2, 3, 6, 7, 9, 12, 13, 15–18, 21, 26, 29). `beda-quaestiones` XXX q. (2, 3, 6, 7, 20, 25) e
  Pseudo-Beda (18 caps.). `isidoro` In Regum primum (18 caps.). `comestor` (1–28, 30, 31). `ruperto` De Trinitate (24 caps.).
  `aurora` (só 24 versos da Recapitulatio: 1, 2, 4, 16–18).
- `lapide` (Lyon t. II): 1–29, 31 (o 30 dentro do 29), ±1 página. `dionisio` (1552, OCR ruim, artigos fora de ordem: pode errar
  1–2 caps., sobretudo de 20 em diante). `caetano` (1533, OCR ruim): comenta o livro inteiro; 5, 7, 9, 15, 26 dentro do vizinho.

## 4. Gregos e orientais (`1sm-gregos-*`, `1sm-ori-*`)

- `teodoreto` Quaestiones in Regna (PG 80, 529 ss.; 65 perguntas): 25 caps.
- `origenes`: Hom. in I Regum (Rufino, GCS 33, OCR com aparato: caps. 1–2), Fragmenta (4, 5, 8?, 15, 16, 19, 21, 25, 28),
  De engastrimytho (28). `engastrimytho`: Eustátio e Gregório de Nissa (28). Edições modernas: só citação curta.
- `crisostomo` De Anna 1–5 (1–2) e De Davide et Saule 1–3 (17, 18, 24, 26). `nazianzeno` Or. 2 (Heli e Samuel: 1–2).
- `procopio` Commentarii in Regna (OCR archive.org, grego ruim): 28 caps., aproximado.
- `ori-efrem` In Samuelem (Assemani, latim): 1–28 e 31 (conclusão). `ori-siriaco` (Digital Syriac Corpus): 16 arquivos
  (Afraates, Livro dos Graus, Rabbula), achados por máquina, com falsos positivos; Narsai, Filoxeno, bar Salibi (comentário a
  Samuel, syriaccorpus.org/236), Isho'dad, bar Koni: só pistas.

## 5. Passagens e modernos (`1sm-mod-*`)

Ambrósio (20 caps.), Agostinho (27; e Enarrationes dos títulos davídicos: Sl 33, 55 → 21; 51, 56, 141 → 22; 53 → 23; 58 → 19;
143 → 17), Jerônimo (29), Pseudo-Jerônimo, Quaestiones hebraicae in Reg. (PL 23, 1329–1346; 25 caps.; tradições judaicas: tratar
como pseudo, avaliar uso), outros Padres (26), Gregório Magno (20), Bernardo (18), medievais (31), Suma (15 + pistas: pitonisa
II-II q. 95), Catena aurea (só 21: pães da proposição), liturgia (20 caps.: Lecionário, semanas I–II do Comum ano par, 22/12,
Sagrada Família C, 2º Comum B, 4º Quaresma A, 7º Comum C; cântico de Ana em Laudes da quarta-feira II). Pistas: Catecismo §§ 120,
436, 489, 633, 695, 2578–2579; Francisco, audiência de 24/6/2020. Santos modernos (Sales, Afonso, Teresa, João da Cruz, Granada) e
Bossuet (Politique tirée de l'Écriture) não varridos: pistas nos caps. 15, 24, 28.
