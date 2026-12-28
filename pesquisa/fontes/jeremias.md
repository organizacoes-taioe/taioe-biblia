# Jeremias: mapa das fontes (pré-pesquisa de 2026-12-28)

Mapa de Jeremias (52 capítulos) para a pesquisa de cada capítulo, feito numa conversa manual em paralelo ao trabalho contínuo (branch `base-jeremias`),
com os relatórios dos três grupos copiados abaixo (originais e `PEDIDO.md` em `pesquisa/cache/jeremias/relatorios/`).

- **Onde estão os textos**: `jeremias/<ccc>/base/<autor>-<obra>.md`; índice `jeremias/<ccc>/BASE.md`; em cada `base/`, os `_ausentes-<grupo>*.md` e
  `_pistas-<grupo>*.md`. 1377 textos ao todo, 544 orientais (fracos: Jr 35, 39, 36, 43, 47, 28, 34, 37).
- **Scripts**: `pesquisa/ferramentas/base/jr-{lat,gregos,ori,mod}-*.py`; módulos `_jeremias_comum.py` (NV, Vulgata com `cap_vg`, LXX `Jer` já levada à nossa
  numeração por `cap_mt`) e `jr-*-comum.py`. Refazer: `jr-tudo.py` (não rodado inteiro).
- **Numeração**: nossa = NV = hebraico = Vulgata, e os latinos citam por ela. **A LXX tem outra ordem** a partir de 25,14: os oráculos contra as nações vêm no meio
  (LXX 25,14–31,44 = nosso 46–51) e LXX 32–51 = nosso 25,15–45,5 (em geral LXX = nosso + 7). Os gregos (Orígenes, Teodoreto, Crisóstomo, Olimpiodoro, Cirilo)
  seguem a LXX: os arquivos foram cortados pelo texto e estão no NOSSO capítulo. Jr 52 repete 2 Rs 24,18–25,30; Jr 48 retoma Is 15–16; Jr 49,7-22, Abdias.
- **Comentários corridos**: latinos, nos 52 capítulos, Rábano, Hugo de São Caro, Glosa com Lira, Dionísio, Lápide, Sánchez, Maldonado e Knabenbauer; a Glosa ordinária (PL 114)
  em 50; Jerônimo só até Jr 32; Tomás só até Jr 42; Ruperto em 11; Patério em 22. Gregos: Teodoreto, os fragmentos de Crisóstomo e Olimpiodoro (OCR) nos 52; Efrém em latim (39);
  Orígenes, 20 homilias gregas (14 capítulos), 2 só latinas (Jr 50 e 51) e os *Selecta* (29); Cirilo, fragmentos (17); Afraates em siríaco (19).
- **Enormes** (ler por lema): Lápide, Sánchez, Knabenbauer, Maldonado, Hugo e Glosa com Lira.
- **Fraco**: as passagens dos Padres latinos fora dos comentários (Agostinho em 7 capítulos, Gregório em 6, Ambrósio e Bernardo em 1): a pesquisa de cada capítulo deve
  procurá-las por frase da Vulgata. Sem trecho: Cipriano, Máximo de Turim, Boaventura, Teresinha (31,3), Vianney.
- **Não conferido**: miolo não lido, OCR sem correção; medida por trigramas (latinos: capítulo certo em quase todos, ver `auditoria-lat.md` no cache); nas passagens,
  versículo e autoria só por amostra; colunas da PL e da PG aproximadas; links do Corpus Corporum não abertos (fora do ar).
- **Lamentações e Baruc**: vêm nos mesmos volumes; pré-pesquisa própria no mesmo PR (`pesquisa/fontes/lamentacoes-baruc.md`).


---

## Relatório do grupo lat (latinos)

### Relatório do grupo lat (Jeremias, 2026-12-28)

