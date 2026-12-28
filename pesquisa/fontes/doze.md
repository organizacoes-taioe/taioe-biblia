# Os Doze Profetas: mapa das fontes (pré-pesquisa de 2026-12-28)

Mapa dos doze Profetas Menores (67 capítulos) para a pesquisa de cada capítulo, feito numa conversa manual em paralelo ao trabalho contínuo (branch `base-doze`), com os
relatórios dos três grupos copiados abaixo (originais e `PEDIDO.md` em `pesquisa/cache/doze/relatorios/`).

- **Onde estão os textos**: `<livro>/<ccc>/base/<autor>-<obra>.md`; índice `<livro>/<ccc>/BASE.md`. 1911 textos ao todo, 695 orientais:

| livro | caps. | textos | orientais | por capítulo |
|---|---|---|---|---|
| Oseias | 14 | 379 | 138 | 30, 39, 22, 29, 22, 33, 25, 24, 23, 25, 29, 23, 27, 28 |
| Joel | 4 | 149 | 51 | 35, 45, 43, 26 |
| Amós | 9 | 254 | 94 | 28, 23, 25, 27, 38, 27, 22, 35, 29 |
| Abdias | 1 | 26 | 9 | 26 |
| Jonas | 4 | 123 | 44 | 33, 35, 32, 23 |
| Miqueias | 7 | 201 | 76 | 29, 24, 24, 30, 33, 34, 27 |
| Naum | 3 | 65 | 22 | 28, 20, 17 |
| Habacuc | 3 | 97 | 30 | 31, 36, 30 |
| Sofonias | 3 | 81 | 25 | 32, 22, 27 |
| Ageu | 2 | 59 | 21 | 28, 31 |
| Zacarias | 14 | 367 | 135 | 36, 26, 29, 25, 22, 22, 21, 22, 38, 19, 25, 32, 25, 25 |
| Malaquias | 3 | 110 | 50 | 44, 28, 38 |

- **Scripts**: um por obra para os doze livros de uma vez, `pesquisa/ferramentas/base/dz-{lat,gregos,ori,mod}-*.py`; um módulo por livro (`_oseias_comum.py` … `_malaquias_comum.py`:
  NV; LXX `Hos`, `Joel`, `Amos`, `Obad`, `Jonah`, `Mic`, `Nah`, `Hab`, `Zeph`, `Hag`, `Zech`, `Mal`; `cap_vg` mede pela Nova Vulgata, porque a Vulgata antiga dos Profetas Menores não
  está no site de costume).
- **Numeração**: nossa = NV = hebraico. Bordas com a Vulgata antiga, que os latinos citam: **Oseias** NV 2,1-2 = Vg 1,10-11 (NV 2,3-25 = Vg 2,1-23); NV 12,1 = Vg 11,12; NV 14,1 = Vg 13,16.
  **Joel**: 4 capítulos na NV, 3 na Vulgata: NV 3,1-5 = Vg 2,28-32; NV 4 = Vg 3. **Jonas** NV 2,1 = Vg 1,17. **Miqueias** NV 4,14 = Vg 5,1. **Naum** NV 2,1 = Vg 1,15. **Zacarias** NV 2,1-4 = Vg 1,18-21
  (NV 2,5-17 = Vg 2,1-13). **Malaquias**: 3 capítulos na NV, 4 na Vulgata: NV 3,19-24 = Vg 4,1-6. Os arquivos foram cortados pelo texto e estão no NOSSO capítulo; as bordas de Os 11,12 e
  Zc 1,18 não foram conferidas obra por obra.
- **Comentários corridos**: latinos, nos 67 capítulos, Jerônimo (os doze comentários), Ruperto, Alberto Magno, Glosa com Lira, Dionísio, Lápide, Sánchez, Ribera e Knabenbauer; Haimo (66: falta Am 9).
  Gregos: Cirilo de Alexandria e Teodoreto nos 67; Teofilato (Oseias, Habacuc, Jonas, Naum, Miqueias); Efrém (os sete livros que comenta); Hesíquio. Teodoro de Mopsuéstia: só pista.
