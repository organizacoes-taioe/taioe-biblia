# Sabedoria: mapa das fontes (pré-pesquisa de 2026-12-27)

Mapa da Sabedoria (19 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo (branch `sabedoria-base`), com os relatórios dos
três grupos copiados abaixo (originais e `PEDIDO.md` em `pesquisa/cache/sabedoria/relatorios/`).

- **Onde estão os textos**: `sabedoria/<ccc>/base/<autor>-<obra>.md`; índice `sabedoria/<ccc>/BASE.md`; em cada `base/`, os
  `_ausentes-<grupo>*.md` e `_pistas-<grupo>*.md`. 571 textos ao todo, 176 orientais.
- **Scripts**: `pesquisa/ferramentas/base/sb-{lat,gregos,ori,mod}-*.py`; módulos `_sabedoria_comum.py` (NV, Vulgata antiga com `cap_vg`,
  LXX `Wis`) e `sb-*-comum.py`. Refazer: `sb-tudo.py` (não rodado inteiro; no grupo mod a ordem é latinos → santos → frases → miolo).
- **Numeração**: o livro é grego; nossa = NV, que segue o grego. Os capítulos coincidem no grego, na Vulgata antiga e na NV; a contagem
  dos versículos varia um pouco dentro do capítulo. Os latinos citam a Vulgata antiga (latim velho, não é de Jerônimo), que em vários
  versículos diverge do grego: conferir pelo conteúdo. «Sap.» nos antigos pode ser o Eclesiástico.
- **Comentários corridos** (os 19 capítulos, todos latinos): Rabano Mauro (PL 109, o único antigo), Glosa com Lira, Hugo de São Caro,
  Boaventura (atribuído; Quaracchi VI), Holcot (ed. 1689), Dionísio Cartuxo, Lápide (Vivès VIII), Bossuet (notas curtas) e Cornely
  (1910, jesuíta, moderno: serve de guia das fontes, não de comentário para o site sem conferir a regra dos autores).
- **Gregos**: nenhum comentário corrido; só passagens de ~25 autores (Atanásio, Orígenes, Clemente, Cirilo, Crisóstomo, Dídimo, Metódio,
  Damasceno com a *Sacra parallela*…), as duas sinopses (pseudo-Atanásio e pseudo-Crisóstomo, paráfrase) e Orígenes e Ireneu em latim.
  Evágrio: só pista. Orientais siríacos: nada cortado.
- **Modernos e Igreja**: Montfort, *L'Amour de la Sagesse éternelle* (Sb 6–11, repartição nossa), Suso, João da Cruz, Teresa, Sales,
  Teresinha, Afonso, Bossuet; Papas (*Fides et ratio* 16–19, *Evangelium vitae*, *Laudato si'*, Bento XVI); liturgia (`liturgia.md` e
  `liturgia-comuns.md`); Escrivá; pistas de Tomás (369) e do Catecismo.
- **Textos por capítulo**: 1: 47 · 2: 42 · 3: 36 · 4: 38 · 5: 26 · 6: 36 · 7: 42 · 8: 30 · 9: 38 · 10: 22 · 11: 32 · 12: 25 · 13: 32 ·
  14: 22 · 15: 19 · 16: 27 · 17: 18 · 18: 23 · 19: 16. Mais fracos: 19, 17, 15.
- **Conferido por script** (capítulo dominante de cada comentário corrido, `cap_vg`): certos Lápide, Boaventura, Hugo, Bossuet e Cornely;
  Rabano 6 empata com o 5 (folga do corte); sem medida útil, por OCR ruim, Dionísio (4, 5, 7, 11–13, 16–18), a Glosa (5, 9, 10) e Holcot
  (valem os títulos de capítulo). Passagens latinas: 1223 medidas, 24 mudaram de capítulo, 333 viraram pista (`_pistas-mod-miolo.md`).
- **Não feito**: Jansênio de Gand, Calmet, Lorino; Hipólito, *Demonstratio adversus Iudaeos* (Sb 2,12-20; PG 10 fora do khazarzar);
  Máximo Confessor; Narek; catena e escólios; audiências de Bento XVI e de Francisco em geral; comuns do Missal antigo (de memória,
  marcados «conferir»); Sales t. 22–26 (páginas de erro no cache); `sb-tudo.py` não rodado inteiro.


## Relatório do grupo lat (Sabedoria, 2026-12-27)

### Cortado (scripts pesquisa/ferramentas/base/sb-lat-*.py; arquivos em sabedoria/<ccc>/base/)
- 9 obras nos 19 capítulos: Lápide (Vivès VIII), Boaventura (atribuído), Hugo de São Caro, Dionísio Cartuxo, Glosa com Lira, Bossuet (OCR do cache); Rabano Mauro (PL 109), Holcot (1689) e Cornely (1910), baixados do archive.org.
- Curtos: Agostinho, Speculum «De libro Sapientiae» (caps. 1, 3, 6, 8; quase só texto bíblico); Isidoro, Prooemia (cap. 1).

### Aproximado / não conferido
- Todos os cortes em OCR são aproximados (folga de meia página em vários); o miolo foi medido por trigramas da Vulgata antiga, não lido.
- Lápide, Bossuet, Cornely, Boaventura, Rabano: o capítulo dominante confere (Rabano 6: empate com o 5 por causa da folga).
- Dionísio: OCR muito ruim, medida sem valor em vários; começos dos caps. 4, 5, 7, 9, 10, 16, 19 estimados (podem errar em até 1 página).
- Glosa: três colunas misturadas; caps. 5, 9, 10 sem medida (fronteiras pelos títulos «CAP.»).
- Holcot: texto bíblico em itálico quase ilegível, sem medida; fronteiras pelos títulos CAPITULUM (o do X achado à mão).
- Hugo: cap. 14 mede 15 por causa da folga; o título «CAP. XIV» confere.
- Arquivos grandes (Lápide 60–260 mil caracteres; Holcot e Cornely até ~200 mil).

### Ausentes (base/_ausentes-lat.md)
Paterius (cc 8106, sem seção do livro, conferido pelos títulos); Isidoro, Quaestiones, Allegoriae, De ortu.

### Pistas (base/_pistas-lat.md)
Jansênio de Gand, Calmet, Lorino (não procurados); prefácio geral de Bossuet aos Libri Salomonis (não cortado).

### Contagem por capítulo (arquivos deste grupo)
cap 1: 11 · caps 3, 6, 8: 10 · demais (2, 4, 5, 7, 9–19): 9

## Sabedoria: pré-pesquisa, grupo gregos (gregos e orientais), 2026-12-27

Scripts: `pesquisa/ferramentas/base/sb-gregos-{comum,citacoes,sinopses,latinos,gcs}.py` e `sb-ori-siriaco.py`.
Nenhum comentário grego corrido: só passagens e sinopses.

### Cortado
- `<autor>-passagens.md`: varredura de ~545 textos PG do cache (um por nome). Sacra parallela em separado (`damasceno-sacra-parallela`).
- `ps-atanasio-sinopse.md` e `ps-crisostomo-sinopse.md`: os 19 capítulos (baixado: `cache/sabedoria/crys-synopsis.pdf.txt`).
- `origenes-latino-passagens.md` (caps. 2, 7, 8, 11, 18) e `ireneu-adv-haereses-latim.md` (cap. 6).
- `metodio-passagens.md` (GCS 27; caps. 1–4, 7, 15, 16). Hipólito (GCS 1): nada cortado.
- `evagrio-passagens.md` (cap. 1): só pista.

### Orientais
Nada cortado. Só pistas e ausências (`_pistas-ori.md`, `_ausentes-ori.md`): Moisés bar Kepha (Sb 1,3, só pista), Narek não varrido.

### Aproximado / não conferido
- Passagens: o capítulo vem de sequências da LXX ou de frase curta inconfundível; alusões curtas, paráfrases e citações livres escapam. Versículo e contexto não conferidos um a um.
- `C.pontuar`: sem pontos (só frase curta) em atanasio 3 e 7, basilio 4, nazianzeno 1, origenes 4; Sacra parallela 17 mistura Sb 4 e 17 (4 pesa mais).
- Sinopses: paráfrase, não medível por `C.pontuar`; fronteiras pelo conteúdo, à mão.
- Latim de Orígenes, Ireneu e Metódio: OCR com aparato misturado; cortes em janela. Não medidos (salvo Metódio por `pontuar`; o 7 sem pontos).
- Ireneu: só o índice de Harvey (Sb 6,19); o grego de Ireneu no cache passou pela varredura.
- Autoria: corpus de Crisóstomo, Atanásio, Basílio e Justino traz espúrios (nota em cada arquivo).

### Por fazer (pistas)
- Hipólito, *Demonstratio adversus Iudaeos* (Sb 2,12-20): pasta PG 10 do khazarzar vazia.
- Máximo Confessor (PG 90–91 no khazarzar): não baixado nem varrido.
- Notas de Orígenes e Metódio sem trecho localizado no OCR: `_pistas-gregos-ireneu.md`, `_pistas-gregos-gcs.md`.
- Catena / escólios (Malaquias Monge): não procurados.

### Arquivos por capítulo (cap: arquivos)
- 1: 19 (atanasio basilio cirilo-alex crisostomo damasceno damasceno-sacra-parallela didimo epifanio eusebio evagrio hermas justino metodio nazianzeno nisseno origenes ps-atanasio-sinopse ps-crisostomo-sinopse teodoreto)
- 2: 15 (atanasio cirilo-alex clemente-alexandrino crisostomo cronica-pascal damasceno damasceno-sacra-parallela didimo epifanio eusebio metodio origenes-latino origenes ps-atanasio-sinopse ps-crisostomo-sinopse)
- 3: 11 (atanasio cirilo-alex clemente-alexandrino crisostomo damasceno damasceno-sacra-parallela epifanio metodio origenes ps-atanasio-sinopse ps-crisostomo-sinopse)
- 4: 12 (basilio cirilo-alex clemente-alexandrino crisostomo damasceno-sacra-parallela didimo epifanio metodio origenes ps-atanasio-sinopse ps-crisostomo-sinopse teodoreto)
- 5: 7 (atanasio clemente-alexandrino crisostomo damasceno-sacra-parallela origenes ps-atanasio-sinopse ps-crisostomo-sinopse)
- 6: 11 (basilio clemente-alexandrino damasceno-sacra-parallela didimo eusebio ireneu-adv-haereses-latim ireneu ps-atanasio-sinopse ps-crisostomo-sinopse ps-macario teodoreto)
- 7: 14 (atanasio basilio cirilo-alex clemente-alexandrino damasceno damasceno-sacra-parallela didimo eusebio metodio nazianzeno origenes-latino origenes ps-atanasio-sinopse ps-crisostomo-sinopse)
- 8: 8 (clemente-alexandrino damasceno-sacra-parallela didimo eusebio nisseno origenes-latino ps-atanasio-sinopse ps-crisostomo-sinopse)
- 9: 14 (atanasio basilio cirilo-alex clemente-alexandrino const-apost crisostomo damasceno damasceno-sacra-parallela didimo eusebio justino origenes ps-atanasio-sinopse ps-crisostomo-sinopse)
- 10: 4 (crisostomo origenes ps-atanasio-sinopse ps-crisostomo-sinopse)
- 11: 8 (damasceno damasceno-sacra-parallela didimo olimpiodoro origenes-latino origenes ps-atanasio-sinopse ps-crisostomo-sinopse)
- 12: 7 (atanasio clemente-romano damasceno-sacra-parallela didimo origenes ps-atanasio-sinopse ps-crisostomo-sinopse)
- 13: 13 (atanasio cirilo-alex cirilo-jer crisostomo damasceno-sacra-parallela didimo eusebio nisseno olimpiodoro origenes ps-atanasio-sinopse ps-crisostomo-sinopse teodoreto)
- 14: 8 (atanasio cronica-pascal damasceno-sacra-parallela didimo eusebio origenes ps-atanasio-sinopse ps-crisostomo-sinopse)
- 15: 4 (damasceno-sacra-parallela metodio ps-atanasio-sinopse ps-crisostomo-sinopse)
- 16: 8 (basilio clemente-alexandrino crisostomo damasceno-sacra-parallela metodio origenes ps-atanasio-sinopse ps-crisostomo-sinopse)
- 17: 5 (damasceno-sacra-parallela olimpiodoro origenes ps-atanasio-sinopse ps-crisostomo-sinopse)
- 18: 4 (eustacio origenes-latino ps-atanasio-sinopse ps-crisostomo-sinopse)
- 19: 4 (crisostomo eusebio ps-atanasio-sinopse ps-crisostomo-sinopse)

## Sabedoria, pré-pesquisa: grupo mod (2026-12-27)

### Cortado (`pesquisa/sabedoria/<ccc>/base/`)
- Latinos (Corpus Corporum em cache, 1237 textos): agostinho, ambrosio, jeronimo, gregorio-magno, cipriano, cassiano-isidoro, bernardo, padres, medievais (`*-passagens-sobre-sabedoria.md`); inteiros: `agostinho-civ-xvii-20` (cap. 2) e `agostinho-praedestinatione-14` (cap. 4). Nenhum poeta.
- Montfort, *L'Amour de la Sagesse éternelle* (francês, PDF de montfort.org): caps. 6–10, por parágrafos.
- Suso, *Horologium* (ed. Strange, OCR archive.org); João da Cruz; Teresa (só cap. 3); Sales (Annecy); Teresinha (caps. 6 e 11); Afonso (caps. 7 e 8); Bossuet (Lebarq).
- Magistério e Papas (`papas-sobre-sabedoria`): Vaticano I, Fides et ratio, JPII 29-1-2003 (Sb 9), encíclicas, exortações, homilias e catequeses em cache.
- Liturgia (`liturgia.md`) e São Josemaria (caps. 2, 3, 6, 7, 10, 11, 13).

### Pistas
- Santo Tomás: 369 pistas por versículo (teto de 6 por versículo), 350 páginas do Corpus Thomisticum em cache, 104 da Suma; nada no cap. 19.
- Catecismo: por número, caps. 1, 2, 7–11, 13–16, 18.
- Latinos e santos acima do teto: `_pistas-mod-latinos.md` e `_pistas-mod-santos.md`.

### Aproximado ou não conferido
- Todos os cortes latinos e de santos são janelas ou parágrafos achados por máquina; OCR não corrigido; versículo a conferir. Miolo conferido só por amostra.
- Montfort: a repartição dos parágrafos pelos capítulos é nossa; [90]–[103] (Sb 7; 8; 10) vai repetido nos caps. 7 e 8, por isso o `cap_vg` do 7 dá 8 como dominante. Caps. VII, IX–XIV, XVI–XVII do livro não foram repartidos (só citam versículos soltos).
- Dei Filius 2 não cita Sb 13 (argumenta com Rm 1,20): está no cap. 13 como paralelo, dito no rótulo. Dei Filius 1 cita Sb 8,1.
- Liturgia: só as tabelas de Felix Just (dias de semana e domingos) e o índice do Ofício. Comuns, defuntos (Sb 3), santos e Missal antigo NÃO vistos; Sb 9 (Laudes), 16,20 e 18,14-15 são indicações a conferir.

### Por fazer
- Catequeses de Bento XVI e Francisco não varridas em geral.
- Santos: só parte das obras (o que já estava em cache); Sales t. 22–26 é arquivo de erro no cache; Teresa e Teresinha com pouco material.

### Por capítulo (só arquivos do grupo mod)
| Sb | arquivos | trechos rotulados | pistas |
|---|---|---|---|
| 1 | 16 | 130 | 73 |
| 2 | 16 | 99 | 63 |
| 3 | 16 | 82 | 42 |
| 4 | 16 | 107 | 41 |
| 5 | 11 | 87 | 65 |
| 6 | 17 | 77 | 50 |
| 7 | 17 | 105 | 75 |
| 8 | 14 | 85 | 70 |
| 9 | 14 | 105 | 63 |
| 10 | 9 | 33 | 16 |
| 11 | 15 | 76 | 54 |
| 12 | 9 | 50 | 28 |
| 13 | 7 | 18 | 28 |
| 14 | 5 | 21 | 32 |
| 15 | 6 | 23 | 5 |
| 16 | 9 | 31 | 18 |
| 17 | 3 | 5 | 17 |
| 18 | 8 | 30 | 17 |
| 19 | 2 | 2 | 0 |

## Sabedoria, grupo mod, segunda leva (2026-12-27)

### Feito
1. Segunda varredura latina, Sb 10–19, 5+ palavras ou frase, sem «Sap.»: `latinos-frases-sobre-sabedoria.md` (`sb-mod-frases.py`; teto 30 por capítulo; sobras em `_pistas-mod-frases.md`).
2. Liturgia: `liturgia-comuns.md` (`sb-mod-liturgia2.py`): Lecionário (comuns, defuntos, santoral, rituais, votivas; tabelas de Felix Just) e intróitos antigos de Pentecostes (Sb 1,7) e da oitava do Natal (Sb 18,14-15), conferidos no Divinum Officium.
3. Papas: acrescentados Bento XVI 24-3-2010 (Sb 13,5) e *Fides et ratio* 16–19 inteiros (`papas-fides-et-ratio-16-19.md`, caps. 7, 9, 13). *Laudato si'* e *Evangelium vitae* já estavam.
4. Miolo (`sb-mod-miolo.py`, só trechos latinos): 1223 medidos; 806 com o capítulo dominante; 37 mantidos por frase célebre; 10 por citação com texto (vários capítulos); **24 mudaram de capítulo**; **346 saíram** (333 sem texto do capítulo, viraram pista em `_pistas-mod-miolo.md`; 13 já estavam no capítulo certo).
5. Montfort: §§90–103 sem repetição (7: 90–92, 94, 96–97, 100; 8: 93, 98–99; 10: 95; 11: 101–103). Os caps. 7–10 do arquivo agora têm o próprio capítulo dominante no `cap_vg`.

### Aproximado ou não conferido
- Dos 333 retirados, 241 tinham «confirmada pelo texto» no critério frouxo (palavras em comum). Amostra de 4: notas de Migne ou alusões sem texto. Os demais não foram olhados; o lugar de cada um está na pista.
- Miolo não se aplica a textos em francês, espanhol, italiano e português (santos, Montfort, Papas).
- Os achados por frase (item 1) podem ser alusão ou fórmula litúrgica; não lidos um a um.
- Missal antigo: epístolas e ofertórios de mártires (Sb 3, 5, 10), Sb 1,7 e 18,14-15 no Missal atual e o ofício de Corpus Christi são **de memória: conferir** (marcados no arquivo). Os comuns do Missal antigo não baixaram.
- *Spe salvi* não cita a Sabedoria por referência. Audiências de Bento XVI e Francisco: não varridas em geral.

### Ordem para refazer
`sb-mod-latinos.py` → `sb-mod-santos.py` → `sb-mod-frases.py` → `sb-mod-miolo.py` (uma vez só); `sb-mod-igreja.py` e `sb-mod-liturgia2.py` à parte.

### Por capítulo (arquivos do grupo mod)
| Sb | arquivos | trechos rotulados | dos quais da 2.ª varredura |
|---|---|---|---|
| 1 | 18 | 104 | 3 |
| 2 | 18 | 72 | 1 |
| 3 | 16 | 57 | 0 |
| 4 | 17 | 77 | 0 |
| 5 | 10 | 71 | 0 |
| 6 | 16 | 65 | 0 |
| 7 | 19 | 72 | 1 |
| 8 | 13 | 55 | 0 |
| 9 | 15 | 78 | 2 |
| 10 | 9 | 54 | 30 |
| 11 | 15 | 83 | 31 |
| 12 | 9 | 56 | 21 |
| 13 | 10 | 19 | 7 |
| 14 | 5 | 25 | 11 |
| 15 | 6 | 17 | 6 |
| 16 | 10 | 30 | 8 |
| 17 | 4 | 10 | 4 |
| 18 | 10 | 56 | 30 |
| 19 | 3 | 3 | 2 |