#### Cortado (`pesquisa/ferramentas/base/jr-lat-*.py`; arquivos em `jeremias/<ccc>/base/`): 546 arquivos
| Obra | Caps | Fonte e corte |
|---|---|---|
| Jerônimo (CC 7171) | 1–32 | chamadas das notas «(Cap. N)» (não há títulos) |
| Rábano (CC 8921), livros I–XVII | 52 | títulos CAPUT; 42 e 43 vão juntos |
| Tomás, *Expositio* (cph.html) | 1–42 | títulos «Caput» |
| Lápide (Vivès XII), Sánchez (1618), Knabenbauer (1889) | 52 cada | OCR; miolo 52/52 |
| Maldonado (1611) | 52 | OCR; 14–16, 19, 38, 40, 47, 52 só pelos trigramas; 43 e 45 quase sem medida |
| Dionísio (Opera omnia t. 9) | 52 | OCR; títulos de página; em 41, 43, 45 (curtos) a folga faz o anterior dominar |
| Hugo (t. IV, 1669) | 52 | OCR |
| Glosa com Lira (1603, t. IV) | 52 | OCR ruim; 38–39 à mão; 21 e 45 quase sem medida; 39 e 43 com vizinho dominante |
| Ruperto, *De Trinitate*, In Jeremiam (10873) | 1–3, 7, 11, 14, 17, 18, 21–23 | à mão pela citação (1–3 são introdução) |
| Patério (8106) | 22 | nota de rodapé; curtos, vários sem medida |
| Isidoro: *De fide catholica* (≤8 por cap.), Prooemia, Allegoriae, De ortu | 20 + cap. 1 | notas; citações curtas |

Pistas e ausentes: `base/_pistas-lat.md`, `_ausentes-lat.md` (Jerônimo 33–52, Tomás 43–52, Ruperto).

#### Aproximado ou não conferido
- Miolo não lido; OCR sem correção. Medida por trigramas da Vulgata, não título a título; há folga nas bordas, com linhas do vizinho.
- Vg 9,1 (= NV 8,23): as obras em OCR não têm o trecho duplicado no 8; só Jerônimo, Rábano, Tomás passam pela regra de borda.
- Não há Glosa ordinária de Jeremias (PL 114) no cache; Odão de Cluny: nada achado.

#### Lamentações e Baruc (não cortados; linhas dos arquivos do cache)
- Rábano `cc_8921.txt`: Lam da linha 21329 ao fim.
- Ruperto `cc_10873.txt`: Lam ~67253–69631 (In Jeremiam cap. XII em diante).
- Tomás: `jeremias/tomas_cth.html` (Lam 1–5).
- Lápide `lapide_commentariainscr12lapi_djvu.txt`: Lam ~50170; Baruc ~63200.
- Maldonado: Lam 15484–17536; Baruc ~17537–20100.
- Sánchez `sanchez_ieremiam_djvu.txt`: Lam ~95298 em diante.
- Dionísio `dionisio_opera9_djvu.txt`: Lam 34277; Baruc ~41270.
- Hugo `isaias/hugo_bub_gb_78lz_oucS0QC.txt`: Lam 122870–135185; Baruc 135186.
- Glosa/Lira `2macabeus/glossa_1603_04_djvu.txt`: Lam ~132830–148515; Baruc depois (não medido).
- Knabenbauer: tomo à parte (1891, archive.org `commentariusind01knabgoog`), não baixado.
- Também no cache: Pascásio (`cc_9116`) e pseudo-Jerônimo (`cc_7173`) sobre Lamentações.

#### Para o coordenador
`_jeremias_comum.py` tem `CAPS = range(1, 67)` (herdado de Isaías): há pastas vazias `jeremias/053`–`066/base`. Nos scripts lat foi forçado 1–52; o arquivo comum não foi alterado.

#### Contagem por capítulo (arquivos do grupo)
- 15: 1
- 13: 2, 3, 7, 14, 17
- 12: 4, 5, 9, 11, 12, 15, 18, 22, 23, 30, 31
- 11: 6, 8, 13, 16, 19, 20, 21, 25
- 10: 10, 24, 26–29, 32, 38, 41
- 9: 33–37, 39, 40, 42, 43, 48, 50, 51
- 8: 44–47, 49, 52

