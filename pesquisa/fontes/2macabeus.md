# II Macabeus: mapa das fontes (pré-pesquisa de 2026-12-23)

Mapa de II Macabeus (15 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo (branch `2macabeus-base`), dos
relatórios dos três grupos (latinos; gregos e orientais; passagens e modernos), guardados em `pesquisa/cache/2macabeus/relatorios/`.

- **Onde estão os textos**: `2macabeus/<ccc>/base/<autor>-<obra>.md`; índice `2macabeus/<ccc>/BASE.md` (`ferramentas/base-indice.py`);
  em cada `base/`, os `_ausentes-<grupo>*.md` e `_pistas-<grupo>*.md`.
- **Scripts**: `pesquisa/ferramentas/base/2mc-{lat,gregos,ori,mod}-*.py`. Módulos: `_2macabeus_comum.py` (Nova Vulgata «Liber II
  Maccabaeorum», LXX `2Mac`, `KW_LAT` dos 15, gravação; o `baixar` reusa os caches de I Macabeus para trás), `2mc-lat-comum.py`,
  `_2macabeus_gregos.py` e `_2macabeus_mod_passagens.py`. `2mc-gregos-relatorio.py` fecha o grupo grego. Refazer tudo:
  `2mc-tudo.py` (não rodado inteiro; num cache limpo, antes o `1mc-tudo.py` e os anteriores).
- **A pré-pesquisa só baixa e corta**; quase todos os cortes são **aproximados** (campo «Cobre»): conferir na fonte antes de citar.

## 1. Texto e numeração

Escrito em grego (resumo de Jasão de Cirene); a nossa tradução segue a LXX, com a versificação da Nova Vulgata. A Vulgata do livro
(Vetus Latina revista) segue o grego de perto: capítulos iguais, versículos com diferença de um ou dois números aqui e ali. Os
latinos citam pela Vulgata; os gregos, pela LXX.

**Risco inverso do de I Macabeus**: Judas, Nicanor, Antíoco, Lísias e Górgias estão nos dois livros; o que parecia de 1 Mc foi
à pista (sobretudo no cap. 1). «Os Macabeus» dos Padres são os sete irmãos e Eleazar: aqui é o lugar deles (caps. 6–7).

## 2. Quantos textos por capítulo

280 textos (62 gregos e 27 siríacos), contados pelo `BASE.md`.

| 2 Mc | textos | 2 Mc | textos | 2 Mc | textos |
|---|---|---|---|---|---|
| 1 | 23 | 6 | 31 | 11 | 10 |
| 2 | 13 | 7 | 71 | 12 | 27 |
| 3 | 17 | 8 | 9 | 13 | 5 |
| 4 | 16 | 9 | 9 | 14 | 12 |
| 5 | 10 | 10 | 13 | 15 | 14 |

Comentário corrido nos 15: Rábano, Lápide, Dionísio e a Glossa com a Postilla de Lira (Veneza 1603). Fortes: 7 (os sete irmãos;
7,28, a criação do nada), 6 (Eleazar), 12 (a oração pelos mortos, 12,43-46) e 14 (Razis). Fracos: 13, 8, 9, 5, 11 (só os
corridos e passagens de máquina).

## 3. Latinos (`2mc-lat-*`)

- **Rábano Mauro**, *Commentaria in libros Machabaeorum*, livro II (PL 109; Corpus 8904): corte exato pelos 15 «CAPUT»; curtos 2,
  9, 13; o 12 é longo (oração pelos mortos).
- **Lápide**, *Commentaria in II Machabaeorum* (Lyon t. II, OCR no cache `1samuel`): os 15, pelos CAPUT/SYNOPSIS (±1 página); o 7 é
  o maior (~1300 linhas); OCR perde os números de versículo.
- **Dionísio Cartuxo** (1551, OCR no cache `esdras`): 1–13 pelos marcadores; 14 e 15 aproximados. OCR muito ruim.
- **Glossa ordinária com Nicolau de Lira** (e Paulo de Burgos), Veneza 1603, t. 4 (archive.org `bibliorumsacror04strauoft`): os 15;
  OCR ruim, colunas embaralhadas; títulos mal lidos nos caps. 2, 3, 7, 8, 12, 15 (aproximados). Conferir na imagem.
- **Comestor**, *Historia scholastica* (PL 198): resumo curto, caps. 1, 2, 3, 6, 7, 10, 11, 12, 15; aproximado.
- **Ruperto**, *De victoria Verbi Dei* IX–X: sete trechos (caps. 1, 2, 4, 5, 6, 7, 10; escolha do script). **Isidoro**: *Prooemia*
  (cap. 1) e *Quaestiones* «De Machabaeis» (cap. 7).
- Pistas: `_pistas-lat-citacoes` (164 remissões «II Machab.» de Migne em 81 obras; 64 no cap. 7), paralelos com 1 Mc, extras.
- **Não comentam**: Caetano (apócrifo), Beda, Alcuíno, Angelomo, Walafrido, Haimo. **Sem texto**: Hugo de São Caro (tomo V de Lyon
  fora do archive.org), Josefo latino, 4 Macabeus em latim.

## 4. Gregos e orientais (`2mc-gregos-*`, `2mc-ori-siriaco`)

Nenhum Padre grego comentou o livro seguidamente, mas há **obras inteiras sobre os Macabeus** (arquivos `*-inteira.md`, repartidas
entre o cap. 6 e o 7 por palavra-chave): Gregório Nazianzeno, Or. 15 (PG 35); Crisóstomo, *De Maccabaeis* I–III (PG 50) e *De
Eleazaro et septem pueris* (PG 63, autoria a conferir); Orígenes, *Exhortatio ad martyrium* 22–27 (§ 22 no 6, 23–27 no 7).
O resto são passagens (nome, frase, LXX; janelas aproximadas): Eusébio, Atanásio, Cirilo de Alexandria e de Jerusalém, Teodoreto,
Damasceno, Clemente, Basílio, Nissa, apostólicos, outros. Gregos por capítulo: 1:6, 2:2, 3:6, 4:6, 5:1, 6:10, 7:20, 8:1, 10:1,
12:7, 15:2; nenhum em 9, 11, 13, 14. O 12 vem como tema (oração pelos mortos: Cirilo de Jerusalém, *Mystagogiae* 5; Constituições).
Siríaco (só por nome, sem Peshitta do livro): 27 arquivos, 4 no 6 e 23 no 7; Afraates (Dem. 5, 13, 21) e Jacó de Sarug sem marca;
os de fora da comunhão com «Uso: só pista». Sem texto: Hipólito, Metódio, Efrém grego.

## 5. Passagens e modernos (`2mc-mod-*`)

- **Cortes exatos** (`2mc-mod-alvos`, `-pistas`, `-suma`): Agostinho, sermões 300 e 301 (7; o 302 é de São Lourenço), *De cura pro
  mortuis* 1 e *Enchiridion* 109–110 (12), *Contra Gaudentium* I, 31–32 e Ep. 204 (14, Razis), *De civitate Dei* XVIII, 36 e 45;
  Ambrósio, *De Iacob* II, 10–12 (6 e 7), *De officiis* I, 41; Cipriano, *Ad Fortunatum* 11 (7); Gaudêncio, sermão 15 (7);
  Bernardo, carta 98 (7); Trento IV (1), XXV (12 e 15); Florença (12); *Supplementum* q. 71 (12, OCR da Leonina); Catecismo 297,
  992 (7), 958, 1030–1032 (12), notas do 363 (6) e 333 (10); *Spe salvi* 48 (12); Escrivá, *Amigos de Deus* 77 (6, Eleazar).
- **Varredura aproximada**: Agostinho, Ambrósio, Jerônimo, Gregório Magno, Padres latinos (108 obras), poetas, medievais (182 obras,
  427 trechos, o grosso no 7), Sulpício (caps. 3, 4, 9; o 9 provavelmente errado), *Suma* (21 peças citam «II Machab.»; II-II q. 64
  a. 5 = Razis), *Catena aurea* (7, 10).
- **Liturgia**: 33ª semana, ano ímpar (6,18-31; 7), 32º domingo C (7,1-2.9-14), Comum dos mártires, missas pelos defuntos (12,43-46).
  Liturgia das Horas e o 1º de agosto não varridos.
- Leão Magno, «sermão 84»: não é sobre os Macabeus (pista no 7).
- **Só pistas**: Belarmino *De purgatorio*, Afonso de Ligório, Francisco de Sales, João Paulo II e Paulo VI, Boaventura, Pedro
  Lombardo IV d. 45, Catecismo 2473–2474. Falhou: Pedro Damião *Sermones* (Corpus Corporum fora do ar); 7 páginas da *Catena*.
