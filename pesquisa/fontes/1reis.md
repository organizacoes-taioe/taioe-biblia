# I Reis: mapa das fontes (pré-pesquisa de 2026-12-13)

Mapa de I Reis (22 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo (branch `1reis-base`), dos
relatórios dos três grupos (latinos; gregos e orientais; passagens e modernos).

- **Onde estão os textos**: `1reis/<ccc>/base/<autor>-<obra>.md`; índice `1reis/<ccc>/BASE.md` (`ferramentas/base-indice.py`);
  em cada `base/`, os `_ausentes-<grupo>*.md` e `_pistas-<grupo>*.md`.
- **Scripts**: `pesquisa/ferramentas/base/1rs-{lat,gregos,ori,mod}-*.py` (36 + o módulo `1rs-lat-comum.py`, corte dos latinos por
  4-gramas da NV). Módulos: `_1reis_comum.py` (Nova Vulgata `i-regum`, LXX `1/3Kgs` com os caps. 20/21 devolvidos à ordem hebraica,
  `KW_LAT` dos 22, gravação; o `baixar` reusa os caches de II e I Samuel) e `_1reis_mod_passagens.py` (notas de Migne
  «(III Reg. N, v)» convertidas à NV, mais palavras-chave por capítulo). Refazer tudo: `1rs-tudo.py`. Num cache limpo, ter antes
  `pesquisa/cache/2samuel/` e `1samuel/` (na worktree, link para o da pasta principal); o `cache/1reis/` tem links simbólicos para
  PDFs de Teodoreto, Orígenes e Cirilo dos caches de Samuel.
- **A pré-pesquisa só baixa e corta**; quase todos os cortes são **aproximados** (campo «Cobre»): conferir na fonte antes de citar.
- **khazarzar.skeptik.net fora do ar**: PDFs da PG pelo Wayback (`web.archive.org/web/2024id_/<url>`; o 1º pedido às vezes falha,
  repetir resolve).

## 1. Numeração

Nova Vulgata = hebraico. Vulgata/Clementina: «III Regum»; LXX: 3 Reinos (Βασιλειῶν Γ); Migne cita «III Reg.». **Vg 4,21-34 =
hebr. 5,1-14** (o hebr. 5,15-32 = Vg 5,1-18): tudo o que os latinos comentam de Vg 4,21-34 está no 5. Na LXX os caps. 20 e 21 vêm
trocados (Nabot antes de Ben-Hadad): os arquivos seguem a ordem hebraica. Os arquivos estão pelo capítulo da NV.

## 2. Quantos textos por capítulo

574 textos (185 orientais), contados em `base/` (sem os `_ausentes`/`_pistas`).

| 1 Rs | textos | orient. | 1 Rs | textos | orient. | 1 Rs | textos | orient. |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 9 | 9 | 20 | 5 | 17 | 33 | 12 |
| 2 | 26 | 8 | 10 | 30 | 8 | 18 | 34 | 12 |
| 3 | 26 | 6 | 11 | 27 | 7 | 19 | 34 | 14 |
| 4 | 19 | 6 | 12 | 25 | 7 | 20 | 23 | 9 |
| 5 | 26 | 7 | 13 | 20 | 6 | 21 | 33 | 14 |
| 6 | 31 | 9 | 14 | 18 | 5 | 22 | 25 | 10 |
| 7 | 22 | 3 | 15 | 16 | 5 | | | |
| 8 | 35 | 14 | 16 | 22 | 9 | | | |

Fracos: 1 Rs 15 (16), 14 (18), 4 (19: dos latinos só Comestor, Lápide, Caetano e Dionísio; Rábano, Glosa e Angelômo não comentam
Vg 4,1-20), 9 e 13 (20). Nos gregos: 7 (templo e colunas: só Teodoreto, Procópio, Efrém), 13–15, 4, 9. Nos modernos: 1, 4, 9,
13–16, 20, 22. Reforço natural: Nicolau de Lira (Postilla), Pedro Damião e Ricardo de São Vítor (17–19; 6–8), Hugo de São Caro.
Elias (17–19) e Nabot (21) têm muito, e os Salomões (3, 8, 10) também.

## 3. Latinos (`1rs-lat-*`)

- `rabano` In libros Regum III (PL 109), `glosa` Glossa (PL 113): 1–3, 5–22, exatos pelo CAPUT (5 = CAPUT IV+V; Rábano: XIV =
  14–15 por divisão, XV = 16, XVI+XVII = 17). `angelomo` (PL 115): idem; 10–12 e 14–15 por divisão (faltam os títulos XI, XII,
  XV no Corpus), ±6 linhas.
- `isidoro` Quaestiones (8 caps. alegóricos: 1, 3, 5–8, 10–12, 17–18). `beda-quaestiones`: Beda XXX q. (q. 11–17: 6, 8, 16, 20) e
  Pseudo-Beda (mesmos caps. de Isidoro, dependente dele). **`beda-templo` De templo Salomonis** (PL 91): 5 (Epístola + I–IV),
  6 (V–XVII), 7 (XVIII–XXV), exato; não trata do 8. `hugo` Adnotatiunculae (12 notas: 6–12, 14, 18–21). `ruperto` De Trinitate
  L. III c. 1–32 e «L. V» c. 1–15 (continuação de III Reg): 1, 2, 6–12, 17–19, 21; nada para 3–5, 13–16, 20, 22. `comestor`
  (1–22, pelos 40 CAP.; um CAP. pode ir a 2 caps.). `aurora` (só dísticos da Recapitulatio: 3, 5, 6, 8, 10, 12, 17).
- `lapide` (Lyon t. II; 1–22, ±1 página; 4/5 e 6/7 à mão), `dionisio` (1552, OCR ruim, blocos de 70 linhas: pode errar 1–2
  caps.), `caetano` (1533, OCR ruim; 3, 6, 7, 14, 22 acertados à mão). Conferir na imagem antes de citar.
- Sem nada para 1 Rs: Beda In Samuelem, Ps.-Gregório. Pistas (`_pistas-lat-*`): Nicolau de Lira (só OCR antigo), Pedro Damião
  (PL 144–145, Elias), Ricardo de São Vítor, Beda De tabernaculo e Ps.-Beda «Aliquot quaestiones» para a arca do 8, Aurora inteira
  (Beichner 1965).
- Alegoria cristã concentrada em: 3 (o juízo de Salomão), 5–8 (o templo), 10 (a rainha de Sabá), 17–19 (Elias).

## 4. Gregos e orientais (`1rs-gregos-*`, `1rs-ori-*`)

- `teodoreto` Quaestiones in III Regnorum (PG 80, ~665–760; 68 perguntas): 1–22; perguntas longas em 2 caps. (aprox.).
- `procopio` Commentarii in III Regum (PG 87/1 ~1148–1180, OCR archive.org): 1–22; latim pelos «CAP.» do OCR, grego ligado por
  semelhança com Teodoreto (aprox.). O latim segue a Vulgata («CAP. XX [XXI]» traz Nabot e depois o 20).
- `origenes` Fragmenta 19 (1 Rs 2) e 20 (1 Rs 19). `cirilo` Fragmenta in Regum Γʹ (PG 69, 689–693; 12 fragmentos): 1, 3, 8, 10,
  11, 12, 20, 21.
- `crisostomo` (só Elias): In Eliam prophetam (PG 56), In Heliam et viduam (PG 51) no 17; In ss. Petrum et Heliam (PG 50,
  atribuída) no 17–19. Nenhuma homilia sobre o templo, Nabot, Miqueias ou Jeroboão.
- `padres`: janelas de Basílio, Nissa, Atanásio, Nazianzo e 29 obras menores de Crisóstomo (~23 arquivos, sobretudo 16–22), por
  palavra-chave (a LXX quase nunca é citada à letra); Synopsis do Ps.-Atanásio em 1, 4, 5, 6, 10, 12.
- `ori-efrem` In primum Regnorum, qui et tertius (Assemani, latim; atribuído): 1–22, ± dezenas de linhas (6, 8–12 à mão).
  `ori-siriaco` (Digital Syriac Corpus, 4-gramas da Peshitta): ~75 arquivos (Afraates, Efrém, Liber Graduum, Jacó de Sarug…), com
  falsos positivos por paralelos (2 Cr, 2 Rs, Salmos). Dionísio bar Salibi, Isho`dad, Narsai etc.: só pistas.
- Pistas não seguidas: Orígenes Comm. in Ioh. VI (Elias e o Batista); Cirilo In Lucam 4,25-26; Basílio De Spiritu Sancto, Hom.
  famis et siccitatis; Nazianzo Or. 14, 28, 38–45; Nissa Vita Mosis II (o Horeb); Crisóstomo In illud Vidi Dominum (o templo);
  Afraates Dem. 3–4; Jacó de Sarug sobre Elias e a viúva (Bedjan). Procópio, Teodoreto e a catena de Cirilo repetem-se: citar o
  autor original.

## 5. Passagens e modernos (`1rs-mod-*`)

Ambrósio: **De Nabuthe inteiro no 21** (exato) e De Elia et ieiunio, §§ sobre Elias (17–19, exatos); outras obras em 21 caps.
Agostinho (18 caps.; De civ. Dei XVII sobre Salomão por palavra-chave), Jerônimo (22; ruidoso em 2, 3, 12), Pseudo-Jerônimo
Quaestiones hebraicae (só 1–4, 6, 7: tratar como pseudo), Gregório Magno (18), outros Padres (21), medievais (22), Bernardo (13;
falsos positivos do Cântico por «Salomão»), Suma (14), Catena aurea (10: Mt 12,42, Lc 11,31, Mt 6,29; 17: Lc 4,25-26; 18: Lc 9,54,
que é mais de 2 Rs 1; 19: a Transfiguração), liturgia (14 caps.: 1–3, 8, 10–13, 16–19, 21, 22), Escrivá (pistas em 2, 3, 5, 19,
22). Pistas: Catecismo §§ 2581–2584 (Elias e a oração), 332, 436, 1295, 2130, 2538, 2580, 2766 (1295 e 696 a conferir); Bento XVI
(audiência 15/6/2011, 1 Rs 18; Angelus 24/7/2011, 1 Rs 3,9); Francisco (audiência 7/10/2020, Elias; Nabot em 16/6/2014 e
24/2/2016). Teresa, João da Cruz (a brisa de 1 Rs 19,12: ligação não confirmada), Sales, Afonso, Granada e Bossuet não varridos.
Palavras-chave podem errar o capítulo (Semei, Acab, Roboão, Gabaon e Salomão servem a vários livros).
