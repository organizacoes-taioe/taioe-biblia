# Ezequiel: mapa das fontes (pré-pesquisa de 2026-12-28)

Mapa de Ezequiel (48 capítulos) para a pesquisa de cada capítulo, feito numa conversa manual em paralelo ao trabalho contínuo (branch `base-ezequiel`), com os relatórios
dos três grupos copiados abaixo (originais e `PEDIDO.md` em `pesquisa/cache/ezequiel/relatorios/`).

- **Onde estão os textos**: `ezequiel/<ccc>/base/<autor>-<obra>.md`; índice `ezequiel/<ccc>/BASE.md`. 1006 textos ao todo, 313 orientais (fracos: Ez 35, 39, 6, 25, 27, 45, 26, 41).
- **Scripts**: `pesquisa/ferramentas/base/ez-{lat,gregos,ori,mod}-*.py`; módulo `_ezequiel_comum.py` (NV, Vulgata com `cap_vg`, LXX `Ezek`).
- **Numeração**: nossa = NV = hebraico = LXX. A Vulgata antiga difere numa borda: Vg 20,45-49 = nosso 21,1-5 (Vg 21,1-32 = nosso 21,6-37). **Nas obras em OCR o comentário a Vg 20,45-49
  ficou no arquivo do 20** (só Jerônimo o tem também no 21): ao preparar o Ez 21, ler o fim do 20.
- **Comentários corridos**: latinos, nos 48 capítulos, Jerônimo, Rábano, Glosa com Lira, Dionísio, Lápide, Sánchez e Knabenbauer; Maldonado (47, falta o 45); Gregório Magno, as homilias
  (Ez 1–4 e 40); Ruperto (17); Ricardo de São Vítor (1 e 40–48); Patério (23). Tomás não comentou Ezequiel; a Glosa ordinária da PL 114 não o traz; Hugo de São Caro (t. V) não abriu.
  Gregos: Teodoreto (48); Efrém em latim (36); Orígenes, 14 homilias no latim de Jerônimo e os *Selecta* (22 capítulos); Afraates (18); a homilia 1 de Macário (o carro, Ez 1).
- **Inteiros**: Agostinho, sermões 46 e 47 (Ez 34) e *De gratia et libero arbitrio* 14 (Ez 36); Tertuliano, *De resurrectione* 29–32 (Ez 37); Ambrósio, *De institutione virginis* 8–9 (Ez 44).
- **Não conferido**: miolo não lido, OCR sem correção; Maldonado 12–17 com páginas fora de ordem; passagens e colunas da PG sem conferência; o filtro das passagens latinas é folgado
  (pode haver trecho que só cita); Santo Afonso em parte não baixou; «Vidi aquam» de memória. Sem trecho: Teresa, Teresinha, Montfort; Tiago de Sarug (o carro) e Narek fora do cache.
- **Daniel**: pré-pesquisa própria (`pesquisa/fontes/daniel.md`).

---

## Relatório do grupo lat (latinos)

### Relatório do grupo lat (Ezequiel, 2026-12-28)

#### Cortado (`pesquisa/ferramentas/base/ez-lat-*.py`; arquivos em `ezequiel/<ccc>/base/`): 449 arquivos
| Obra | Caps | Fonte e corte |
|---|---|---|
| Jerônimo (CC 21347) | 48 | chamadas das notas «(Cap. N)»; 12, 39, 40 pelo lema |
| Gregório Magno, *Homiliae* (CC 21412) | 1–4, 40 | por homilia; I,12 no 3 e no 4 |
| Rábano (PL 110, OCR baixado) | 48 | títulos CAPUT; 11, 21, 25, 39–41 por trigramas |
| Ruperto (CC 10873) | 17 | cada cap. dele no cap. que mais cita (alguns à mão) |
| Ricardo de São Vítor (CC 11553) | 1, 40–43, 45, 48 | prólogo no 1; templo pelo argumento |
| Patério (8106) | 23 | nota de rodapé; curtos, vários sem medida |
| Isidoro (De fide, Prooemia, Allegoriae, De ortu) | 11 + cap. 1 | citações curtas |
| Lápide (Vivès XII), Knabenbauer (1890) | 48 cada | OCR; miolo 48/48 |
| Sánchez (1619) | 48 | OCR; títulos «In caput», o resto por trigramas; 35 sem medida |
| Dionísio (Opera omnia t. 9) | 48 | OCR |
| Glosa com Lira (1603, t. IV) | 48 | OCR ruim |
| Maldonado (1611) | 47 (falta 45) | OCR; 12–17 com páginas fora de ordem, blocos pelos títulos de página (aproximado); 15 e 25 sem medida |

