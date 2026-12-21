# Judite: mapa das fontes (pré-pesquisa de 2026-12-21)

Mapa de Judite (16 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo (branch `judite-base`), dos
relatórios dos três grupos (latinos; gregos e orientais; passagens e modernos), guardados em `pesquisa/cache/judite/relatorios/`.

- **Onde estão os textos**: `judite/<ccc>/base/<autor>-<obra>.md`; índice `judite/<ccc>/BASE.md` (`ferramentas/base-indice.py`);
  em cada `base/`, os `_ausentes-<grupo>*.md` e `_pistas-<grupo>*.md`.
- **Scripts**: `pesquisa/ferramentas/base/jdt-{lat,gregos,ori,mod}-*.py`. Módulos: `_judite_comum.py` (Nova Vulgata «Liber Iudith»,
  LXX `Jdt`, `KW_LAT` dos 16, gravação; o `baixar` reusa os caches de Tobias, Neemias, Esdras, Crônicas, Reis e Samuel),
  `jdt-lat-comum.py`, `_judite_gregos.py` e `_judite_mod_passagens.py`. `jdt-gregos-relatorio.py` fecha o grupo grego.
  Refazer tudo: `jdt-tudo.py` (não rodado inteiro; num cache limpo, antes o `tb-tudo.py` e os anteriores).
- **A pré-pesquisa só baixa e corta**; quase todos os cortes são **aproximados** (campo «Cobre»): conferir na fonte antes de citar.

## 1. Texto e numeração

Sem original hebraico. A nossa tradução segue o grego (LXX), com a versificação da Nova Vulgata, que acompanha o grego. A
**Vulgata de Jerônimo** (feita de um texto aramaico, «mais pelo sentido que palavra por palavra») é cerca de um quinto mais curta,
tem versículos próprios e numera os versículos de outro modo; os capítulos quase coincidem. **Os latinos antigos comentam e citam
pela Vg**: conferir o versículo pelo conteúdo. Os gregos citam a LXX.

## 2. Quantos textos por capítulo

176 textos (35 gregos e orientais), contados em `base/` (sem os `_ausentes`/`_pistas`).

| Jdt | textos | orient. | Jdt | textos | orient. |
|---|---|---|---|---|---|
| 1 | 17 | 4 | 9 | 13 | 2 |
| 2 | 8 | 2 | 10 | 9 | 1 |
| 3 | 6 | 0 | 11 | 8 | 0 |
| 4 | 5 | 0 | 12 | 9 | 0 |
| 5 | 10 | 2 | 13 | 21 | 8 |
| 6 | 6 | 0 | 14 | 10 | 1 |
| 7 | 11 | 3 | 15 | 11 | 2 |
| 8 | 19 | 8 | 16 | 13 | 2 |

Comentário corrido em todos os 16: Rábano, Lápide, Dionísio e a Glosa; Comestor em 13. Fortes: 13 (a morte de Holofernes; «Tu
gloria Ierusalem»), 8 (a viúva casta: Jerônimo, Ambrósio, Fulgêncio) e 1 (as menções gerais do livro). Fracos: 4, 3, 6, 2, 11, 12
(nenhum grego em 3, 4, 6, 11 e 12).

## 3. Latinos (`jdt-lat-*`)

- **Rábano Mauro**, *Expositio in librum Judith* (PL 109, 539–592; Corpus 8908): o comentário principal, alegórico (Judite = a
  Igreja; Holofernes = o diabo). Corte exato pelos 16 CAPUT; o cap. 1 leva a carta à imperatriz Judite e o prefácio; 14 curto, 16 longo.
- **Glossa ordinaria**, *Liber Judith* (PL 113; Corpus 8960): corte exato; curta em quase todos (cap. 4: 7 linhas); quase toda de Rábano.
- **Lápide**, *Commentaria in Judith* (Lyon t. II, OCR no cache `1samuel`, l. 112493–117378): 16 caps. pelos CAPUT/SYNOPSIS (±1
  página); OCR médio; no cap. 9 o cabeçalho se perdeu; o cap. 1 inclui o Argumentum.
- **Dionísio Cartuxo**, *Enarratio in Judith* (1551, OCR `bub_gb_5Y9z9osxBkQC`, cache `esdras`, l. 28442–30266): 16 caps.; OCR ruim;
  3, 8 e 14 cortados pelo conteúdo (o 8 pode começar tarde).
- **Comestor**, *Historia libri Judith* (PL 198; Corpus 11575): narrativa curta; sem trecho em 2, 5 e 6; corte aproximado.
- Pistas: `_pistas-lat-citacoes` (60 remissões «Judith N» de Migne em 39 obras do cache), `_pistas-lat-paralelos` (Jz 4–5, 1 Sm 17,
  Êx 15, 2 Rs 19) e `_pistas-lat-extras`.
- **Não comentam** (`_ausentes-lat-obras`): Caetano (tem Judite por apócrifo), Beda, Hugo de São Vítor, Angelomo, Alcuíno.
  **Sem texto acessível**: Nicolau de Lira, Hugo de São Caro (pistas).

## 4. Gregos e orientais (`jdt-gregos-*`, `jdt-ori-siriaco`)

Nenhum Padre grego comentou o livro; há só passagens, achadas por nome, frase típica e LXX (janelas aproximadas; capítulo por
palavra-chave). 33 arquivos gregos:

- Padres apostólicos (1 Clemente 55, Constituições Apostólicas): caps. 1, 8, 9, 13, 15.
- Atanásio e pseudo-Atanásio (Carta festal 39, sobre o cânon, e outras): 1, 5, 7, 8, 10, 13, 15, 16.
- Orígenes: 1, 2, 7, 8, 9, 13, 14. Clemente de Alexandria (*Stromata*): 8, 13. Eusébio: 2, 5, 7. Crisóstomo: 13.
  Cirilo de Jerusalém, Dídimo, Epifânio, Anfilóquio: 8, 13, 16.
- Sem ocorrência: Basílio, os dois Gregórios, Cirilo de Alexandria, Damasceno, Pseudo-Dionísio, Teodoreto. Catenas: nenhuma edição.
  Metódio (PG 18) e Hipólito (PG 10): sem captura no Wayback (pista).
- Siríaco: busca só por nome (não há Peshitta de Judite no ETCBC); 2 arquivos no cap. 8, **provável falso positivo** (a palavra
  também quer dizer «judaica»); Efrém e Afraates, nada.

## 5. Passagens e modernos (`jdt-mod-*`)

- **Jerônimo**: *Praefatio in librum Judith* (PL 29, 37–40; corte exato, cap. 1); cartas 22, 54 (a Fúria) e 79 (a Salvina), no cap. 8.
- **Ambrósio**: *De viduis* 7 (forte no cap. 8), *De officiis* III, 13, *De virginibus*, *De Elia et ieiunio* (ruído provável em 10 e 12).
- **Agostinho** e pseudo-Agostinho: cita pouco (27 trechos em 11 caps.).
- **Outros Padres latinos**: Tertuliano (*De monogamia*), Cipriano, Fulgêncio de Ruspe (cartas), Isidoro, Cassiodoro, Paulino de Nola.
- **Poetas**: Prudêncio (*Psychomachia*), Dracôncio, Venâncio, Aldelmo (*De laudibus virginitatis*): caps. 1, 8, 13.
- **Medievais** (Alcuíno a Pedro de Blois): 88 trechos em 13 caps., com muito ruído provável em 1 e 13. **Bernardo**: 1, 13, 16.
- **Suma de Tomás**: caps. 6, 9, 14; a mentira de Judite (II-II, q. 110, a. 3) como pista em 1 e 11.
- **Liturgia** (Lecionário, Felix Just): Jdt 8,2-8 (Comum das viúvas) e 13,18-19 (responsorial mariano); o cântico de Jdt 16 nas
  Laudes e o «Tu gloria Ierusalem» (Jdt 15) ficaram «a conferir».
- **Só pistas**: Escrivá (Carta 29, n. 28, sobre Jdt 8,9-13; *Amigos de Deus* 286), Catecismo (n. 64, 120, 489, 2585), João Paulo II
  (audiência de 29/08/2001, sobre o cântico de Jdt 16).
- Sem ocorrência: Gregório Magno, *Catena aurea*. Falhou: Pedro Damião, *Sermones* (erro do servidor do Corpus Corporum); Boaventura
  (fora do Corpus). Não varridos: os outros papas e as catequeses de João Paulo II sobre as mulheres do Antigo Testamento.
