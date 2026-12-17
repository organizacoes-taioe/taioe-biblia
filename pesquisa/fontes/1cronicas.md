# I Crônicas: mapa das fontes (pré-pesquisa de 2026-12-17)

Mapa de I Crônicas (29 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo (branch `1cronicas-base`), dos
relatórios dos três grupos (latinos; gregos e orientais; passagens e modernos), guardados em `pesquisa/cache/1cronicas/relatorios/`.

- **Onde estão os textos**: `1cronicas/<ccc>/base/<autor>-<obra>.md`; índice `1cronicas/<ccc>/BASE.md` (`ferramentas/base-indice.py`);
  em cada `base/`, os `_ausentes-<grupo>*.md` e `_pistas-<grupo>*.md`.
- **Scripts**: `pesquisa/ferramentas/base/1cr-{lat,gregos,ori,mod}-*.py` (30 + o módulo `1cr-lat-comum.py`, usado só pelo Dionísio).
  Módulos: `_1cronicas_comum.py` (Nova Vulgata `i-paralipomenon`, LXX `1Chr`, `KW_LAT` dos 29, gravação; o `baixar` reusa os
  caches de II e I Reis e de II e I Samuel), `_1cronicas_gregos.py` (varredura dos gregos, `REGRAS_1CR`) e
  `_1cronicas_mod_passagens.py` (citações «I Par./I Paral. N, v» convertidas à NV, mais frases próprias de Crônicas). Refazer
  tudo: `1cr-tudo.py` (não rodado inteiro; cada script rodou sozinho).
- **A pré-pesquisa só baixa e corta**; quase todos os cortes são **aproximados** (campo «Cobre»): conferir na fonte antes de citar.
- **Paralelos**: 1 Cr 10 = 1 Sm 31; 1 Cr 11–21 ≈ 2 Sm 5–24; 1 Cr 1–9 ≈ genealogias de Gn, Nm, Js, Rt; 16,8-36 = Sl 105, 96, 106.
  Nada foi copiado: os `_pistas-*-paralelos.md` de cada capítulo dizem que base de lá já existe. Na pesquisa do capítulo, ler a
  base do paralelo e só usar o comentário que sirva ao texto de Crônicas (o que é próprio dele: 4,9-10 Jabes; 12; 15–16; 17; 21,
  a eira de Ornã como lugar do templo; 22–29).

## 1. Numeração

Nova Vulgata = hebraico. Vulgata/Clementina: «I Paralipomenon»; LXX: Παραλειπομένων Α; Migne cita «I Par.». **Hebr. 5,27-41 =
Vg/LXX 6,1-15** e hebr. 6,1-66 = Vg 6,16-81: o que os latinos e gregos citam do 6 pode estar no 5 da NV. Os arquivos estão pelo
capítulo da NV.

## 2. Quantos textos por capítulo

310 textos (75 orientais, gregos incluídos), contados em `base/` (sem os `_ausentes`/`_pistas`).

| 1 Cr | textos | orient. | 1 Cr | textos | orient. | 1 Cr | textos | orient. |
|---|---|---|---|---|---|---|---|---|
| 1 | 13 | 4 | 11 | 13 | 3 | 21 | 14 | 3 |
| 2 | 10 | 2 | 12 | 12 | 3 | 22 | 14 | 4 |
| 3 | 11 | 2 | 13 | 12 | 4 | 23 | 13 | 4 |
| 4 | 7 | 0 | 14 | 7 | 0 | 24 | 10 | 2 |
| 5 | 11 | 3 | 15 | 12 | 4 | 25 | 13 | 5 |
| 6 | 10 | 3 | 16 | 14 | 5 | 26 | 9 | 2 |
| 7 | 6 | 0 | 17 | 15 | 3 | 27 | 10 | 2 |
| 8 | 6 | 0 | 18 | 6 | 0 | 28 | 10 | 3 |
| 9 | 10 | 4 | 19 | 8 | 1 | 29 | 17 | 6 |
| 10 | 10 | 3 | 20 | 7 | 0 |  |  |  |

Fracos: 7, 8 e 18 (6), 4, 14 e 20 (7), 19 (8). Nos latinos todos têm 5–6 (3 e 22 sem o Pseudo-Jerônimo). Nos gregos e orientais:
nada em 4, 7, 8, 14, 18, 20; só um siríaco no 19. Nos modernos: 7, 8, 9, 18, 26 só com pista. Fortes: 17 (Natã), 21 (Ornã), 22,
29 (a oração de Davi), 16 (o cântico), 1 (o livro como um todo).

## 3. Latinos (`1cr-lat-*`)

- `rabano` Commentaria in Paralipomena (PL 109, 279 ss., Corpus 8903) e `glosa` Glossa, Liber I Paralipomenon (PL 113, Corpus
  8964): os 29, exatos pelo CAPUT; glosas curtas em 13, 17–19, 24, 28. O prólogo de Rábano a Luís fica fora (pista no 1).
- `pseudojeronimo` *Quaestiones hebraicae in I Par.* (PL 23, 1365 ss., Corpus 7140): 170 notas em 27 caps. (sem 3 e 22); curtas,
  valiosas nas genealogias (1–9, 11).
- `lapide` (Lyon t. II, OCR; corte pelas SYNOPSIS, ±1 página; a do 28 perdida, achada pelo CAPUT), `caetano` (1533, OCR gótico
  ruim; 4, 14, 18, 20–29 acertados à mão), `dionisio` (1552, OCR ruim; pode errar 1–2 caps.; 14, 18, 20 muito curtos). Conferir na
  imagem antes de citar.
- Sem comentário a 1 Cr: Isidoro, Beda e Pseudo-Beda, Hugo de S. Vítor, Comestor, Ruperto, Aurora, Angelômo, Alcuíno; de Ruperto
  (23), Comestor (16) e Beda (2) ficaram as remissões «I Par.» como pista (`_pistas-lat-citacoes.md`). Pistas (`_pistas-lat-extras`):
  Lira em todos; Beda *De templo* em 22, 28, 29.

## 4. Gregos e orientais (`1cr-gregos-*`, `1cr-ori-*`)

- `teodoreto` *Quaestiones in Paralipomena* (PG 80, 801–820): comentário corrido e uma pergunta (o éfode, 15,27), cortado por
  frases; 20 caps. (sem 4, 7, 8, 14, 17–20, 27).
- `procopio` (PG 87/1 ~1201–1208, OCR; catena quase toda de Teodoreto): 21 caps.; OCR do grego ruim, grego e latim misturados na
  linha; 1–10 só pelo proêmio; 23 e 24 juntos.
- `padres`: Basílio, Nissa, Atanásio, Nazianzo, Crisóstomo por palavra-chave/LXX (8 passagens: Nazianzo Or. 2 sobre Oza no 13;
  16, 17, 25 são exegese de salmo) e a Synopsis do Ps.-Atanásio (1 e 29).
- `ori-siriaco` (Digital Syriac Corpus × Peshitta, ETCBC): sobretudo Afraates; falsos positivos prováveis (genealogias = Gn; 10–21
  = Sm; 16 = Sl). Fora da comunhão: só pista.
- Nada de Paralipômenos: Cirilo (*Fragmenta in Regum*), Orígenes (*Fragmenta in Regnorum*), o Efrém de Assemani; as pistas deles
  são de memória, a conferir.

## 5. Passagens e modernos (`1cr-mod-*`)

Agostinho (6 caps.), Gregório Magno (4), Ambrósio (2; e o trecho contínuo da *Enarr. in Ps. 37* sobre o recenseamento, no 21),
Jerônimo (10), outros Padres (10: Isidoro, Cassiodoro, Ambrosiaster), medievais (17: Gerhoh, Ruperto, Pedro Damião, Hildeberto,
Pascásio), Bernardo (17 e 29), Suma (29: I-II q. 102 a. 3 e II-II q. 86 a. 4), Catena aurea (Mt 1 e Lc 3 nas genealogias, 1–3;
Lc 1,5 no 24), liturgia (15–16 na vigília da Assunção; 17,1-15 e 22,5-19 no Ofício das Leituras; 29,10-13 como salmo e cântico
das Laudes da segunda-feira da 1ª semana), Escrivá (16,10: *Caminho* 666, *Sulco* 72; 29,17: *Cartas* I, 4, 3), Catecismo § 441
(17,13). No 1, `padres-sobre-o-livro-dos-paralipomenos.md` (~100 KB): 80 trechos que falam do livro inteiro (Jerônimo Ep. 53).
Papas e santos modernos não varridos. Palavras-chave estreitas de propósito: Davi, Saul, Joab, Natã puxam Samuel.