Borda Vg 20,45-49 = nosso 21,1-5: nas obras do Corpus Corporum (Jerônimo) o trecho vai também no 21, do lema ao fim do 20; nas obras em OCR **não foi duplicado** (está no arquivo do 20).
Auditoria: `auditoria-lat.md`. Pistas e ausentes: `base/_pistas-lat.md`, `_ausentes-lat.md`.

#### Não cortado
- **Glosa ordinária**: a PL 114 não traz Ezequiel (só remete a Jerônimo e Gregório); fica a da edição de 1603 (com Lira).
- **Hugo de São Caro, t. V**: não achado em OCR utilizável. Testados 9 itens do archive.org (são os tomos I, III, VI, VII, índice e o t. IV; `bub_gb_1y68jJdFRt4C` e `bub_gb_xXJxILOIgIIC` não deram texto: OCR em letras gregas / não baixou). O t. IV de Isaías não traz Ezequiel.
- **Prado e Villalpando**: só pista (enorme), não procurado.
- Maldonado 45: título não localizado.

#### Aproximado ou não conferido
- Miolo não lido; OCR sem correção. Medida por trigramas da Vulgata, não título a título; há folga nas bordas.

#### Daniel (não cortado)
- Ruperto `cc_10873.txt`: linha 74097 em diante.
- Patério `cc_8106.txt`: livro VI, linhas 25198–25655.
- Sánchez `ezequiel/sanchez_ez_djvu.txt`: ~115600 ao fim.
- Maldonado `jeremias/maldonado_bub_gb_8j4zAlz1BPIC_djvu.txt`: ~38100 ao fim.
- Dionísio: t. 10 (`ezequiel/dionisio_opera10_djvu.txt`), linhas 482–20767.
- Glosa/Lira `2macabeus/glossa_1603_04_djvu.txt`: ~214700 em diante.
- Lápide: Vivès t. XIII (archive.org `commentariainscr13lapi`), não baixado. Knabenbauer: tomo de 1891 (`commentariusind01knabgoog`), não baixado. Jerônimo *In Danielem*: no cache (`cc_21346.txt`).

#### Contagem por capítulo (arquivos do grupo)
- 15: 1
- 12: 40
- 11: 2–4, 9, 41, 43, 44, 47
- 10: 5, 8, 16, 20, 22, 36, 42
- 9: 6, 7, 10, 11, 13, 14, 17, 21, 23, 26, 28, 32, 34, 37, 38, 48
- 8: 12, 15, 18, 19, 24, 25, 27, 29–31, 33, 35, 39, 45, 46


---

## Relatório do grupo gregos (gregos e orientais)

### Ezequiel: pré-pesquisa, grupo gregos (gregos e orientais), 2026-12-28

Scripts em `pesquisa/ferramentas/base/`: `ez-gregos-{comum,corridos,fragmentos,citacoes,alusoes,pistas}.py` e `ez-ori-{homilias,selecta,efrem,siriaco}.py`.
Cabeçalhos com `Oriental: sim`. 313 arquivos de texto nos 48 capítulos.

#### Textos cortados
- Teodoreto, *In Ezechielem* (PG 81, 807–1256): 48 caps.
- Efrém, *In Ezechielem* (Assemani II, latim do OCR): 36 caps.
- Orígenes: 14 homilias no latim de Jerônimo (caps. 1, 13–17, 28, 44), fragmentos gregos delas (1, 13, 14, 16, 17, 44), *Selecta* (PG 13, OCR): 22 caps.
- São Cirilo, fragmentos (PG 70): caps. 1, 7, 14, 17, 20, 34.
- Cap. 1: *Significatio in Ezechielem* (atribuída a Gregório de Nazianzo), Pseudo-Macário hom. 1, sinopse pseudo-Crisóstomo.
- Afraates (siríaco): 18 caps.
- Passagens (`<autor>-passagens.md`): 155 arquivos, 26 autores, 38 caps.; teto de 8.
- Alusões por frase (`<autor>-alusoes.md`): 11 arquivos em 3, 9, 33, 36, 37, 44.

