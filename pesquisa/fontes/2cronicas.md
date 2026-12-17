# II Crônicas: mapa das fontes (pré-pesquisa de 2026-12-17)

Mapa de II Crônicas (36 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo (branch `2cronicas-base`), dos
relatórios dos três grupos (latinos; gregos e orientais; passagens e modernos), guardados em `pesquisa/cache/2cronicas/relatorios/`.

- **Onde estão os textos**: `2cronicas/<ccc>/base/<autor>-<obra>.md`; índice `2cronicas/<ccc>/BASE.md` (`ferramentas/base-indice.py`);
  em cada `base/`, os `_ausentes-<grupo>*.md` e `_pistas-<grupo>*.md`.
- **Scripts**: `pesquisa/ferramentas/base/2cr-{lat,gregos,ori,mod}-*.py` (29 + o módulo `2cr-lat-comum.py`, usado pelo Rábano e
  pelo Dionísio). Módulos: `_2cronicas_comum.py` (Nova Vulgata `ii-paralipomenon`, LXX `2Chr`, `KW_LAT` dos 36, gravação; o
  `baixar` reusa os caches de I Crônicas, de II e I Reis e de II e I Samuel), `_2cronicas_gregos.py` (`REGRAS_2CR`) e
  `_2cronicas_mod_passagens.py` (citações «II Par. N, v» convertidas à NV). Refazer tudo: `2cr-tudo.py` (não rodado inteiro).
- **A pré-pesquisa só baixa e corta**; quase todos os cortes são **aproximados** (campo «Cobre»): conferir na fonte antes de citar.
- **Paralelos**: 2 Cr 1–9 ≈ 1 Rs 3–11; 10–36 ≈ 1 Rs 12 – 2 Rs 25 (o que é próprio de Crônicas: 13 Abias; 14–16 Asa e Azarias;
  17–20 Josafá; 24,20-22 Zacarias; 26,16-21 Ozias e o incenso; 29–31 Ezequias e a Páscoa; 33,11-19 Manassés arrependido;
  35 a Páscoa de Josias; 36,22-23 = Esd 1,1-3); 32 ≈ Is 36–39. Nada foi copiado: os `_pistas-*-paralelos.md` dizem que base
  de lá já existe (Is, Jr, Esd ainda sem pasta).

## 1. Numeração

Nova Vulgata = hebraico. Vulgata/Clementina: «II Paralipomenon»; LXX: Παραλειπομένων Β; Migne cita «II Par.». **Hebr. 1,18 =
Vg/LXX 2,1** (hebr. 2,1-17 = Vg 2,2-18) e **hebr. 13,23 = Vg/LXX 14,1** (hebr. 14,1-14 = Vg 14,2-15). A Oração de Manassés (Vg,
apêndice; LXX, Odes 12) não está na NV: pista no 33 (Dionísio a comenta). Os arquivos estão pelo capítulo da NV.

## 2. Quantos textos por capítulo

492 textos (143 orientais, gregos incluídos), contados em `base/` (sem os `_ausentes`/`_pistas`).

| 2 Cr | textos | orient. | 2 Cr | textos | orient. | 2 Cr | textos | orient. |
|---|---|---|---|---|---|---|---|---|
| 1 | 12 | 2 | 13 | 14 | 4 | 25 | 14 | 5 |
| 2 | 15 | 2 | 14 | 10 | 2 | 26 | 16 | 5 |
| 3 | 12 | 3 | 15 | 12 | 3 | 27 | 10 | 2 |
| 4 | 9 | 0 | 16 | 13 | 3 | 28 | 13 | 5 |
| 5 | 12 | 3 | 17 | 9 | 2 | 29 | 13 | 3 |
| 6 | 13 | 3 | 18 | 15 | 3 | 30 | 14 | 5 |
| 7 | 16 | 6 | 19 | 11 | 2 | 31 | 6 | 1 |
| 8 | 14 | 3 | 20 | 18 | 7 | 32 | 19 | 8 |
| 9 | 17 | 4 | 21 | 13 | 4 | 33 | 19 | 8 |
| 10 | 18 | 7 | 22 | 15 | 4 | 34 | 15 | 6 |
| 11 | 13 | 5 | 23 | 9 | 2 | 35 | 15 | 7 |
| 12 | 11 | 3 | 24 | 18 | 4 | 36 | 19 | 7 |

Fracos: 31 (6: os dízimos de Ezequias), 4, 17 e 23 (9), 14 e 27 (10). Nos latinos todos têm 5–7 (11, 15, 19 sem Rábano; 5, 14,
31 sem Pseudo-Jerônimo). Nos gregos e orientais: nada no 4; o 6 (a oração de Salomão) só com Afraates (ver 1 Rs 8). Nos
modernos: 31 só pista; 17 e 23 uma pista. Fortes: 32, 33 e 36 (19), 24 (Zacarias), 20 (Josafá), 9, 10.

## 3. Latinos (`2cr-lat-*`)

- `rabano` Commentaria in Paralipomena L. III–IV (PL 109, Corpus 8903): 33 caps. (sem 11, 15, 19); 29 e 34 sem caput próprio,
  separados dos vizinhos (aproximados). `glosa` Liber II Paralipomenon (PL 113, Corpus 8965): os 36, exatos; curtíssima em 6,
  11, 19, 31, 33.
- `pseudojeronimo` *Quaestiones hebraicae in II Par.* (PL 23, 1387 ss., Corpus 7140): 122 notas em 33 caps. (sem 5, 14, 31).
- `lapide` (Lyon t. II, pp. ~717–774, OCR; corte pelas SYNOPSIS, ±1 página; nos paralelos de Reis só remete ao comentário de
  lá), `caetano` (1533, OCR gótico ruim; inícios marcados à mão; o 36 vai até o v. 21), `dionisio` (1552, OCR ruim; 1–2 caps. de
  erro possível; 1, 8, 10, 11, 27 muito curtos). Conferir na imagem antes de citar.
- Sem comentário a 2 Cr: Isidoro, Beda e Pseudo-Beda, Hugo, Comestor, Ruperto, Aurora, Angelômo, Alcuíno; remissões «II Par.» de
  Ruperto (16), Comestor (12) e Beda (9) em `_pistas-lat-citacoes.md`. Extras: Lira e Aurora em todos; Beda *De templo* em 2–7.

## 4. Gregos e orientais (`2cr-gregos-*`, `2cr-ori-*`)

- `teodoreto` *Quaestiones in Paralipomena* (PG 80, ~820–858): comentário corrido e uma pergunta (10,15), cortado por frases;
  34 caps. (sem 4 e 6); remete muito às *Quaestiones in Regum* (base de 1–2 Rs).
- `procopio` (PG 87/1 ~1209–1221, OCR; catena quase toda de Teodoreto): 31 caps. (sem 1, 4, 6, 27, 31); vários pares juntos.
- `padres`: Basílio, Nissa, Atanásio, Nazianzo e 29 obras de Crisóstomo por palavra-chave/LXX: 14 arquivos (Crisóstomo *In illud
  Vidi Dominum* sobre Ozias no 26) e a Synopsis do Ps.-Atanásio (15 trechos). Não varridos: Crisóstomo em Mt, Sl, Is; Cirilo;
  Teodoreto em Is e Jr.
- `ori-siriaco`: só Afraates (49 arquivos); falsos positivos prováveis (2 Cr = Reis, Is 36–39, Sl 132/136).
- Nada de Paralipômenos: Cirilo, Orígenes, o Efrém de Assemani (pistas de memória, a conferir).

## 5. Passagens e modernos (`2cr-mod-*`)

Agostinho (20 caps.), Jerônimo (28; ruído em 2, 3, 9, 13, 32), outros Padres latinos (20), medievais (33; muita palavra-chave,
ruído), Ambrósio (7), Gregório Magno (7), Bernardo (18, 20, 24), Suma (8 caps.), Catena aurea (8: Mt 1, Mt 23 no 24, Lc 11),
liturgia (24,17-25; 20 no Ofício das Leituras; 36,14-23 no 4º dom. da Quaresma B; 5–6 no Comum da Dedicação, de memória, a
conferir), Escrivá (7 e 19, só pistas). O livro como um todo: ver `padres-sobre-o-livro-dos-paralipomenos.md` de 1 Cr 1.
Papas, santos modernos e Catecismo não varridos: buscar na pesquisa de cada capítulo (7,14; 6; 24,20-22; 26; 33; 36).