#### Segunda leva
- **Glosa ordinária** cortada (`glosa-ordinaria-jeremias.md`, 50 caps.; archive.org `patrologiaecursu0114mign`, PL 114; `jr-lat-glosa-ordinaria.py`). 42–43 sem glosa no original. Curta: 11 caps. sem medida; 40, 44 e 45 com colunas misturadas no OCR.
- **Bordas**: Glosa/Lira 21, 39, 43, 45 e Dionísio 41, 43–45 cortados pelos títulos, sem folga. Maldonado: os começos achados por trigramas (14–16, 19, 38, 40, 47, 52) conferidos no OCR, mantidos; 43 e 45 já vinham dos títulos.
- **Auditoria** (`auditoria-lat.md`, `jr-lat-auditoria.py`): dominante certo em todos os arquivos de Jerônimo, Tomás, Hugo, Dionísio, Lápide, Sánchez, Maldonado e Knabenbauer. Exceções: Rábano 43 (texto conjunto 42–43), Glosa/Lira 21 (sem medida), Glosa ordinária 24 e 45 (poucos pontos; colunas misturadas).
- **Outros latinos no cache** (títulos dos `cc_*.txt`): nenhum comentário ou homilia a mais sobre Jeremias. Só Lamentações: Pascásio (`cc_9116`), pseudo-Jerônimo (`cc_7173`), Hugo de São Vítor, *Adnotatiunculae in Threnos* (`cc_11058`). `cc_7182` (Orígenes em latim) é do grupo gregos. Joaquim de Fiore não está no cache.


---

## Relatório do grupo gregos (gregos e orientais)

### Jeremias: pré-pesquisa, grupo gregos (gregos e orientais), 2026-12-28

Scripts em `pesquisa/ferramentas/base/`: `jr-gregos-{comum,corridos,extras,olimpiodoro,citacoes}.py` e `jr-ori-{homilias,selecta,efrem}.py`.
Cabeçalhos com `Oriental: sim`. 489 arquivos de texto nos 52 capítulos (239 de obras corridas ou fragmentos, 250 de passagens).

#### Textos cortados
- Teodoreto, *In Jeremiam* (PG 81): 52 caps. Crisóstomo, fragmentos das catenas (PG 64): 52 caps.
- Olimpiodoro (PG 93, OCR grego): 39 caps.
- Orígenes: 20 homilias gregas (14 caps.), 2 só latinas de Jerônimo (caps. 50 e 51), *Selecta in Jeremiam* (PG 13, OCR): 29 caps.
- Efrém (Assemani II, latim do OCR): 29 caps.
- Cirilo, fragmentos (PG 70): 17 caps. (3–8, 11, 16–18, 23, 34, 42, 44, 46, 49, 51).
- Gregório Taumaturgo (atribuído): caps. 9–10. Crisóstomo, homilia sobre Jr 10,23 (PG 56): cap. 10.
- Sinopses pseudo-Atanásio e pseudo-Crisóstomo: livro inteiro, no cap. 1.
- Passagens: 250 arquivos `<autor>-passagens.md` (26 autores; teto de 8 trechos; nenhuma nos caps. 19, 37–40).

#### Lamentações e Baruc (não cortados)
- Teodoreto: `cache/tobias/teodoreto-Interpretatio-in-Jeremiam.pdf.txt`, Baruc a partir da linha 4188 (PG 81, ~760), Lamentações da 4516 (~780).
- Olimpiodoro: `cache/jeremias/gregos/pg93_djvu.txt`, da linha 56882 em diante.
- Orígenes: `cache/esdras/orig-Fragmenta-in-Lamentationes.pdf.txt`; `cache/isaias/gregos/pg13_djvu.txt` da linha 45094.
- Efrém: `cache/jo/efrem2_djvu.txt`, de ~42977 (THRENOS).

