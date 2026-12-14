# II Reis: mapa das fontes (pré-pesquisa de 2026-12-14)

Mapa de II Reis (25 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo (branch `2reis-base`), dos
relatórios dos três grupos (latinos; gregos e orientais; passagens e modernos).

- **Onde estão os textos**: `2reis/<ccc>/base/<autor>-<obra>.md`; índice `2reis/<ccc>/BASE.md` (`ferramentas/base-indice.py`);
  em cada `base/`, os `_ausentes-<grupo>*.md` e `_pistas-<grupo>*.md`.
- **Scripts**: `pesquisa/ferramentas/base/2rs-{lat,gregos,ori,mod}-*.py` (34 + o módulo `2rs-lat-comum.py`, corte dos latinos por
  4-gramas da NV). Módulos: `_2reis_comum.py` (Nova Vulgata `ii-regum`, LXX `2/4Kgs`, `KW_LAT` dos 25, gravação; o `baixar` reusa
  os caches de I Reis e de II e I Samuel), `_2reis_gregos.py` (varredura dos gregos por palavra-chave, `REGRAS_2RS`) e
  `_2reis_mod_passagens.py` (notas de Migne «(IV Reg. N, v)» convertidas à NV, mais palavras-chave por capítulo). Refazer tudo:
  `2rs-tudo.py`. Num cache limpo, ter antes `pesquisa/cache/1reis/`, `2samuel/` e `1samuel/` (na worktree, link para o da pasta
  principal).
- **A pré-pesquisa só baixa e corta**; quase todos os cortes são **aproximados** (campo «Cobre»): conferir na fonte antes de citar.
- **khazarzar.skeptik.net fora do ar**: PDFs da PG pelo Wayback (`web.archive.org/web/2024id_/<url>`; repetir se falhar).

## 1. Numeração

Nova Vulgata = hebraico. Vulgata/Clementina: «IV Regum»; LXX: 4 Reinos (Βασιλειῶν Δ); Migne cita «IV Reg.». **Vg 11,21 = hebr.
12,1** e Vg 12,1-21 = hebr. 12,2-22: o que os latinos citam do 12 está um versículo abaixo. Rábano e Angelômo numeram os capítulos
de outro jeito em 6–11 e 15–17 (MAPA nos scripts); Procópio usa os 22 capítulos de Lavater (o hebr. 7 dentro do 6). Os arquivos
estão pelo capítulo da NV.

## 2. Quantos textos por capítulo

625 textos (235 orientais, gregos incluídos), contados em `base/` (sem os `_ausentes`/`_pistas`).

| 2 Rs | textos | orient. | 2 Rs | textos | orient. | 2 Rs | textos | orient. |
|---|---|---|---|---|---|---|---|---|
| 1 | 28 | 9 | 10 | 24 | 12 | 19 | 36 | 22 |
| 2 | 36 | 14 | 11 | 21 | 7 | 20 | 28 | 9 |
| 3 | 23 | 7 | 12 | 17 | 5 | 21 | 19 | 7 |
| 4 | 29 | 7 | 13 | 27 | 12 | 22 | 24 | 10 |
| 5 | 32 | 10 | 14 | 22 | 8 | 23 | 23 | 8 |
| 6 | 28 | 8 | 15 | 21 | 7 | 24 | 24 | 7 |
| 7 | 16 | 5 | 16 | 19 | 4 | 25 | 22 | 5 |
| 8 | 19 | 7 | 17 | 36 | 20 | | | |
| 9 | 24 | 12 | 18 | 27 | 13 | | | |

Fracos: 2 Rs 7 (16), 12 (17), 8, 16 e 21 (19). Nos latinos: 8 e 10 (6 cada), 9, 19 e 21 (7). Nos gregos: 7 (só Efrém e siríacos),
24–25 (só Efrém, Synopsis e siríacos). Nos modernos: 7, 8, 10, 11, 12, 14. Fortes: Elias e Eliseu (1–2, 4–6), Ezequias e
Senaquerib (18–20), Josias (22–23), Samaria (17).

## 3. Latinos (`2rs-lat-*`)

- `rabano` In libros Regum IV (PL 109), `glosa` Glossa (PL 113, texto próprio de IV Regum): exatos pelo CAPUT; Rábano sem o 8 (o
  caput que serve a dois capítulos vai inteiro aos dois); a Glosa tem os 25, com 8, 10 e 22 curtos. `angelomo` (PL 115): sem 8 e
  10; faltam no Corpus os títulos VIII, X, XXI e XXII (divisão por palavras-chave; 21–22 do «CAPP. XXI et XXII»).
- `isidoro` Quaestiones (8 caps.: 1, 2, 4, 6, 20, 24, 25; o VIII, da transmigração, é lido em Jr 29). `beda-quaestiones`: Beda XXX
  q. (q. 18–30: 11, 12, 14, 17, 18, 20, 22, 23, 24) e Pseudo-Beda (os caps. de Isidoro). `hugo` Adnotatiunculae (7 notas: 3, 5, 6,
  8, 13, 16, 19). `ruperto` De Trinitate L. V c. 16–38 (1–7, 11, 13; acaba em Atalia). `comestor` (os 25, pelos 47 CAP.; um CAP.
  pode ir a 2 caps.). `aurora` (dísticos da Recapitulatio: 2, 4, 5, 15, 20, 23, 25).
- `lapide` (Lyon t. II; os 25 pelas SYNOPSIS, ±1 página; OCR bom), `caetano` (1533, OCR ruim; 7, 13, 16, 20, 22 acertados à mão),
  `dionisio` (1552, OCR ruim; sem 13 e 19; pode errar 1–2 caps.). Conferir na imagem antes de citar.
- Sem nada para 2 Rs: Beda *De templo* (pista em 12, 16, 25). Pistas (`_pistas-lat-*`): Nicolau de Lira em todos; Pedro Damião e
  Ricardo de São Vítor em 1–2; Aurora inteira (Beichner 1965); Josefo em 20, 22, 23; Is 36–39 no 19.

## 4. Gregos e orientais (`2rs-gregos-*`, `2rs-ori-*`)

- `teodoreto` Quaestiones in IV Regnorum (PG 80, ~737–801; 57 perguntas): 1–6, 8–23 (sem 7, 24, 25); as perguntas 19, 49, 52 e 54
  cobrem vários capítulos e se repetem em cada um.
- `procopio` Commentarii in IV Regum (PG 87/1 ~1181–1201, OCR archive.org): 1–6, 8–23; fronteiras pelos «CAP.»/«ΚΕΦΑΛ.»; grego do
  OCR ruim, colunas estimadas.
- `cirilo` Fragmenta in Regum Δʹ (PG 69, 693–696; 9 fragmentos): 5, 17, 18, 19. `origenes` Fragmenta 21 (2 Rs 2,16) e 22 (20,18,
  misto com 1 Sm 2).
- `crisostomo`: não há homilia sobre II Reis; janelas das homilias de Elias (de 1 Rs) e de 7 sermões *In ascensionem* (a subida de
  Elias) em 1, 2, 6. `padres`: Basílio, Nissa, Atanásio, Nazianzo e obras menores de Crisóstomo por palavra-chave (17 arquivos: 2,
  7, 9, 13, 15, 17–20, 23; o 15 quase todo de *In illud Vidi Dominum*, sobre Ozias) e a Synopsis do Ps.-Atanásio (1–3, 8–25).
- `ori-efrem` In secundum Regnorum (Assemani, latim; atribuído): os 25, aproximado (10, 12–15, 19, 20, 22 à mão); OCR com s longo e
  restos de siríaco. `ori-siriaco` (Digital Syriac Corpus × Peshitta): 11–25, sobretudo Afraates (a Dem. 23 aparece em quase
  todos); falsos positivos por paralelos (Is 36–39, 2 Cr, Jr 52). Fora da comunhão: só pista.
- Pistas não seguidas: Cirilo *In Isaiam* 36–37; Orígenes *In Lucam* (Naamã, Lc 4,27) e *Comm. in Ioh.*; Jacó de Sarug (Bedjan);
  Isho`dad e bar Salibi (só pista).

## 5. Passagens e modernos (`2rs-mod-*`)

Agostinho (20 caps., 125 trechos), Ambrósio (21; e, exatos, *De Elia* em 2 e 4, *De mysteriis* no 5 e *De sacramentis* em 5 e 6:
Naamã e o machado), Jerônimo (25; ruidoso: *De nominibus Hebraicis*, Daniel, Oseias), Gregório Magno (16), outros Padres (20),
medievais (24), Bernardo (13), Suma (12), Catena aurea (17 lectios em 1, 2, 4, 5, 8, 11, 12, 14), liturgia (10 caps.: 2, 4, 5, 11,
17, 19, 22–25; a sunamita no 13º domingo A, os pães no 17º B, Naamã no 28º C e na segunda-feira da 3ª semana da Quaresma; no
Ofício das Leituras só 2,1-15), Escrivá (só 2 Rs 5,10, *En diálogo* n. 50). Pseudo-Jerônimo *Quaestiones hebraicae*: o texto do
Corpus (PL 23) não tem IV Regum. Pistas: Catecismo § 2684 (2 Rs 2,9); Francisco, Angelus de 30/1/2022 (Naamã). Teresa, João da
Cruz, Sales, Newman não varridos. Palavras-chave podem errar o capítulo (Acab, Jeú, Joás, Ezequias e Josias servem também a 2 Cr).

Achado de passagem: no `1rs-mod-catena.py`, Lc 9,54 está em Lc 9 l. 6-7; a lectio certa é a l. 11.