- **Inteiros**: Agostinho, *De civ. Dei* XVIII, 27-35 por profeta, e a carta 102 (Jonas); Jerônimo, carta 53.
- **Não conferido**: miolo não lido, OCR sem correção; passagens e colunas sem conferência; cortes de Ruperto por trigramas; Ribera em Os 1 mede Os 2; Santo Afonso quase não baixou;
  a indicação das Laudes com Hab 3 é de memória. Sem trecho: Teresa, Teresinha, Montfort, Boaventura.

---

## Relatório do grupo lat (latinos)

### Relatório do grupo lat (Doze Profetas, 2026-12-28)

#### Cortado (`pesquisa/ferramentas/base/dz-lat-*.py`; arquivos em `<livro>/<ccc>/base/`): 722 arquivos
| Obra | Caps (de 67) | Fonte e corte | Auditoria |
|---|---|---|---|
| Jerônimo, os 12 comentários (CC, PL 25) | 67 | notas «(Cap. N)»; Na 2 pelos trigramas | 67 certos |
| Ruperto, *In XII prophetas* (CC 10877) | 67 | vem em livros: corte por trigramas (aproximado) | 67 |
| Haimo (CC 9077, PL 117) | 66 | títulos CAPUT | 65; 1 sem medida; Am 9 não está no texto |
| Dionísio Cartuxo (t. 10) | 67 | OCR | 67 |
| Alberto Magno (Borgnet t. 19) | 67 | OCR | 67 |
| Lápide (Vivès XIII–XIV) | 67 | OCR; títulos CAPUT; Os 9, Am 2 e 8, Zc 6 e 11 (Vg) por trigramas | 67 |
| Sánchez (1621) | 67 | OCR | 67 |
| Ribera (1599, archive.org ARes18201) | 67 | OCR; Os 1–2 à mão | 66; Os 1 mede Os 2 (incerto) |
| Knabenbauer (1886, 2 t.) | 67 | OCR | 67 |
| Glosa com Lira (1603, t. IV) | 67 | OCR ruim; Zc 9–10 à mão | 64; 3 sem medida |
| Patério (8106), Isidoro (Prooemia, Allegoriae, De ortu) | parte | curtos; muitos sem medida; Isidoro no cap. 1 | não auditados |
| Hugo de São Vítor (Jl, Ab), Beda e Gerhoh (Hab 3), ps.-Bernardo (Mq 6) | — | obras inteiras; Joel por trigramas | não auditados |

Auditoria por livro: `auditoria-lat.md`. Pistas e ausentes: `base/_pistas-lat.md`, `_ausentes-lat.md`.

#### Bordas de numeração
- Obras com capítulos da Vulgata (Jerônimo, Haimo, Lápide): partidas pelo lema (Joel 2,28–3; Mal 4; Zc 1,18; Na 1,15; Os 1,10 e 11,12; Mq 5,1), com «===== Vg …».
- Os avisos «borda não achada» de Os 13,16 e Jn 1,17 são esperados: essas edições já começam o cap. 14 e o 2 ali. Não conferi Os 11,12 nem Zc 1,18 em cada obra.
- Obras em OCR: o corte já é pelos trigramas na nossa numeração (menos exato nas bordas).

#### Não há ou não abriu
- **Glosa ordinária**: a PL 114 não traz os Doze (remete a Jerônimo).
- **Hugo de São Caro, t. V**: sem OCR utilizável (testado hoje no grupo de Ezequiel); não tentei de novo.
- **Rábano**: não há comentário aos Doze no cache. **Teofilato** em latim: não procurado.
- Ruperto, *De Trinitate* (trechos sobre Ageu e Zacarias): não cortado.

#### Aproximado ou não conferido
- Miolo não lido; OCR sem correção; medida por trigramas da Nova Vulgata. Arquivos em OCR têm folga e trazem linhas do vizinho.
- Nas obras em OCR não se conferiu título a título; os prólogos de um livro podem cair no fim do livro anterior.