#### Só pista / não vai ao site
- Dionísio bar Salibi, Isho`dad, Teodoro bar Koni, Narsai (todos os caps., `_pistas-ori-siriaco.md`).
- Evágrio e autor não identificado: só em `_pistas-gregos-citacoes.md`.
- Policrônio, catena (Villalpando), Tiago de Sarug (memrá do carro), Narek, Hinos de Nísibis: pista no cap. 1 (e 37).

#### O que falhou ou ficou de fora
- Pseudo-Atanásio, sinopse: o texto do cache não traz o resumo de Ezequiel.
- Tiago de Sarug, carro de Ezequiel: não está no corpus siríaco do cache.
- Gregório de Nissa sobre a visão do carro: nada próprio no cache.
- Ireneu: nenhuma passagem grega achada pela varredura (o texto dele é sobretudo latino: conferir com o grupo mod).
- Passagens sem arquivo de citação longa nos caps. 6, 7, 25, 30, 35, 39, 40, 41, 42, 45. Sem alusões à narrativa.
- Nenhuma ausência declarada (`_ausentes`).

#### Aproximado / não conferido
- Teodoreto: cabeçalhos ΚΕΦΑΛ.; 16, 26, 30, 36 corrigidos (numeral estragado). Os caps. 40–42 são uma paráfrase só: 41 e 42 cortados à mão, curtos.
- Efrém: APROXIMADO; cortes à mão no OCR (17, 18, 22, 24, 25, 28, 33, 38, 40, 43–47). Sem corte próprio em 2, 6, 8, 11, 26–27, 35–36, 39, 41–42, 48 (não conferido na imagem). Medida fraca em 18, 22, 25, 33, 38, 40, 43–45.
- *Selecta*: OCR; sem cabeçalho próprio em 12, 20–21, 23–27 (ficam no anterior); sem medida em 11 e 22; do 31 ao 48 não há cabeçalho depois do 30: o arquivo do 30 pode trazer fragmentos de capítulos seguintes (não conferido).
- Homilias de Orígenes: capítulo pelo lema, conferido por `C.cap_vg`.
- Passagens e alusões: versículo, contexto, autoria e colunas não conferidos; só uma amostra pequena foi olhada.
- Colunas da PG aproximadas ou «a conferir»; a da *Significatio* (PG 36) é de memória.
- Afraates: capítulo e versículo pela leitura do siríaco, não medidos.

#### Daniel (não cortado)
- Teodoreto: `cache/tobias/teodoreto-Interpretatio-in-Danielem.pdf.txt` (arquivo próprio).
- Efrém: `cache/jo/efrem2_djvu.txt`, da linha ~51006 em diante.
- Outros gregos no cache: `cache/esdras/{cir,euseb}-Fragmenta-in-Danielem.pdf.txt`, `cache/esdras/crisx-Interpretatio-in-Danielem-prophetam.pdf.txt`.
- Sinopse pseudo-Crisóstomo: `cache/sabedoria/crys-synopsis.pdf.txt`, logo depois da seção de Ezequiel.
- Jerônimo, Lápide, Maldonado, Knabenbauer: são do grupo latino.

#### Arquivos deste grupo por capítulo
1: 15 · 2: 4 · 3: 15 · 4: 7 · 5: 7 · 6: 2 · 7: 4 · 8: 6 · 9: 11 · 10: 5 · 11: 5 · 12: 4 · 13: 8 · 14: 9 · 15: 6 · 16: 15 · 17: 12 · 18: 14 · 19: 4 · 20: 11 · 21: 5 · 22: 10 · 23: 5 · 24: 4 · 25: 2 · 26: 2 · 27: 2 · 28: 12 · 29: 7 · 30: 3 · 31: 3 · 32: 4 · 33: 14 · 34: 13 · 35: 1 · 36: 11 · 37: 13 · 38: 4 · 39: 1 · 40: 2 · 41: 1 · 42: 1 · 43: 4 · 44: 10 · 45: 2 · 46: 4 · 47: 3 · 48: 6


---

## Relatório do grupo mod (passagens latinas, modernos, Magistério e liturgia)

### Ezequiel, pré-pesquisa: grupo mod (2026-12-28)

#### Cortado (`pesquisa/ezequiel/<ccc>/base/`; scripts `pesquisa/ferramentas/base/ez-mod-*.py`)
- Latinos (`ez-mod-latinos.py`, Corpus Corporum em cache, sem os comentários do grupo lat). Teto 8 por arquivo; sigla, frase célebre da Vulgata ou 5 palavras.
- Inteiros: Agostinho, Sermões 46 (Ez 34,1-16) e 47 (34,17-31) e De gratia et libero arbitrio 14 (36); Tertuliano, De resurrectione 29–32 (37); Ambrósio, De institutione virginis 8–9 (44,2).
- Avulsos (`ez-mod-avulsos.py`): Cipriano (Tau, 9,4; De lapsis, 14), Tertuliano, Adv. Marcionem III, 22 (Tau).
- Tomás (`ez-mod-tomas.py`): pistas por versículo e trechos em 12 caps (Suma, 86 páginas, e páginas em cache).
- Santos (`ez-mod-santos.py`): Sales, João da Cruz, Vianney, Granada, Bossuet, Belarmino, Newman, Afonso (OCR). Afonso, concordâncias do IntraText (`ez-mod-afonso.py`, 150 citações).
- Bríndisi, Mariale (`ez-mod-brindisi.py`, OCR baixado): porta fechada, 44.
- Papas, Catecismo, liturgia, Escrivá (`ez-mod-igreja.py`).

#### Aproximado ou não conferido
- Escolha e corte por máquina, sem leitura; pode haver trecho que só cita (o filtro foi mais folgado que em Jeremias, para não ficar ralo).
- Versículo do rótulo é o mais provável. Colunas da PL do Corpus Corporum; links não abertos.
- Miolo medido só nos cinco inteiros; nas passagens vale a citação ou a frase. Santos e Papas sem medida.
- OCR não corrigido (Sales, Granada, Bossuet, Belarmino, Afonso, Bríndisi).
- Antífona «Vidi aquam» e a data da edição de Bríndisi: de memória, conferir.
- Os trechos do Catecismo dependem das 49 páginas pt em cache; quase tudo em pista.
- Papas: não é varredura completa (75 endereços de audiência deram 404).

#### Falhou ou ficou de fora
- Afonso: 14 de 71 páginas do IntraText não vieram do web.archive (ficam em pista, com link).
- Teresa, Teresinha, Montfort: nada achado no que há em cache.
- Nada de Daniel neste grupo (os comentários são do grupo lat).
- Sem arquivo do grupo mod: capítulos 6, 35, 41, 46 (só pistas).

#### Contagem
arquivos 244 trechos 642 pistas 1323
- afonso: 21 arquivos, 73 trechos
- afonso-ocr: 2 arquivos, 2 trechos
- agostinho: 10 arquivos, 28 trechos
- agostinho-gratia-14: 1 arquivos, 1 trechos
- agostinho-sermo-46: 1 arquivos, 1 trechos
- agostinho-sermo-47: 1 arquivos, 1 trechos
- ambrosio: 4 arquivos, 7 trechos
- ambrosio-institutione-8-9: 1 arquivos, 1 trechos
- bellarmino: 5 arquivos, 13 trechos
- bernardo: 1 arquivos, 1 trechos
- bossuet: 14 arquivos, 27 trechos
- brindisi-mariale: 1 arquivos, 5 trechos
- catecismo-sobre-ezequiel: 1 arquivos, 1 trechos
- cipriano: 2 arquivos, 3 trechos
- escriva-pontos: 6 arquivos, 10 trechos
- granada: 7 arquivos, 19 trechos
- gregorio-magno: 13 arquivos, 22 trechos
- jeronimo: 14 arquivos, 29 trechos
- joao-da-cruz: 3 arquivos, 3 trechos
- liturgia: 21 arquivos, 49 trechos
- liturgia-comuns: 8 arquivos, 29 trechos
- maximo-passagens: 1 arquivos, 1 trechos
- medievais: 37 arquivos, 159 trechos
- newman: 7 arquivos, 16 trechos
- padres: 18 arquivos, 42 trechos
- papas-sobre-ezequiel: 15 arquivos, 44 trechos
- poetas: 1 arquivos, 1 trechos
- sales: 12 arquivos, 28 trechos
- tertuliano: 2 arquivos, 2 trechos
- tertuliano-resurrectione-29-32: 1 arquivos, 1 trechos
- tomas: 12 arquivos, 22 trechos
- vianney: 1 arquivos, 1 trechos

#### Por capítulo (arquivos/trechos/pistas, só o grupo mod)
1: 11/24/67 | 2: 9/26/38 | 3: 12/34/52 | 4: 4/9/18 | 5: 2/5/21 | 6: 0/0/7 | 7: 4/9/17 | 8: 5/7/29 | 9: 7/15/50 | 10: 3/5/15 | 11: 9/24/37 | 12: 3/4/16 | 13: 7/18/34 | 14: 9/21/38 | 15: 1/1/9 | 16: 12/31/55 | 17: 3/8/17 | 18: 17/65/166 | 19: 1/1/6 | 20: 7/20/36 | 21: 2/4/14 | 22: 6/11/20 | 23: 3/11/23 | 24: 2/3/18 | 25: 1/1/7 | 26: 1/1/11 | 27: 1/4/8 | 28: 10/27/45 | 29: 5/6/18 | 30: 2/2/7 | 31: 3/7/13 | 32: 2/2/21 | 33: 16/59/70 | 34: 13/36/61 | 35: 0/0/3 | 36: 16/53/90 | 37: 11/33/41 | 38: 1/1/9 | 39: 1/1/11 | 40: 2/6/15 | 41: 0/0/1 | 42: 2/2/2 | 43: 3/5/18 | 44: 7/18/31 | 45: 1/1/3 | 46: 0/0/7 | 47: 6/20/22 | 48: 1/1/6

