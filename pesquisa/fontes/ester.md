# Ester: mapa das fontes (pré-pesquisa de 2026-12-21)

Mapa de Ester (10 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo (branch `ester-base`), dos
relatórios dos três grupos (latinos; gregos e orientais; passagens e modernos), guardados em `pesquisa/cache/ester/relatorios/`.

- **Onde estão os textos**: `ester/<ccc>/base/<autor>-<obra>.md`; índice `ester/<ccc>/BASE.md` (`ferramentas/base-indice.py`);
  em cada `base/`, os `_ausentes-<grupo>*.md` e `_pistas-<grupo>*.md`.
- **Scripts**: `pesquisa/ferramentas/base/est-{lat,gregos,ori,mod}-*.py`. Módulos: `_ester_comum.py` (Nova Vulgata «Liber Esther»
  com os versículos de letra, LXX `Esth`, `cap_vg`, `KW_LAT` dos 10, gravação; o `baixar` reusa os caches de Judite, Tobias,
  Neemias, Esdras, Crônicas, Reis e Samuel), `est-lat-comum.py`, `_ester_gregos.py` e `_ester_mod_passagens.py`.
  `est-gregos-relatorio.py` fecha o grupo grego. Refazer tudo: `est-tudo.py` (não rodado inteiro; num cache limpo, antes o
  `jdt-tudo.py` e os anteriores).
- **A pré-pesquisa só baixa e corta**; quase todos os cortes são **aproximados** (campo «Cobre»): conferir na fonte antes de citar.

## 1. Texto e numeração

A nossa tradução tem 10 capítulos: as partes hebraicas vêm do hebraico, e os acréscimos gregos entram no seu lugar, com número de
versículo seguido de letra, na versificação da Nova Vulgata. A **Vulgata de Jerônimo**, que os latinos comentam e citam, tem 16
capítulos: traduz o hebraico (1,1–10,3) e reúne os acréscimos no fim. Os gregos leem a LXX, com os acréscimos no lugar.

| acréscimo | nosso (Nova Vulgata) | Vulgata de Jerônimo |
|---|---|---|
| A: o sonho de Mardoqueu e a conjura | 1,1a-1k | 11,2–12,6 |
| B: o edito de Amã | 3,13a-13h (e 3,15a-15i) | 13,1-7 |
| C: as orações de Mardoqueu e de Ester | 4,8a; 4,17a-17kk | 13,8–14,19 (15,1-3 ≈ 4,8a) |
| D: Ester diante do rei | 5,2a-2p | 15,4-19 |
| E: o edito a favor dos judeus | 8,12a-12cc | 16,1-24 |
| F: a explicação do sonho | 10,3a-3k | 10,4-13 e 11,1 |

O comentário de um latino a um capítulo 11–16 da Vulgata está no NOSSO capítulo, em arquivo com sufixo `-vgNN`. Os capítulos da
Vulgata que caem em dois nossos (11, 13, 15) estão inteiros nos dois: cortar pelo versículo na pesquisa do capítulo. Nas passagens,
o rótulo «Vg N,v» dá a referência antiga; «Vg 15» sem versículo caiu no cap. 4 e pode ser do 5.

## 2. Quantos textos por capítulo

183 textos (35 gregos e 6 siríacos), contados em `base/` (sem os `_ausentes`/`_pistas`).

| Est | textos | gregos | siríacos | Est | textos | gregos | siríacos |
|---|---|---|---|---|---|---|---|
| 1 | 32 | 12 | 0 | 6 | 16 | 1 | 1 |
| 2 | 16 | 0 | 1 | 7 | 15 | 5 | 0 |
| 3 | 22 | 5 | 0 | 8 | 14 | 1 | 0 |
| 4 | 32 | 10 | 2 | 9 | 10 | 0 | 2 |
| 5 | 16 | 1 | 0 | 10 | 10 | 0 | 0 |

Comentário corrido nos 10: Rábano, Glosa, Lápide, Dionísio e Caetano; Comestor em 9; Ruperto em 9. Fortes: 4 (as orações; a
liturgia; Orígenes, *De oratione*; 1 Clemente) e 1 (o sonho; as menções gerais do livro e do cânon). Fracos: 9 e 10; nos acréscimos,
só Lápide, Dionísio e, em parte, Ruperto.

## 3. Latinos (`est-lat-*`)

- **Rábano Mauro**, *Expositio in librum Esther* (PL 109, 635–670; Corpus 8907): o comentário principal, alegórico (Ester = a
  Igreja; Amã = o inimigo). Os 14 «CAPUT» dele não são os da Vulgata: corte por conteúdo, aproximado. Não comenta os acréscimos.
- **Glossa ordinaria**, *Liber Esther* (PL 113; Corpus 8948): corte exato pelos 10 CAPUT; curta em 3, 4, 5, 7, 10; sem os acréscimos.
- **Lápide**, *Commentaria in Esther* (Lyon t. II, OCR no cache `1samuel`, l. 117379–122391): os 16 capítulos da Vulgata
  (±1 página); OCR médio; o cap. 1 inclui o Argumentum.
- **Dionísio Cartuxo**, *Enarratio in Hester* (1551, OCR `bub_gb_5Y9z9osxBkQC`, cache `esdras`, l. 30266–31796): os 16 capítulos;
  OCR ruim.
- **Caetano**, *In librum Esther* (Roma, 1533; OCR gótico muito ruim, cache `1samuel`, l. 45376–46390): só o hebraico, sentido
  literal; recusa os acréscimos como apócrifos. Inícios fixados à mão (±1 página).
- **Comestor**, *Historia libri Esther* (PL 198; Corpus 11575): narrativa curta, caps. 1–9; corte aproximado.
- **Ruperto de Deutz**, *De victoria Verbi Dei*, livro VIII (PL 169; Corpus 10885): Mardoqueu e Amã como os dois dragões; os 32
  caputs dele distribuídos por tema (caps. 1–8 e 10), a conferir.
- Pistas: `_pistas-lat-citacoes` (93 remissões «Esther N» de Migne em 52 obras do cache), `_pistas-lat-paralelos` e
  `_pistas-lat-extras`.
- **Não comentam** (`_ausentes-lat-obras`): Beda, Angelomo, Alcuíno, Isidoro, Walafrido; Hugo de São Vítor não foi conferido a
  fundo. **Sem texto acessível**: Nicolau de Lira, Hugo de São Caro (pistas).

## 4. Gregos e orientais (`est-gregos-*`, `est-ori-siriaco`)

Nenhum Padre grego comentou o livro; há só passagens, achadas por nome, frase típica e LXX (janelas aproximadas; capítulo por
palavra-chave; as que resumem o livro foram ao cap. 1). 35 arquivos gregos:

- Padres apostólicos (1 Clemente 55: Ester «perfeita na fé»; Constituições Apostólicas): caps. 1, 3, 4, 7.
- Orígenes (*De oratione*, 9 trechos; *Ad Africanum*): 1, 3, 4, 7, 8. Clemente de Alexandria (*Stromata*): 1, 3, 4, 7.
- Atanásio e pseudo-Atanásio (Carta festal 39, sobre o cânon; *Synopsis*): 1, 3, 4, 5, 6, 7. Crisóstomo: 1, 3, 4. Basílio: 4.
  Cirilo de Jerusalém, Dídimo, Epifânio, Anfilóquio: 1, 4, 7. Eusébio, Nazianzeno, Damasceno, Teodoreto: 1.
- Sem ocorrência: Cirilo de Alexandria, Gregório de Nissa, Pseudo-Dionísio. Catenas: nenhuma edição acessível. Metódio (PG 18) e
  Hipólito (PG 10): sem captura no Wayback (pista).
- Siríaco: a Peshitta de Ester existe no ETCBC e serviu para achar citações. **Afraates**, Demonstrações 3 e 21: caps. 2, 4, 6, 9
  (6 arquivos, com falso positivo possível: Amã e Ester são nomes comuns). Efrém e os autores fora da comunhão com Roma: só pista.
- Falsos positivos prováveis: Ἀρταξέρξης também é o rei de Esdras e Neemias; Φρουραί e Ἀστίν têm homônimos.

## 5. Passagens e modernos (`est-mod-*`)

- **Jerônimo**: *Praefatio in librum Esther* (PL 28, 1433–35; corte exato, cap. 1) e as notas dele antes de cada acréscimo (caps.
  1, 3, 4, 8, 10: dizem o que «não está no hebraico»); cartas e comentários, 94 trechos em 1–9, com ruído em 2 e 4.
- **Ambrósio** (*De officiis* III, 21 e outras): 20 trechos em 1–7. **Agostinho** e pseudo-Agostinho: 46 trechos em 2–6 (*De gratia
  Christi* sobre Vg 15,11, «Deus mudou o espírito do rei», no cap. 5). **Gregório Magno**: 5 e 6.
- **Outros Padres latinos** (Tertuliano, Cipriano, Hilário, Cassiano, Leão, Fulgêncio, Cassiodoro, Isidoro, Rufino, Paulino de Nola):
  47 trechos em 1–6 e 8. **Poetas**: 1–3.
- **Medievais** (Alcuíno a Pedro de Blois): 125 trechos nos 10, com muito ruído em 2 e 3. **Bernardo**: quase nada no cache (a frase
  de Ester e Maria, «non pro te, sed pro omnibus haec lex constituta est», não apareceu: buscar fora do Corpus Corporum).
- **Suma de Tomás**: caps. 1, 3, 6. *Catena aurea*: só o cap. 2 (67 das ~89 páginas do Corpus Thomisticum dão 404).
- **Liturgia** (Lecionário, Felix Just): só Est 4,17 (5ª-feira da 1ª semana da Quaresma; Missas Várias; Comum) e a antífona «In
  voluntate tua» (Vg 13,9-11); versículos aproximados. A Liturgia das Horas não foi consultada.
- **Só pistas**: Escrivá (Cartas II, n.º 6, sobre Vg 14,13, no cap. 4), Catecismo (n. 64 e 489), Afonso de Ligório (*Glórias de
  Maria*), Montfort, Teresa de Lisieux e os papas: não baixados nem varridos.
- Falhou: Pedro Damião, *Sermones* (erro do servidor do Corpus Corporum); Boaventura (fora do Corpus). Não achados pelo script, a
  conferir à mão: Agostinho, *Contra duas epistulas Pelagianorum* I, 20, carta 262 e *Cidade de Deus* XVIII, 36.
