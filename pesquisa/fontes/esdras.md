# Esdras: mapa das fontes (pré-pesquisa de 2026-12-18)

Mapa de Esdras (10 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo (branch `esdras-base`), dos
relatórios dos três grupos (latinos; gregos e orientais; passagens e modernos), guardados em `pesquisa/cache/esdras/relatorios/`.

- **Onde estão os textos**: `esdras/<ccc>/base/<autor>-<obra>.md`; índice `esdras/<ccc>/BASE.md` (`ferramentas/base-indice.py`);
  em cada `base/`, os `_ausentes-<grupo>*.md` e `_pistas-<grupo>*.md`.
- **Scripts**: `pesquisa/ferramentas/base/esd-{lat,gregos,ori,mod}-*.py`. Módulos: `_esdras_comum.py` (Nova Vulgata `esdrae`,
  LXX `2Esdr` 1–10, `KW_LAT` dos 10, gravação; o `baixar` reusa os caches de Crônicas, Reis e Samuel), `esd-lat-comum.py`,
  `_esdras_gregos.py` e `_esdras_mod_passagens.py`. `esd-gregos-relatorio.py` fecha o grupo grego. Refazer tudo: `esd-tudo.py`
  (não rodado inteiro).
- **A pré-pesquisa só baixa e corta**; quase todos os cortes são **aproximados** (campo «Cobre»): conferir na fonte antes de citar.
- **Paralelos**: Esd 1,1-3 = 2 Cr 36,22-23 (base de lá); Esd 2 ≈ Ne 7; Esd 5–6 com Ag 1–2 e Zc 1–8; Ciro em Is 44–45; os
  setenta anos em Jr 25 e 29 e Dn 9; Esd 9–10 com Dt 7 e Ne 13. Ne, Is, Jr, Ag, Zc, Dn ainda sem pasta (os `_pistas-*-paralelos.md`).

## 1. Numeração

Nova Vulgata = hebraico = Vulgata («I Esdrae»; Neemias é «II Esdrae»). LXX: Ἔσδρας Β 1–10 (Esd + Ne num livro só). O apócrifo
Esdras A (LXX Ἔσδρας Α; Vg «III Esdrae», apêndice) tem paralelos (1 Esdr 2 ≈ Esd 1; 5,7–9,55 ≈ Esd 2–10 e Ne 8) e o episódio
próprio dos três pajens de Dario (1 Esdr 3–4, Zorobabel, «a verdade vence»), muito citado pelos Padres: só como pista (cap. 2).
Esd 4,8–6,18 e 7,12-26 em aramaico.

## 2. Quantos textos por capítulo

186 textos (69 orientais, gregos incluídos), contados em `base/` (sem os `_ausentes`/`_pistas`).

| Esd | textos | orient. | Esd | textos | orient. |
|---|---|---|---|---|---|
| 1 | 24 | 9 | 6 | 18 | 7 |
| 2 | 18 | 6 | 7 | 16 | 7 |
| 3 | 19 | 8 | 8 | 18 | 6 |
| 4 | 17 | 6 | 9 | 20 | 7 |
| 5 | 18 | 7 | 10 | 18 | 6 |

Nenhum capítulo sem comentário corrido: Beda, Glosa, Lápide, Caetano e Dionísio cobrem os 10. Mais fracos: 7 (Esdras escriba;
nos modernos só a Catena e os textos sobre o livro), 9 (Glosa 32 linhas), 5. Os gregos e siríacos são todos **passagens** achadas
por palavra-chave/LXX (nenhum Padre grego comentou Esdras): falsos positivos prováveis.

## 3. Latinos (`esd-lat-*`)

- `beda` *In Ezram et Neemiam* L. I–II (PL 91, Corpus 8457): o comentário principal, alegórico; os «capita» são de Beda (I=1,
  II=2, III=3, IV=3/4, V=4, VI=5, VII–VIII=6, IX=7, X–XI=8, XII=9, XIII=9/10, XIV=10); IV e XIII cortados por aproximação.
- `glosa` Liber I Esdrae (PL 113, Corpus 8951): os 10, exatos; prólogo de Jerônimo no 1; curta em 9, 5, 4.
- `lapide` *Commentaria in Esdram* (Lyon t. II, OCR no cache de 1samuel; no 1, também o Proemium e o Prologus), `caetano`
  (1533, OCR gótico ruim; o 1 leva o fim do comentário a 2 Cr 36,22-23), `dionisio` (*Enarratio*, ed. 1551, archive.org
  `bub_gb_5Y9z9osxBkQC`; o volume de 1552 do cache não tem Esdras; 1 cap. de erro possível). Conferir na imagem antes de citar.
- `comestor` *Historia scholastica* (PL 198, Corpus 11575; narrativa, em dois blocos; aproximado), `isidoro` *Quaestiones* «In
  Esdram» (PL 83, tudo no 1), `pseudojeronimo` (só a nota a 2 Cr 36,22 = Esd 1,1).
- Sem comentário a Esdras: Rábano (a pista de `2cr-lat-pistas.py` que lhe atribui «In Esdram» está errada), Hugo, Angelômo,
  Alcuíno, Ruperto, Pseudo-Beda, Aurora; remissões «I Esdr.» em `_pistas-lat-citacoes.md`.

## 4. Gregos e orientais (`esd-gregos-*`, `esd-ori-*`)

- Passagens por palavra-chave/LXX: Eusébio (Ciro, as setenta semanas; o grosso útil), Cirilo (*In XII prophetas*: Zorobabel e o
  Templo, paralelo de Esd 3 e 5–6), Crisóstomo (*Adv. Judaeos*, *In Danielem*), Orígenes, Atanásio; Teodoreto só no paralelo de
  2 Cr 36. A *Synopsis* do Ps.-Atanásio resume o livro (9 caps.).
- `ori-siriaco`: Afraates e Efrém (6 arquivos, em 1, 3, 4, 6, 9); os de fora da comunhão só como pista.
- Nada: Procópio, catenas (nenhuma edição), Hipólito (sem PDF), o Efrém de Assemani; Basílio, Nissa e Nazianzo sem trecho.

## 5. Passagens e modernos (`esd-mod-*`)

Agostinho (9 caps.; *Cidade de Deus* 18), Jerônimo (10; ruído de Is, Ag, Zc), outros Padres latinos (8), medievais com Beda fora do
comentário (9), Ambrósio (4), Gregório Magno (3), Catena aurea (6, por nome), Suma (4 e 10; «III Esdr.» só pista), liturgia
(Esd 1,1-6; 6,7-8.12.14-20; 9,5-9: 25ª semana do Tempo Comum, ano ímpar), Escrivá (só Esd 5,11, pista), os Padres sobre o
escriba Esdras e o livro (no 7). Bernardo sem trecho. Não varridos: Prólogo de Jerônimo a Esdras (PL 28; o da Glosa está no 1),
Catecismo, Papas, santos modernos: buscar na pesquisa de cada capítulo (1, 3,10-13, 9).