#### Contagem por capítulo (arquivos do grupo)
| Livro | cap:arquivos |
|---|---|
| Oseias | 1:11 2:11 3:10 4:11 5:11 6:10 7:11 8:11 9:10 10:11 11:10 12:10 13:11 14:10 |
| Joel | 1:13 2:11 3:11 4:11 |
| Amós | 1:13 2:11 3:10 4:11 5:11 6:10 7:11 8:10 9:9 |
| Abdias | 1:12 |
| Jonas | 1:13 2:10 3:10 4:10 |
| Miqueias | 1:12 2:10 3:10 4:11 5:10 6:11 7:10 |
| Naum | 1:12 2:10 3:10 |
| Habacuc | 1:12 2:11 3:13 |
| Sofonias | 1:13 2:10 3:10 |
| Ageu | 1:13 2:10 |
| Zacarias | 1:14 2:10 3:11 4:11 5:11 6:10 7:10 8:10 9:10 10:10 11:10 12:11 13:10 14:10 |
| Malaquias | 1:11 2:10 3:10 |


---

## Relatório do grupo gregos (gregos e orientais)

### Doze Profetas: pré-pesquisa, grupo gregos (gregos e orientais), 2026-12-28

Scripts em `pesquisa/ferramentas/base/`: `dz-gregos-{comum,corridos,teofilato,sinopses,citacoes,crisostomo,pistas}.py` e `dz-ori-{efrem,siriaco}.py`.
695 arquivos de texto nos 67 capítulos (425 de passagens).

#### Textos cortados
- Cirilo de Alexandria, *In XII prophetas* (PG 71–72): 67 caps.; todos com o livro e o capítulo certos na medida pela LXX.
- Teodoreto, *In XII prophetas* (PG 81): 67 caps.; idem.
- Teofilato (PG 126, OCR do archive.org): Oseias, Habacuc, Jonas, Naum e Miqueias, inteiros (31 caps.).
- Efrém (Assemani II, latim do OCR): Oseias, Joel, Amós, Abdias, Miqueias, Zacarias, Malaquias.
- Hesíquio (PG 93): sumários dos doze, no cap. 1. Sinopses: pseudo-Atanásio (doze), pseudo-Crisóstomo (Oseias a Naum), no cap. 1.
- Crisóstomo sobre Nínive: *Ad populum Antiochenum* 5 e 20 e duas homilias *De paenitentia* (Jn 3).
- Afraates: 19 arquivos.
- Passagens: 425 arquivos, 29 autores, os 67 caps.; teto de 8.