#### Só pista / não vai ao site
- Isho`dad, Dionísio bar Salibi, Teodoro bar Koni (todos os caps., `_pistas-ori.md`).
- Evágrio e autor não identificado: só em `_pistas-gregos-citacoes.md`.

#### O que falhou ou ficou de fora
- Catena de Ghisleri: não procurada (só pista no cap. 1).
- Afraates, Tiago de Sarug, Narek: não separados por capítulo (pista no cap. 1); não varridos.
- Não há ausências declaradas (`_ausentes`): nada confirmado.

#### Aproximado / não conferido
- Teodoreto e Crisóstomo: corte pelos cabeçalhos ΚΕΦΑΛ. (ordem hebraica). Medida pela LXX com o capítulo certo em todos, salvo Teodoreto 33 (sinal fraco, 4×6). Cap. 46 de Crisóstomo cortado por âncora.
- Olimpiodoro: OCR. 31 e 32 estão no arquivo do 30. Capítulos sem cabeçalho legível (9–11, 13, 17 etc.) ficam no arquivo anterior. Medida fraca ou de vizinho em 8, 28, 30, 33, 43; sem medida em 19, 27, 35–37, 40, 45.
- Selecta de Orígenes: OCR; caps. 4, 6, 9 etc. sem cabeçalho próprio ficam no anterior; sem medida em 7, 8, 32, 49.
- Homilias de Orígenes: distribuídas por tema (medida compatível); a 19 é mutilada no começo.
- Efrém: sem corte próprio em 10–11, 15, 19, 21, 24–29, 32, 36–44, 47, 52 (pistas apontam o arquivo anterior); OCR.
- Cirilo: cortado à mão pelos lemas; o 8 e o 34 são os mais incertos.
- Sinopse pseudo-Crisóstomo: o fim do trecho não foi conferido (pode passar de Jeremias ou parar antes).
- Passagens: capítulo por sequências da LXX; versículo, contexto, autoria e colunas não conferidos.
- Colunas da PG aproximadas ou «a conferir»; a de Taumaturgo (PG 10) e a pasta no khazarzar não conferidas.

#### Arquivos deste grupo por capítulo
1: 21 · 2: 22 · 3: 15 · 4: 13 · 5: 17 · 6: 15 · 7: 13 · 8: 19 · 9: 12 · 10: 18 · 11: 13 · 12: 16 · 13: 11 · 14: 7 · 15: 11 · 16: 14 · 17: 16 · 18: 10 · 19: 3 · 20: 10 · 21: 5 · 22: 14 · 23: 19 · 24: 5 · 25: 8 · 26: 7 · 27: 5 · 28: 4 · 29: 5 · 30: 6 · 31: 17 · 32: 5 · 33: 5 · 34: 5 · 35: 5 · 36: 5 · 37: 3 · 38: 4 · 39: 2 · 40: 4 · 41: 5 · 42: 6 · 43: 4 · 44: 7 · 45: 7 · 46: 6 · 47: 4 · 48: 8 · 49: 7 · 50: 9 · 51: 11 · 52: 6

#### Segunda leva (2026-12-28)

Onde diverge do acima, vale esta seção. Total agora: 544 arquivos deste grupo.

- Olimpiodoro: 52 caps. 31 e 32 separados; fronteiras sem cabeçalho legível tiradas dos lemas (9–11, 13, 17, 31, 32, 34, 39, 44, 47, 49). Sem medida em 19, 27, 33, 35–37, 39, 40, 45; 28 mede fraco.
- Efrém: 39 caps. Cortes à mão no OCR (10, 11, 12, 15, 19–21, 24, 25, 32, 33, 43, 45, 47, 48; ele comenta 33 antes de 32). Não comentados (`_ausentes-ori-efrem.md`): 26–29, 36–42, 44, 52; conferido no OCR, não na imagem. Medida fraca em 11, 19, 21, 24–25, 32, 43, 47.
- Afraates (`jr-ori-siriaco.py`, siríaco do Digital Syriac Corpus): parágrafos em 19 caps. (2–7, 9, 12, 15, 16, 18, 20, 25, 27, 29, 31, 38, 44, 51), o mais rico no 38. Capítulo e versículo pela leitura do siríaco, não medidos. Lm 3–4 e alguns usos do nome ficaram de fora.
- Tiago de Sarug: só Jr 31,15 (memrá sobre a estrela). Narek: sem texto no cache. Narsai: pista.
- Macário e Damasceno já tinham entrado nas passagens.
- Alusões à narrativa (`jr-gregos-alusoes.py`, arquivos `<autor>-alusoes.md`): caps. 37–40 (14 arquivos). Cap. 19: nada achado além de glosa (pista).
- Passagens: amostra de ~25 em 1, 11, 17, 20, 23, 31. Tiradas 3 que só citavam de passagem; a citação «não mandei sobre sacrifícios» passou do 31 para o 7,21-23; comentário a Isaías atribuído a Basílio marcado como contestado. 249 arquivos. Autoria conferida só pelo nome do arquivo; o resto da amostragem não foi feito.

Arquivos deste grupo por capítulo: 1: 20 · 2: 23 · 3: 16 · 4: 14 · 5: 18 · 6: 16 · 7: 15 · 8: 19 · 9: 14 · 10: 20 · 11: 15 · 12: 17 · 13: 12 · 14: 7 · 15: 13 · 16: 15 · 17: 17 · 18: 11 · 19: 4 · 20: 11 · 21: 6 · 22: 14 · 23: 19 · 24: 6 · 25: 10 · 26: 7 · 27: 6 · 28: 4 · 29: 7 · 30: 6 · 31: 19 · 32: 7 · 33: 5 · 34: 6 · 35: 5 · 36: 5 · 37: 5 · 38: 13 · 39: 4 · 40: 6 · 41: 5 · 42: 6 · 43: 5 · 44: 9 · 45: 7 · 46: 6 · 47: 6 · 48: 9 · 49: 7 · 50: 9 · 51: 12 · 52: 6


---

## Relatório do grupo mod (passagens latinas, modernos, Magistério e liturgia)

### Jeremias, pré-pesquisa: grupo mod (2026-12-28)

Total: 234 arquivos, 508 trechos, 2137 pistas, nos 52 capítulos (nem todo capítulo tem trecho: ver a tabela).

#### Cortado (`pesquisa/jeremias/<ccc>/base/`)
- Latinos (`jr-mod-latinos.py`, Corpus Corporum em cache, sem os comentários corridos). Teto 8 por arquivo.
- Inteiros: Agostinho, De spiritu et littera 19–25 (31); De civ. Dei XVII, 3 (31) e XVIII, 33 (23).
- Tomás (`jr-mod-tomas.py`): pistas por versículo e trechos, Suma (86 páginas) e páginas em cache.
- Santos (`jr-mod-santos.py`): Sales, Teresa, João da Cruz, Montfort, Granada, Bossuet, Belarmino, Newman, Afonso (OCR).
- Newman, «Jeremiah, a Lesson for the Disappointed» inteiro: `001/base/newman-jeremiah-a-lesson.md`.
- Afonso, concordâncias do IntraText «ier», «ierem», «geremia» (`jr-mod-afonso.py`): 177 citações.
- Papas, Catecismo, liturgia, Escrivá (`jr-mod-igreja.py`). `jr-mod-conferir.py`: conferidos de novo, nenhum saiu.

#### Aproximado ou não conferido
- Escolha e corte por máquina, sem leitura; pode haver trecho que só cita. Nos arquivos de passagens a conferência aceita a citação da sigla.
- O versículo do rótulo é o mais provável. Colunas da PL vêm do Corpus Corporum; links não abertos (fora do ar).
- Miolo medido só pela Vulgata antiga (latinos); santos e Papas sem medida de miolo.
- OCR não corrigido (Granada, Sales, Belarmino, Bossuet, Afonso).
- Santos Inocentes (31,15): indicação de memória: conferir. Ofício antigo, antífonas e Missal antigo: não vistos.
- Papas: não é varredura completa; de Bento XVI, só dezembro e janeiro, quatro Angelus avulsos, Verbum Domini, Spe salvi e Deus caritas est. 41 endereços deram 404.
- Catecismo: só as 49 páginas pt em cache; quase tudo virou pista.

#### O que falhou ou ficou de fora
- IntraText: completado em segunda rodada; 3 citações ainda em pista por página não baixada.
- Sem trecho: Cipriano, Máximo de Turim, Boaventura, poetas (latinos); Teresinha (31,3 inclusive) e Vianney: nada achado no que há em cache.
- Suplemento da Suma não visto.
- CAPS do módulo corrigido pelo coordenador.

#### Lamentações e Baruc (anotado, não cortado)
- Corpus Corporum em cache: cc 7173 (pseudo-Jerônimo, *In Lamentationes*) e cc 9116 (Pascásio Radberto), em `pesquisa/cache/ester/`.

#### Por autor (arquivos, trechos)
- afonso-ocr-passagens-sobre-jeremias: 2, 2
- afonso-passagens-sobre-jeremias: 34, 102
- agostinho-civ-xvii-3: 1, 1
- agostinho-civ-xviii-33: 1, 1
- agostinho-passagens-sobre-jeremias: 7, 9
- agostinho-spiritu-19-25: 1, 1
- ambrosio-passagens-sobre-jeremias: 1, 1
- bellarmino-passagens-sobre-jeremias: 8, 14
- bernardo-passagens-sobre-jeremias: 1, 1
- bossuet-passagens-sobre-jeremias: 14, 23
- catecismo-sobre-jeremias: 1, 1
- escriva-pontos-que-citam-jeremias: 10, 25
- granada-passagens-sobre-jeremias: 5, 11
- gregorio-magno-passagens-sobre-jeremias: 6, 8
- jeronimo-passagens-sobre-jeremias: 8, 9
- joao-da-cruz-passagens-sobre-jeremias: 2, 4
- liturgia: 25, 58
- liturgia-comuns: 3, 17
- medievais-passagens-sobre-jeremias: 32, 84
- montfort-passagens-sobre-jeremias: 2, 2
- newman-jeremiah-a-lesson: 1, 1
- newman-passagens-sobre-jeremias: 9, 12
- padres-passagens-sobre-jeremias: 11, 13
- papas-sobre-jeremias: 17, 47
- sales-passagens-sobre-jeremias: 13, 28
- teresa-passagens-sobre-jeremias: 1, 3
- tertuliano-passagens-sobre-jeremias: 1, 1
- tomas-passagens-sobre-jeremias: 17, 29

#### Por capítulo (só o grupo mod)
| Jr | arquivos | trechos | pistas |
|---|---|---|---|
| 1 | 15 | 50 | 102 |
| 2 | 16 | 48 | 113 |
| 3 | 10 | 22 | 94 |
| 4 | 6 | 12 | 78 |
| 5 | 8 | 12 | 69 |
| 6 | 6 | 7 | 53 |
| 7 | 6 | 9 | 57 |
| 8 | 7 | 14 | 74 |
| 9 | 6 | 10 | 113 |
| 10 | 5 | 6 | 62 |
| 11 | 6 | 17 | 59 |
| 12 | 4 | 10 | 47 |
| 13 | 3 | 5 | 33 |
| 14 | 5 | 5 | 35 |
| 15 | 8 | 15 | 60 |
| 16 | 2 | 4 | 36 |
| 17 | 10 | 24 | 131 |
| 18 | 9 | 15 | 53 |
| 19 | 3 | 3 | 12 |
| 20 | 8 | 20 | 57 |
| 21 | 1 | 1 | 9 |
| 22 | 2 | 3 | 23 |
| 23 | 10 | 32 | 91 |
| 24 | 1 | 1 | 17 |
| 25 | 4 | 5 | 31 |
| 26 | 4 | 7 | 20 |
| 27 | 1 | 1 | 17 |
| 28 | 2 | 2 | 11 |
| 29 | 6 | 19 | 41 |
| 30 | 2 | 3 | 26 |
| 31 | 18 | 63 | 166 |
| 32 | 1 | 1 | 28 |
| 33 | 4 | 10 | 24 |
| 34 | 1 | 1 | 7 |
| 35 | 0 | 0 | 13 |
| 36 | 1 | 1 | 19 |
| 37 | 1 | 1 | 12 |
| 38 | 3 | 4 | 15 |
| 39 | 1 | 1 | 19 |
| 40 | 0 | 0 | 8 |
| 41 | 1 | 1 | 16 |
| 42 | 3 | 3 | 11 |
| 43 | 2 | 2 | 15 |
| 44 | 3 | 4 | 6 |
| 45 | 1 | 1 | 3 |
| 46 | 2 | 3 | 11 |
| 47 | 1 | 1 | 6 |
| 48 | 2 | 5 | 34 |
| 49 | 2 | 4 | 23 |
| 50 | 4 | 4 | 22 |
| 51 | 5 | 14 | 45 |
| 52 | 2 | 2 | 10 |

