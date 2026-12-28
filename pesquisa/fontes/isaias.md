# Isaías: mapa das fontes (pré-pesquisa de 2026-12-28)

Mapa de Isaías (66 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo (branch `base-isaias`), com os relatórios dos três
grupos copiados abaixo (originais e `PEDIDO.md` em `pesquisa/cache/isaias/relatorios/`).

- **Onde estão os textos**: `isaias/<ccc>/base/<autor>-<obra>.md`; índice `isaias/<ccc>/BASE.md`; em cada `base/`, os `_ausentes-<grupo>*.md` e
  `_pistas-<grupo>*.md`. 2374 textos ao todo, 1053 orientais.
- **Scripts**: `pesquisa/ferramentas/base/is-{lat,gregos,ori,mod}-*.py`; módulos `_isaias_comum.py` (NV, Vulgata com `cap_vg`, LXX `Isa`) e
  `is-*-comum.py`. Refazer: `is-tudo.py` (não rodado inteiro; `is-gregos-pg-ocr.py` depois de `is-gregos-corridos.py`).
- **Numeração**: nossa = NV = hebraico. Duas bordas: NV 8,23 = Vg 9,1 (NV 9,1–20 = Vg 9,2–21) e o fim de NV 63,19 = Vg 64,1. Is 36–39 repete 2 Rs 18–20;
  Is 2,2-4 = Mq 4,1-3.
- **Comentários corridos**: latinos, nos 66 capítulos, Jerônimo (13–23 em dobro: livro V, literal, e VI–VII, espiritual), Haimo, Herveu, Glosa ordinária,
  Tomás (*Expositio*, com collationes), Hugo, Glosa com Lira, Lápide, Sánchez e Knabenbauer; Dionísio (65, falta o 20). Gregos: Eusébio, Teodoreto e Cirilo
  (66 cada), Procópio (65, falta o 4), pseudo-Basílio (1–16), Crisóstomo (1–8,10); Efrém em latim (43 capítulos); Orígenes, 9 homilias (Is 4, 6, 7, 8, 10, 11).
  Parciais: Ruperto (26), Patério (46), Gerhoh (12 e 38), Ricardo de São Vítor (7), Jerônimo cartas 18 A e B (6), Crisóstomo *Vidi Dominum* (6).
- **Enormes** (ler por lema): Lápide, Sánchez, Knabenbauer, Hugo e Glosa com Lira, até 160 mil caracteres por capítulo; pseudo-Basílio até 120 mil.
- **Edição moderna, citação curta**: Eusébio e Teodoreto.
- **Textos por capítulo**: 1: 66 · 2: 41 · 3: 40 · 4: 31 · 5: 49 · 6: 55 · 7: 59 · 8: 45 · 9: 49 · 10: 38 · 11: 52 · 12: 32 · 13: 28 · 14: 39 · 15: 20 · 16: 21 · 17: 18 · 18: 21 · 19: 28 · 20: 17 · 21: 28 · 22: 29 · 23: 21 · 24: 25 · 25: 33 · 26: 31 · 27: 29 · 28: 38 · 29: 43 · 30: 37 · 31: 24 · 32: 26 · 33: 39 · 34: 24 · 35: 40 · 36: 20 · 37: 26 · 38: 31 · 39: 18 · 40: 58 · 41: 30 · 42: 44 · 43: 38 · 44: 33 · 45: 43 · 46: 26 · 47: 27 · 48: 31 · 49: 41 · 50: 42 · 51: 39 · 52: 38 · 53: 67 · 54: 40 · 55: 41 · 56: 35 · 57: 30 · 58: 44 · 59: 33 · 60: 36 · 61: 42 · 62: 28 · 63: 41 · 64: 30 · 65: 43 · 66: 63.
  Mais fracos: 20, 17, 39, 15, 36, 16, 18, 23, 31.
- **Conferido por script** (`continuo/ferramentas/auditar-cortes-vg.py`, capítulo dominante): 66/66 em Jerônimo, Haimo, Herveu, Hugo, Lápide, Sánchez,
  Knabenbauer, Cirilo e Teodoreto; Eusébio 65; Glosa com Lira 63; Dionísio 61 de 65; Tomás 59 (nos outros cita mais outro capítulo, mas o corte é o da
  própria página). O começo dos arquivos de OCR traz folga, com o fim do capítulo anterior. Miolo não lido.
- **Não feito**: Hesíquio (OCR grego ilegível), Crisóstomo armênio 8,11–64, fragmentos de Orígenes (PG 13), Caetano (OCR ilegível), Tiago de Sarug e Narek
  (fora do cache), São Boaventura *De donis*, Santa Teresa.


## Relatório do grupo lat (Isaías, 2026-12-28)

### Cortado (`pesquisa/ferramentas/base/is-lat-*.py`; arquivos em `isaias/<ccc>/base/`): 845 arquivos
| Obra | Caps | Fonte e corte | Miolo (capítulo dominante) |
|---|---|---|---|
| Jerônimo (CC 7170; 13–23 com o livro V e os VI–VII) | 66 | títulos «Cap.» e chamadas de nota | 66/66 |
| Haimo (9072), Herveu (11181) | 66 cada | títulos CAPUT | 66/66 |
| Glosa ordinária (8956) | 66 | títulos CAPUT | curtos demais em 12, 20, 35; 4 cita mais o 11 |
| Tomás, *Expositio* com collationes (Corpus Thomisticum) | 66 | títulos «Caput» | 59/66; em 18, 19, 20, 25, 27, 54, 62 cita mais outro capítulo (o corte é o da própria página) |
| Lápide (Vivès XI), Sánchez (1615), Knabenbauer (1887) | 66 cada | OCR; títulos e trigramas | 66/66 |
| Glosa com Lira (1603, t. IV) | 66 | OCR ruim; trigramas e títulos | 64/66; 20 e 35 quase sem medida |
| Hugo de São Caro (t. IV, ed. de **1669**: o OCR da de 1754 veio em letras gregas) | 66 | OCR | 66/66 |
| Dionísio Cartuxo (Opera omnia t. 8, 1899) | 65 | OCR; título de página e trigramas | fracos 12, 31, 56, 64; **falta o 20** (não localizado no OCR) |
| Ruperto, *De Trinitate*, In Isaiam (10873) | 26 | à mão pela citação (não é corrido) | unidades que juntam capítulos vão nos dois |
| Patério (8106) | 46 | nota de rodapé de cada seção | curtos, vários sem medida |
| Isidoro: *De fide catholica* (passagens, ≤8), Prooemia, Allegoriae, De ortu | 41 + 1 | notas de rodapé | citações curtas |
| Gerhoh (12, 38), Ricardo *De Emmanuele* (7), Bossuet *Explication* de 7,14 (francês) | 4 | obra inteira | — |

### Aproximado ou não conferido
- Miolo não lido; OCR sem correção. Lápide, Sánchez, Knabenbauer, Hugo, Dionísio, Glosa/Lira: medidos por trigramas, não conferidos título a título; as fronteiras têm folga e trazem linhas do vizinho.
- `auditar-cortes-vg.py` acusa dezenas de falsos erros em Sánchez, Glosa/Lira e Dionísio: o `norm` apaga tudo entre «(» e «)», e no OCR os parênteses soltos levam páginas inteiras. A medida da tabela troca os parênteses por espaço (mesmo critério de trigramas).
- Bordas: o trecho de Vg 9,1 vai no arquivo do 8 e o de Vg 64,1 no do 63, sob «===== Vg …». Onde o fim não se achou pelo lema (marcado «corte aproximado» na linha Cobre), são os primeiros 15 mil caracteres do capítulo.
- Ruperto e Bossuet: fronteiras por leitura das citações e dos títulos.
- Colunas da PL só onde o Corpus Corporum as traz.

### Pistas e ausentes
`base/_pistas-lat.md` (Dionísio 20; mais trechos de Isidoro) e `base/_ausentes-lat.md` (capítulos que Ruperto não trata).

### Falhou
Nada ficou sem cortar do pedido, fora o Dionísio 20. Corpus Corporum só pelo cache.

### Contagem por capítulo (arquivos do grupo)
- 17: 1
- 15: 7
- 14: 2, 3, 5, 6, 9–12, 51, 52, 54–57, 61, 63, 65, 66
- 13: 4, 8, 14, 18, 21, 26, 28, 30, 32, 33, 35, 40–43, 45, 53, 60, 62
- 12: 15, 23–25, 27, 29, 31, 34, 37, 38, 44, 46–48, 50, 58, 59, 64
- 11: 13, 16, 17, 19, 22, 36, 39, 49
- 10: 20

## Grupo lat, 2.ª leva (2026-12-28)

### Mudou
- **Dionísio Cartuxo**: o 20 não está no exemplar (a digitalização pula as pp. 478–479: imagem n432 = p. 477, n433 = p. 480; conferido nas imagens). Fica pista; o 21 está sem o começo.
- Dionísio, fronteiras conferidas pelos títulos «Expositio capituli»: 12, 13, 31–33, 56, 57, 63–66 (sem folga ali); tirada do 11 a folha repetida do 12. O 56 tem só o começo (nova lacuna da digitalização).
- **Caetano** (só Is 1–3): está em `caetano_opera_1639_djvu.txt`, mas o OCR é ilegível; pistas em 001–003 (`is-lat-caetano.py`).

### Confirmado, sem mudança
- Patério 10 (Is 10,27) e 27 (Is 27,1) certos. Glosa ordinária 4 certo (cita o 11); 8 certo (o «9» vinha da borda de Vg 9,1).
- Amostra do começo (Sánchez 9 e 53, Lápide 10 e 25, Knabenbauer 4 e 40, Hugo 12 e 39, Glosa/Lira 11, 56, 35): todos trazem o começo certo; antes dele há a folga, com o fim do capítulo anterior (nos de título em página, até ~200 linhas na Glosa/Lira).
- Auditor corrigido: Haimo, Herveu, Jerônimo, Lápide, Sánchez, Knabenbauer e Hugo 66/66; Dionísio 61/65; Glosa/Lira 63/66.

### Segue aproximado
- Tudo o que é OCR: folga nas bordas, sem correção, miolo não lido.
- Dionísio: fora das fronteiras listadas, o corte é por título de página; pode haver outras páginas puladas (não varrido).

## Isaías: pré-pesquisa, grupo gregos (gregos e orientais), 2026-12-28

Scripts em `pesquisa/ferramentas/base/`: `is-gregos-{comum,corridos,homilias,procopio,sinopses,citacoes}.py` e `is-ori-{homilias,efrem,pistas}.py`.
Cabeçalhos com `Oriental: sim`. 1096 arquivos de texto nos 66 capítulos.

### Textos cortados
- Corridos gregos: Eusébio (66), Teodoreto (66), Cirilo (65: falta o 54), Procópio (65: falta o 4), pseudo-Basílio (1–16), Crisóstomo (1–8, o 8 só até 8,10).
- Crisóstomo: *Vidi Dominum* 1–6 (cap. 6) e *Ego Dominus feci lumen* (cap. 45), inteiras.
- Orígenes, 9 homilias (latim de Jerônimo): caps. 4, 6, 7, 8, 10, 11.
- Efrém (Assemani II, latim do OCR): 43 caps (1–11, 14–43, 65–66).
- Sinopses pseudo-Atanásio e pseudo-Crisóstomo: livro inteiro, só no cap. 1.
- Passagens: 757 arquivos `<autor>-passagens.md` (varredura dos PDFs gregos do cache; até 12 trechos por capítulo e autor; nenhuma nos caps. 15 e 20). *Sacra parallela* e ps-Máximo em separado.

### Só pista / não vai ao site
- Isho`dad, Dionísio bar Salibi, Teodoro bar Koni (todos os caps.) e Narsai (cap. 6, syriaccorpus 85).
- Evágrio, Malalas, Crônica Pascal, Sincelo e textos de autor não identificado: só em `_pistas-gregos-citacoes.md`.

### O que falhou
- Cirilo: o PDF do khazarzar salta a PG 70, 1177–1232 (fim do 53, todo o 54, 55,1–9). Não procurado no volume da PG.
- Procópio: o texto grego não tem o fim do 3 nem o 4.
- Efrém: o latim vai até 43 e retoma no fim do 65; 12–13 não têm corte próprio (se comentados, estão no 11; não conferido).
- Hesíquio: ed. Faulhaber achada (https://archive.org/details/interpretatio), mas o grego do OCR é ilegível e não há tesseract grc: pista no cap. 1.
- Crisóstomo armênio (8,11–64, latim): não achado no archive.org.
- Afraates, Tiago de Sarug, Narek: não separados por capítulo (pista no cap. 1). Teodoro de Heracleia, Basílio de Selêucia, Hipólito, Metódio, fragmentos de Orígenes (PG 13): não procurados.

### Aproximado / não conferido
- Eusébio, Cirilo, Teodoreto: fronteiras por lemas da LXX. Começam depois do v. 2 (o começo está no arquivo anterior): Eusébio 7, 8, 10, 16, 20, 36, 37, 65; Teodoreto 7, 20, 37; Cirilo 55 (lacuna). Aviso no cabeçalho.
- Medida (`C.pontuar` / Vulgata): todos os gregos corridos com o capítulo certo como dominante; sem medida: Eusébio 39 (muito curto).
- Homilias de Orígenes distribuídas por tema: o cap. 4 (hom. 3) trata sobretudo de 11,1-3. Efrém: 15 caps. com pouca medida (Peshitta/OCR), nenhum com outro capítulo dominante.
- Sem medida: sinopses (paráfrase).
- 8,23 (Vg 9,1) vai nos caps. 8 e 9 (Eusébio, Cirilo, Teodoreto, Procópio); o começo de 63,19b (início do 64 nas edições) vai nos caps. 63 e 64.
- Cirilo, final (caps. 59–66 em parte): o PDF usa fonte antiga, convertida por script, sem acentos (marcado no texto).
- Passagens: capítulo por sequências da LXX (inclui citações via NT); versículo, contexto, autoria e colunas não conferidos; em cerca de 90 arquivos outro capítulo pesa mais na soma dos trechos. O corte não distingue quem comenta de quem só cita.
- Colunas da PG aproximadas. Eusébio, Teodoreto: edições modernas (citação curta).

### Arquivos deste grupo por capítulo
1: 35 · 2: 21 · 3: 23 · 4: 15 · 5: 24 · 6: 25 · 7: 25 · 8: 26 · 9: 22 · 10: 21 · 11: 23 · 12: 10 · 13: 16 · 14: 19 · 15: 6 · 16: 9 · 17: 7 · 18: 7 · 19: 15 · 20: 5 · 21: 8 · 22: 15 · 23: 8 · 24: 9 · 25: 17 · 26: 8 · 27: 14 · 28: 19 · 29: 23 · 30: 18 · 31: 11 · 32: 9 · 33: 19 · 34: 14 · 35: 20 · 36: 9 · 37: 9 · 38: 8 · 39: 7 · 40: 25 · 41: 12 · 42: 23 · 43: 20 · 44: 17 · 45: 23 · 46: 12 · 47: 10 · 48: 15 · 49: 21 · 50: 20 · 51: 19 · 52: 18 · 53: 26 · 54: 18 · 55: 17 · 56: 13 · 57: 14 · 58: 21 · 59: 17 · 60: 11 · 61: 19 · 62: 17 · 63: 22 · 64: 11 · 65: 23 · 66: 33

## Isaías: grupo gregos, segunda leva, 2026-12-28

### O que mudou
- Fronteiras conferidas pelo conteúdo: Eusébio 7, 8, 10, 16, 20, 36, 37, 65 (mudaram 8 e 37; os outros já estavam certos) e Teodoreto 7, 20, 37 (recortados). Eusébio 16: não há comentário separado a 16,1–3.
- Cirilo: lacuna fechada pelo OCR grego da PG 70 (archive.org, `is-gregos-pg-ocr.py`): fim do 53, 54 inteiro, 55,1–9. Rodar sempre depois de `is-gregos-corridos.py cir`.
- Passagens (`is-gregos-citacoes.py`): de 748 para 632 arquivos. Saíram 383 trechos em que outro capítulo dominava (descartados) e 419 cadeias de citações sem explicação (viraram pista); Justino, Clemente Romano, Barnabé e Ireneu ficaram com as cadeias. Sem passagens: caps. 15, 17, 20, 39.
- Novos (`is-gregos-extras.py`): Catequeses 12–13 de Cirilo de Jerusalém (15 caps.), Hipólito (21) e Metódio (11) pelo GCS, Ireneu latino de Harvey (7, 9, 11, 53, 65), Afraates em latim de Parisot (29).

### O que falhou
- Procópio 3,16–4,6: a lacuna é da própria PG 87/2 (pontos impressos no OCR). Não há o que cortar; cap. 4 sem Procópio.
- Orígenes, fragmentos da PG 13: o OCR leu o latim em letras gregas, ilegível: pista.
- Basílio de Selêucia (PG 85): nenhuma homilia sobre Isaías achada pelos títulos no OCR: pista.
- Ireneu latino: nenhuma janela para 61.
- Tiago de Sarug e Narek: não estão no cache.

### Segue aproximado / não conferido
- Cirilo 53–55, trecho em OCR: κ lido χ, β lido δ, palavras partidas, linhas possivelmente perdidas, restos de nota (inclusive no começo do trecho do 53). Transcrever da imagem.
- Ireneu latino e Afraates: janelas em volta do lema ou da referência impressa; podem pegar o trecho vizinho; livro, capítulo e siríaco não conferidos.
- Hipólito e Metódio: OCR com aparato; autoria dos fragmentos não conferida.
- O filtro de cadeia de citações é por script (proporção de texto bíblico e palavras de explicação): não conferido um a um. *Sacra parallela* quase toda virou pista.
- Medida: Cirilo (66), Teodoreto, Procópio com o capítulo certo como dominante; Eusébio 39 sem medida (curto); passagens sem nenhum arquivo dominado por outro capítulo.

### Arquivos do grupo por capítulo (contagem nova; 1053 no total, 632 de passagens)
1: 35 · 2: 18 · 3: 22 · 4: 13 · 5: 25 · 6: 25 · 7: 26 · 8: 27 · 9: 22 · 10: 18 · 11: 24 · 12: 10 · 13: 15 · 14: 21 · 15: 6 · 16: 7 · 17: 5 · 18: 8 · 19: 13 · 20: 6 · 21: 8 · 22: 15 · 23: 8 · 24: 6 · 25: 15 · 26: 10 · 27: 14 · 28: 19 · 29: 25 · 30: 15 · 31: 9 · 32: 8 · 33: 16 · 34: 10 · 35: 19 · 36: 8 · 37: 11 · 38: 9 · 39: 5 · 40: 27 · 41: 11 · 42: 19 · 43: 17 · 44: 16 · 45: 21 · 46: 10 · 47: 10 · 48: 14 · 49: 18 · 50: 21 · 51: 19 · 52: 17 · 53: 30 · 54: 19 · 55: 16 · 56: 14 · 57: 12 · 58: 21 · 59: 16 · 60: 12 · 61: 19 · 62: 11 · 63: 21 · 64: 10 · 65: 20 · 66: 36

## Isaías, pré-pesquisa: grupo mod (2026-12-28)

Total: 592 arquivos, 1879 trechos, 4320 pistas, nos 66 capítulos.

### Cortado (`pesquisa/isaias/<ccc>/base/`)
- Latinos (`is-mod-latinos.py`, Corpus Corporum em cache, sem os comentários corridos): agostinho, ambrosio, jeronimo, gregorio-magno, cipriano, tertuliano, padres, bernardo, medievais, poetas. Teto 8 por arquivo.
- Inteiros: De civitate Dei XVIII, 29 (cap. 53); XX, 21 (66); XX, 30 (42); Jerônimo, cartas 18 A e B (6).
- Tomás (`is-mod-tomas.py`): 85 das 86 páginas pedidas da Suma (sth2000 não abriu: resposta curta) e o que havia em cache; 1011 pistas por versículo; trechos em 21 capítulos.
- Santos (`is-mod-santos.py`): Sales, João da Cruz, Teresinha, Montfort, Vianney, Granada, Bossuet, Belarmino, Newman, Afonso (Novena del santo Natale e Glorie por OCR).
- Afonso, concordância do IntraText (`is-mod-afonso.py`): «isa» e «isaia», 230 citações; 31 capítulos.
- Papas (`is-mod-igreja.py`): citação curta e link; cânticos das Laudes (2, 12, 26, 33, 38, 40, 42, 45, 61, 66), 1987–1989, Dominum et vivificantem, Salvifici doloris, Redemptoris Mater e os de outros livros em cache.
- Catecismo (7 capítulos com trecho; o resto pista), liturgia (Lecionário, Ofício, comuns), Escrivá (21 capítulos).
- `is-mod-conferir.py`: cada trecho conferido por script (cita o capítulo, frase célebre ou texto dele); 1 saiu.

### Aproximado ou não conferido
- Escolha e corte por máquina, sem leitura: «trata» ou «só cita» é heurística (texto do capítulo no parágrafo e marca de explicação). Pode haver trecho que só cita.
- O versículo do rótulo é o mais provável. Colunas da PL vêm do Corpus Corporum; links do Corpus não abertos (fora do ar).
- OCR não corrigido (Granada, Sales, Belarmino, Bossuet, Afonso).
- Liturgia: as indicações do Saltério, as antífonas do Ó, o «Rorate» e o «Sanctus» são de memória: conferir. Missal antigo não visto.
- Papas: a audiência de 31-10-2001 (45) e a de 16-7-2003 (66) foram postas à mão pela data, conferidas pelo conteúdo. Bento XVI não varrido. 29 quartas-feiras deram 404.
- Catecismo: só as 49 páginas pt em cache.

### O que falhou ou ficou de fora
- IntraText: 62 das 107 páginas de Afonso não baixaram (web.archive limita; o site direto dá erro de certificado). Viraram pista com link; repetir `is-mod-afonso.py`.
- Santa Teresa: nada achado nos textos em cache.
- São Boaventura (De donis e outros): nada no cache do Corpus Corporum; não procurado em outra fonte.
- Newman, Teresinha: só o que havia em cache; não baixei obras novas.
- Suplemento da Suma não visto.

### Por autor (capítulos, trechos)
- afonso-ocr-passagens: 7, 12
- afonso-passagens: 31, 76
- agostinho-civ-xviii-29: 1, 1
- agostinho-civ-xx-21: 1, 1
- agostinho-civ-xx-30: 1, 1
- agostinho-passagens: 15, 56
- ambrosio-passagens: 11, 25
- bellarmino-passagens: 22, 36
- bernardo-passagens: 21, 50
- bossuet-passagens: 31, 66
- catecismo: 7, 9
- cipriano-passagens: 10, 19
- escriva-pontos-que-citam-isaias: 21, 61
- granada-passagens: 14, 26
- gregorio-magno-passagens: 40, 107
- jeronimo-cartas-18a-18b: 1, 1
- jeronimo-passagens: 30, 101
- joao-da-cruz-passagens: 2, 2
- liturgia: 54, 175
- liturgia-comuns: 25, 81
- medievais-passagens: 66, 457
- montfort-passagens: 2, 2
- newman-passagens: 23, 42
- padres-passagens: 45, 196
- papas: 43, 154
- poetas-passagens: 2, 2
- sales-passagens: 32, 62
- teresinha-passagens: 3, 10
- tertuliano-passagens: 9, 17
- tomas-passagens: 21, 28
- vianney-passagens: 1, 3

### Por capítulo (só o grupo mod)
| Is | arquivos | trechos | pistas |
|---|---|---|---|
| 1 | 18 | 79 | 188 |
| 2 | 12 | 45 | 99 |
| 3 | 5 | 14 | 85 |
| 4 | 7 | 14 | 34 |
| 5 | 12 | 44 | 119 |
| 6 | 16 | 61 | 111 |
| 7 | 21 | 79 | 99 |
| 8 | 8 | 19 | 72 |
| 9 | 17 | 58 | 120 |
| 10 | 5 | 13 | 57 |
| 11 | 18 | 65 | 117 |
| 12 | 9 | 31 | 30 |
| 13 | 5 | 13 | 30 |
| 14 | 9 | 24 | 71 |
| 15 | 2 | 5 | 16 |
| 16 | 4 | 11 | 30 |
| 17 | 2 | 3 | 5 |
| 18 | 3 | 4 | 14 |
| 19 | 4 | 14 | 36 |
| 20 | 1 | 5 | 13 |
| 21 | 8 | 13 | 35 |
| 22 | 6 | 17 | 35 |
| 23 | 2 | 4 | 24 |
| 24 | 6 | 15 | 43 |
| 25 | 5 | 21 | 35 |
| 26 | 9 | 30 | 107 |
| 27 | 4 | 8 | 45 |
| 28 | 10 | 23 | 65 |
| 29 | 8 | 34 | 72 |
| 30 | 12 | 34 | 94 |
| 31 | 5 | 11 | 20 |
| 32 | 6 | 11 | 46 |
| 33 | 12 | 31 | 72 |
| 34 | 5 | 6 | 27 |
| 35 | 8 | 29 | 63 |
| 36 | 1 | 4 | 14 |
| 37 | 4 | 11 | 32 |
| 38 | 13 | 38 | 67 |
| 39 | 2 | 8 | 17 |
| 40 | 19 | 91 | 159 |
| 41 | 8 | 11 | 36 |
| 42 | 14 | 42 | 86 |
| 43 | 10 | 40 | 85 |
| 44 | 5 | 13 | 50 |
| 45 | 11 | 34 | 97 |
| 46 | 5 | 12 | 37 |
| 47 | 6 | 10 | 27 |
| 48 | 7 | 17 | 54 |
| 49 | 15 | 48 | 103 |
| 50 | 12 | 35 | 71 |
| 51 | 6 | 16 | 60 |
| 52 | 9 | 46 | 76 |
| 53 | 26 | 112 | 200 |
| 54 | 8 | 22 | 77 |
| 55 | 12 | 36 | 81 |
| 56 | 9 | 28 | 52 |
| 57 | 6 | 13 | 53 |
| 58 | 17 | 60 | 109 |
| 59 | 8 | 17 | 65 |
| 60 | 11 | 39 | 68 |
| 61 | 12 | 48 | 74 |
| 62 | 6 | 18 | 35 |
| 63 | 9 | 30 | 79 |
| 64 | 9 | 22 | 56 |
| 65 | 10 | 21 | 83 |
| 66 | 18 | 49 | 88 |

## Isaías, grupo mod: segunda leva (2026-12-28)

Total agora (grupo mod): 476 arquivos, 1263 trechos, 4458 pistas (antes: 592 / 1879 / 4320). A queda é o filtro novo dos latinos e a leitura das janelas.

### O que mudou
- Afonso (IntraText): 104 das 107 páginas; 50 capítulos, 164 trechos (antes 31 / 76).
- Papas: João Paulo II 1987–1990 (it) e cânticos das Laudes 2001–2003; Bento XVI (audiências, homilias e Angelus de dezembro e janeiro), Verbum Domini, Spe salvi, Deus caritas est. 43 capítulos, 183 trechos; 57 com link de Bento XVI.
- Janelas lidas por alto (Bossuet, Sales, Granada, Belarmino, João da Cruz, Montfort, Vianney, Newman, Teresinha, Afonso OCR): 101 excluídas (índices, notas de editor, chamada de rodapé lida como capítulo, listas de referências), viraram pista; recorte agora em fim de frase. Lista: cache/isaias/modernos/santos/excluir.json.
- Correção: «Esaii» (Esaú no OCR) e número colado à sigla não valem mais como citação.
- Latinos: filtro «comenta» (o autor retoma ou explica as palavras). Amostra antes: 9 de 20 comentavam; depois: 17 de 20 (julgamento meu, sobre o recorte de ~950 caracteres em volta da citação).
- Liturgia: antífonas do Ó, «Rorate» (Divinum Officium) e «Sanctus» (Ordinário) conferidos; cânticos das Laudes confirmados pelas catequeses de João Paulo II.

### Falhou
- Afonso: 3 páginas não baixaram (pista com link).

### Segue aproximado ou não conferido
- Dia do Saltério dos cânticos: só 42 (quarta semana) e 45 (sexta, I) ditos na fonte; nos outros o arquivo diz «não conferido».
- As janelas foram lidas em resumo (começo, trecho em volta da citação, fim), não inteiras; pode sobrar nota de rodapé dentro de alguma. Depois da correção da sigla não reli as janelas.
- Latinos, Tomás, Papas e Afonso: escolha por máquina; OCR não corrigido.
- O filtro novo pode ter mandado para pista comentário bom e curto (estão em _pistas-mod-latinos.md, só as 6 primeiras por capítulo e autor).
- Teresa e Boaventura seguem sem trecho; Suplemento da Suma não visto.

### Por capítulo (só o grupo mod)
| Is | arquivos | trechos | pistas |
|---|---|---|---|
| 1 | 14 | 44 | 184 |
| 2 | 9 | 34 | 102 |
| 3 | 4 | 7 | 86 |
| 4 | 5 | 7 | 37 |
| 5 | 10 | 30 | 119 |
| 6 | 16 | 40 | 110 |
| 7 | 18 | 49 | 106 |
| 8 | 5 | 12 | 73 |
| 9 | 13 | 40 | 133 |
| 10 | 6 | 10 | 58 |
| 11 | 14 | 40 | 136 |
| 12 | 8 | 22 | 33 |
| 13 | 2 | 5 | 31 |
| 14 | 5 | 11 | 73 |
| 15 | 2 | 4 | 16 |
| 16 | 3 | 7 | 30 |
| 17 | 2 | 3 | 5 |
| 18 | 0 | 0 | 16 |
| 19 | 4 | 13 | 36 |
| 20 | 1 | 3 | 13 |
| 21 | 7 | 8 | 36 |
| 22 | 3 | 6 | 36 |
| 23 | 1 | 1 | 24 |
| 24 | 7 | 11 | 42 |
| 25 | 6 | 18 | 34 |
| 26 | 8 | 28 | 106 |
| 27 | 3 | 3 | 45 |
| 28 | 6 | 15 | 70 |
| 29 | 6 | 8 | 73 |
| 30 | 9 | 26 | 96 |
| 31 | 3 | 6 | 22 |
| 32 | 5 | 8 | 46 |
| 33 | 10 | 22 | 74 |
| 34 | 2 | 4 | 28 |
| 35 | 8 | 17 | 64 |
| 36 | 1 | 3 | 14 |
| 37 | 3 | 9 | 33 |
| 38 | 10 | 32 | 70 |
| 39 | 2 | 7 | 17 |
| 40 | 18 | 63 | 166 |
| 41 | 6 | 7 | 38 |
| 42 | 12 | 27 | 90 |
| 43 | 8 | 29 | 88 |
| 44 | 5 | 15 | 45 |
| 45 | 9 | 19 | 98 |
| 46 | 4 | 5 | 38 |
| 47 | 5 | 5 | 29 |
| 48 | 5 | 10 | 54 |
| 49 | 12 | 40 | 109 |
| 50 | 9 | 22 | 75 |
| 51 | 6 | 9 | 60 |
| 52 | 7 | 34 | 76 |
| 53 | 24 | 92 | 203 |
| 54 | 7 | 14 | 81 |
| 55 | 11 | 28 | 85 |
| 56 | 7 | 11 | 56 |
| 57 | 4 | 11 | 52 |
| 58 | 11 | 39 | 114 |
| 59 | 5 | 9 | 66 |
| 60 | 11 | 31 | 77 |
| 61 | 9 | 38 | 83 |
| 62 | 4 | 9 | 39 |
| 63 | 6 | 23 | 80 |
| 64 | 8 | 16 | 59 |
| 65 | 9 | 17 | 81 |
| 66 | 13 | 27 | 89 |