#### Só pista
- Teodoro de Mopsuéstia; Dionísio bar Salibi, Isho`dad, Teodoro bar Koni, Narsai.
- Tiago de Sarug e o sermão de Efrém sobre Jonas; Narek; Basílio de Selêucia; Orígenes (Oseias).
- Evágrio e autor não identificado (`_pistas-gregos-citacoes.md`).

#### O que falhou ou ficou de fora
- Teofilato sobre Joel, Amós, Abdias, Sofonias, Ageu, Zacarias, Malaquias: não achado na PG 126.
- A sinopse pseudo-Crisóstomo do cache acaba antes de Habacuc.
- Gregório de Nazianzo (Or. 2), Cirilo de Jerusalém (Cat. 14), Metódio, *Didaqué* 14 e Basílio de Selêucia: não cortados como peça à parte; só entram se a varredura os achou.
- Ireneu: só 1 arquivo de passagens (o texto é latino: conferir no grupo mod).
- Nenhuma ausência declarada (`_ausentes`).

#### Aviso para os outros grupos
- `_jonas_comum.py`: o `lxx()` devolve Jn 4,11 com ~470 palavras de outro livro (alinhamento da LXX-Rahlfs), e `pontuar` infla Jonas 4. Corrigi só no `dz-gregos-comum.py` (cortado em 32 palavras); o módulo não foi mexido.

#### Aproximado / não conferido
- Cirilo: sem capítulos na edição; corte pelas citações (o fim de um pode estar no começo do seguinte).
- Teofilato: OCR, coluna grega; mesmo corte pelas citações.
- Teodoreto: cabeçalhos ΚΕΦΑΛ.; bordas à mão em Joel 3 e Zacarias 2.
- Efrém: APROXIMADO. Zacarias 2 sem corte próprio (está no 1 ou no 3); Zacarias 1 fraco.
- Crisóstomo: o número das duas homilias *De paenitentia* não foi identificado.
- Passagens e Afraates: versículo, contexto, autoria e colunas não conferidos.

#### Arquivos deste grupo por livro e capítulo
- Oseias: 138 (1: 11 · 2: 13 · 3: 7 · 4: 13 · 5: 9 · 6: 11 · 7: 9 · 8: 8 · 9: 9 · 10: 9 · 11: 9 · 12: 9 · 13: 10 · 14: 11)
- Joel: 51 (1: 10 · 2: 15 · 3: 20 · 4: 6)
- Amós: 94 (1: 9 · 2: 8 · 3: 9 · 4: 12 · 5: 14 · 6: 9 · 7: 8 · 8: 14 · 9: 11)
- Abdias: 9 (1: 9)
- Jonas: 44 (1: 11 · 2: 14 · 3: 11 · 4: 8)
- Miqueias: 76 (1: 13 · 2: 10 · 3: 10 · 4: 8 · 5: 12 · 6: 13 · 7: 10)
- Naum: 22 (1: 12 · 2: 5 · 3: 5)
- Habacuc: 30 (1: 14 · 2: 12 · 3: 4)
- Sofonias: 25 (1: 9 · 2: 7 · 3: 9)
- Ageu: 21 (1: 8 · 2: 13)
- Zacarias: 135 (1: 13 · 2: 11 · 3: 10 · 4: 9 · 5: 7 · 6: 7 · 7: 9 · 8: 7 · 9: 15 · 10: 7 · 11: 11 · 12: 10 · 13: 7 · 14: 12)
- Malaquias: 50 (1: 19 · 2: 14 · 3: 17)


---

## Relatório do grupo mod (passagens latinas, modernos, Magistério e liturgia)

### Doze Profetas, pré-pesquisa: grupo mod (2026-12-28)

Total: 494 arquivos, 1263 trechos, 2192 pistas.

| Livro | arquivos | trechos | pistas |
|---|---|---|---|
| oseias | 93 | 235 | 412 |
| joel | 52 | 143 | 234 |
| amos | 64 | 141 | 244 |
| abdias | 5 | 8 | 11 |
| jonas | 36 | 92 | 124 |
| miqueias | 51 | 121 | 227 |
| naum | 11 | 18 | 54 |
| habacuc | 31 | 90 | 167 |
| sofonias | 23 | 66 | 91 |
| ageu | 15 | 47 | 62 |
| zacarias | 84 | 228 | 399 |
| malaquias | 29 | 74 | 167 |

#### Cortado (`pesquisa/<livro>/<ccc>/base/`)
- Latinos (`dz-mod-latinos.py`): por sigla, frase e texto do livro. Teto 8.
- Inteiros: *De civ. Dei* XVIII, 28 e 30–35, repartido por profeta; Jerônimo, carta 53, 8 (uma frase por profeta, no cap. 1); Agostinho, carta 102, q. 6 (Jn 2); dois sermões sobre Jonas.
- Tomás (`dz-mod-tomas.py`): Suma e páginas em cache.
- Santos (`dz-mod-santos.py`): Sales, João da Cruz, Vianney, Granada, Bossuet, Belarmino, Newman, Afonso (OCR); Afonso pelo IntraText (`dz-mod-afonso.py`, quase nada).
- Papas, Trento sess. 22 (Ml 1,11), Catecismo, liturgia, Escrivá (`dz-mod-igreja.py`). `dz-mod-conferir.py`: 975 trechos, nenhum saiu.

#### Aproximado ou não conferido
- Escolha e corte por máquina, sem leitura; pode haver trecho que só cita.
- Medida pela Nova Vulgata. Bordas Vg→NV convertidas por regra nas citações latinas; nos Papas, Catecismo e liturgia a referência foi tomada como NV.
- *De civ. Dei*: bordas entre profetas pela primeira menção; sermões achados pelo título.
- OCR não corrigido (Granada, Sales, Belarmino, Bossuet, Afonso).
- Laudes com Hab 3 (indicação à mão): de memória: conferir.

#### O que falhou ou ficou de fora
- Santo Afonso: só há as concordâncias «giona» e «zaccaria» (2 entradas úteis); «gioele» deu 404 e as demais siglas não foram procuradas no índice.
- Sem trecho: Teresa, Teresinha, Montfort; latinos sem Boaventura, Máximo como grupo próprio (entra nos padres) e poetas.
- Newman: nenhuma obra nova baixada. Lourenço de Bríndisi não visto. Bento XVI: só o que havia em cache.

#### Por autor (arquivos, trechos)
- afonso-ocr-passagens: 4, 5
- afonso-passagens: 1, 2
- agostinho-civ-xviii: 11, 11
- agostinho-epistola-102-q6: 1, 1
- agostinho-passagens: 29, 62
- ambrosio-passagens: 11, 13
- bellarmino-passagens: 8, 14
- bernardo-passagens: 12, 19
- bossuet-passagens: 15, 22
- cipriano-passagens: 4, 5
- escriva-pontos-que-citam-habacuc: 1, 4
- escriva-pontos-que-citam-joel: 3, 3
- escriva-pontos-que-citam-malaquias: 1, 1
- escriva-pontos-que-citam-miqueias: 1, 1
- escriva-pontos-que-citam-oseias: 1, 1
- escriva-pontos-que-citam-zacarias: 2, 2
- granada-passagens: 22, 40
- gregorio-magno-passagens: 26, 38
- jeronimo-epistola-53: 12, 12
- jeronimo-passagens: 54, 123
- joao-da-cruz-passagens: 1, 1
- liturgia: 56, 115
- liturgia-comuns: 16, 35
- medievais-passagens: 67, 408
- newman-passagens: 6, 8
- padres-passagens: 43, 117
- papas: 26, 90
- sales-passagens: 21, 58
- sermões inteiros: 2, 2
- tertuliano-passagens: 21, 23
- tomas-passagens: 12, 23
- trento-sessao22: 1, 1
- vianney-passagens: 3, 3

#### Por capítulo (arquivos/trechos/pistas)
- oseias: 1: 8/13/31 · 2: 15/50/56 · 3: 5/7/11 · 4: 5/13/44 · 5: 2/8/16 · 6: 12/42/59 · 7: 5/11/20 · 8: 5/5/22 · 9: 4/6/18 · 10: 5/8/20 · 11: 10/33/40 · 12: 4/5/16 · 13: 6/23/42 · 14: 7/11/17
- joel: 1: 12/20/20 · 2: 19/61/115 · 3: 12/35/59 · 4: 9/27/40
- amos: 1: 6/14/24 · 2: 4/6/19 · 3: 6/13/32 · 4: 4/11/29 · 5: 13/25/35 · 6: 8/10/22 · 7: 3/9/22 · 8: 11/34/41 · 9: 9/19/20
- abdias: 1: 5/8/11
- jonas: 1: 9/24/26 · 2: 11/31/38 · 3: 11/27/43 · 4: 5/10/17
- miqueias: 1: 4/5/12 · 2: 4/13/22 · 3: 4/9/19 · 4: 11/20/29 · 5: 11/36/38 · 6: 10/17/48 · 7: 7/21/59
- naum: 1: 4/8/31 · 2: 5/8/19 · 3: 2/2/4
- habacuc: 1: 5/16/33 · 2: 13/38/67 · 3: 13/36/67
- sofonias: 1: 10/25/37 · 2: 5/10/23 · 3: 8/31/31
- ageu: 1: 7/19/22 · 2: 8/28/40
- zacarias: 1: 9/18/40 · 2: 5/17/36 · 3: 8/20/35 · 4: 5/10/16 · 5: 4/14/22 · 6: 5/15/24 · 7: 2/7/19 · 8: 5/10/19 · 9: 13/34/49 · 10: 2/3/7 · 11: 4/17/24 · 12: 11/34/43 · 13: 8/21/46 · 14: 3/8/19
- malaquias: 1: 14/31/51 · 2: 4/12/51 · 3: 11/31/65

