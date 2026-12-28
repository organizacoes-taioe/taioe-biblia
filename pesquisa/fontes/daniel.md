# Daniel: mapa das fontes (pré-pesquisa de 2026-12-28)

Mapa de Daniel (14 capítulos) para a pesquisa de cada capítulo, feito numa conversa manual em paralelo ao trabalho contínuo (branch `base-daniel`), com os relatórios
dos três grupos copiados abaixo (originais e `PEDIDO.md` em `pesquisa/cache/daniel/relatorios/`).

- **Onde estão os textos**: `daniel/<ccc>/base/<autor>-<obra>.md`; índice `daniel/<ccc>/BASE.md`. 512 textos ao todo, 175 orientais (por capítulo: 33, 47, 46, 38, 27, 29, 56, 26, 46, 32, 22, 48, 42, 20).
- **Scripts**: `pesquisa/ferramentas/base/dn-{lat,gregos,ori,mod}-*.py`; módulo `_daniel_comum.py` (NV; o grego é o de **Teodocião**, `DanTh`, com Susana como cap. 13 e Bel como cap. 14;
  `cap_vg` mede pela Nova Vulgata, porque a Vulgata antiga de Daniel não está no site de costume).
- **Numeração**: nossa = NV = Vulgata. O cap. 3 tem 100 versículos: 3,24-90 (a oração de Azarias e o cântico dos três jovens) só existem em grego; nosso 3,91-97 = hebraico 3,24-30;
  nosso 3,98-100 = hebraico 3,31-33 = Teodocião 4,1-3; hebraico 6,1 = nosso 5,31. O 13 é Susana (em Teodocião, antes do cap. 1) e o 14, Bel e o dragão.
- **Comentários corridos**: latinos, nos 14 capítulos, Jerônimo, Pedro Comestor, Alberto Magno, Glosa com Lira, Dionísio, Lápide, Sánchez, Maldonado e Knabenbauer; Pereira (1–13);
  Ruperto (1–7 e 9); Ricardo de São Vítor (2, 4, 7). O «Tomás» *In Danielem* é de Johannes Michaelis (autoria incerta: **fora do site**, como em 2 Mc). Gregos: Hipólito, *Comentário a Daniel*
  (1–13; grego incompleto, com as páginas inteiras ao lado) e *De Antichristo* (no 7); Teodoreto e Efrém (1–12); Crisóstomo atribuído (1–12 e 14); Afraates, Dem. 5 (7 e 8).
- **Inteiros**: Agostinho, *De civ. Dei* XX, 23 e XVIII, 34, e o sermão 343 (Susana); Newman, as quatro preleções sobre o Anticristo.
- **Não conferido**: miolo não lido, OCR sem correção; Hipólito cortado por página (as pontas trazem o vizinho); passagens sem amostra de versículo e autoria; Santo Afonso em parte não baixou;
  a indicação das Laudes com Dn 3 é de memória. Sem trecho: Teresa, João da Cruz, Teresinha, Montfort; Romano, o Melodista não foi procurado.
- **Os Doze**: os relatórios dizem onde estão os Profetas Menores em cada volume (seção «Os Doze»).

---

## Relatório do grupo lat (latinos)

### Relatório do grupo lat (Daniel, 2026-12-28)

#### Cortado (`pesquisa/ferramentas/base/dn-lat-*.py`; arquivos em `daniel/<ccc>/base/`): 176 arquivos
| Obra | Caps | Fonte e corte |
|---|---|---|
| Jerônimo (CC 21346), com Susana e Bel | 14 | chamadas das notas «(Cap. N)»; prólogo no 1 |
| Ruperto (CC 10873), caps. 1–17 dele | 1–7, 9 | à mão pela citação |
| Ricardo de São Vítor, *De eruditione* (CC 11535) | 2, 4, 7 | um livro por sonho; sentido moral |
| Pedro Comestor (CC 11575) | 14 | capítulos dele reordenados à mão; 16–20 (volta do exílio) fora |
| Pseudo-Tomás / Johannes Michaelis (xda.html) | 14 | títulos «Caput»; nota «atribuído» |
| Alberto Magno (Borgnet t. 18) | 14 | OCR; títulos de página |
| Lápide (Vivès XIII), Sánchez (1619), Knabenbauer (1891) | 14 cada | OCR |
| Maldonado (1611) | 14 | OCR; 2 e 13 acertados pelo lema |
| Dionísio (Opera omnia t. 10) | 14 | OCR |
| Glosa com Lira (1603, t. IV) | 14 | OCR ruim |
| Pereira (1588) | 1–13 | OCR; 1–12 só por trigramas (sem títulos: fronteiras as mais aproximadas); Susana pelo lema |
| Patério (8106, livro VI) | 4 | nota de rodapé |
| Isidoro (De fide, Prooemia, Allegoriae) | vários | citações curtas; De ortu sem entrada localizada |

Auditoria (`auditoria-lat.md`): dominante certo em tudo, salvo Comestor 11 (44×38, texto curto). Pistas e ausentes: `base/_ausentes-lat.md`.

#### Não há ou não abriu
- **Glosa ordinária**: a PL 114 só remete a Jerônimo; fica a da edição de 1603.
- **Rábano**: não há comentário a Daniel no cache.
- **Hugo de São Caro, t. V**: sem OCR utilizável (tentado hoje no grupo de Ezequiel, 9 itens do archive.org); não se tentou de novo.
- Pereira 14: nada achado no OCR.

#### Aproximado ou não conferido
- Miolo não lido; OCR sem correção. Medida por trigramas da **Nova Vulgata**; bordas com folga.

#### Os Doze (não cortados)
- Jerônimo: *Commentaria in XII Prophetas*, `cc_7216.txt` (CC, «Libri XII Prophetarum»; conferir o título).
- Lápide `daniel/lapide_commentariainscr13lapi_djvu.txt`: Oseias da linha 40960 em diante.
- Dionísio `ezequiel/dionisio_opera10_djvu.txt`: depois da linha 20767.
- Glosa/Lira `2macabeus/glossa_1603_04_djvu.txt`: ~244600 em diante.
- Patério `cc_8106.txt`: da linha 25656.
- Ruperto `cc_10873.txt`: «In Danielem» caps. 19–28 dele já tratam de Ageu e Zacarias (linhas ~75500–76220).
- Sánchez, Maldonado: o volume de Daniel termina sem os Doze (obras à parte, não procuradas).
- Knabenbauer: 2 tomos de 1886 no archive.org (`commentariusinpr0001jose` e `knabenbauer-commentarius-in-prophetas-minores-v-2`), não baixados.
- Alberto: Profetas Menores no t. 19 da Borgnet (de memória: conferir).


---

## Relatório do grupo gregos (gregos e orientais)

### Daniel: pré-pesquisa, grupo gregos (gregos e orientais), 2026-12-28

Scripts em `pesquisa/ferramentas/base/`: `dn-gregos-{comum,hipolito,corridos,fragmentos,citacoes}.py` e `dn-ori-{efrem,siriaco}.py`.
175 arquivos de texto nos 14 capítulos.

#### Textos cortados
- Hipólito, *Comentário a Daniel* (GCS 1, OCR do archive.org): caps. 1–13. Dois arquivos por capítulo: `hipolito-in-danielem.md` (linhas gregas) e `-integral.md` (páginas inteiras: grego, alemão do eslavo, aparato). Livro I = Dn 1 + Susana, igual nos caps. 1 e 13.
- Hipólito, *De Christo et Antichristo*: obra inteira no cap. 7; §§ sobre a estátua e os animais também no 2.
- Teodoreto (PG 81): caps. 1–12. Crisóstomo (atribuído, PG 56): caps. 1–12 e 14.
- Efrém (Assemani II, latim do OCR): caps. 1–12.
- Fragmentos: Cirilo (7), Eusébio (3, 7, 9) e *Demonstratio* VIII,2 (9); Júlio Africano (13); Orígenes, carta a Africano (13, 14); Cirilo de Jerusalém, cat. 15 (7); sinopses (1).
- Afraates: caps. 2, 4, 6, 7, 8, 9 (a Demonstração 5 inteira no 7 e no 8).
- Passagens: 93 arquivos, 24 autores, os 14 caps.; teto de 12.

#### Só pista
- Dionísio bar Salibi, Isho`dad, Teodoro bar Koni, Narsai (todos os caps.); Evágrio e autor não identificado.
- Policrônio, catena de Amônio, Júlio Africano sobre as semanas, Tiago de Sarug, Narek, *Visio Danielis* (ps.-Crisóstomo).

#### O que falhou ou ficou de fora
- Romano, o Melodista: não há texto no cache; não procurado fora (nem pista por capítulo).
- Ireneu: nenhuma passagem grega achada (o texto dele é sobretudo latino: conferir no grupo mod).
- Hipólito no khazarzar: a pasta não tem PDF; a edição nova (GCS NF 7, SC 14) não foi procurada.
- Efrém não comenta Susana nem Bel (não conferido na imagem).
- Nenhuma ausência declarada (`_ausentes`).

#### Aproximado / não conferido
- Hipólito: corte por página (as pontas trazem o vizinho); grego incompleto em Bonwetsch 1897; OCR com erros. O começo do cap. 3 e do 4 (3,98-100 = Teodocião 4,1-3) pode estar no arquivo anterior. Medida pelo grego com o capítulo certo em 2–13; o 1 não se mede.
- *De Antichristo*: limites dos §§ no cap. 2 pelos cabeçalhos de página.
- Efrém: fronteiras à mão em 6, 8, 9, 12.
- Crisóstomo 11 é muito curto e mede mais o 10.
- Cirilo de Jerusalém: as pontas podem trazer o fim da cat. 14.
- Passagens: versículo, contexto, autoria e colunas não conferidos.
- Colunas e páginas «a conferir» nos cabeçalhos.

#### Os Doze (não cortados)
- Teodoreto: `cache/tobias/teodoreto-Interpretatio-in-xii-prophetas-minores.pdf.txt`.
- Cirilo de Alexandria: `cache/esdras/cir-Commentarius-in-xii-prophetas-minores.pdf.txt`.
- Efrém: `cache/jo/efrem2_djvu.txt`, logo depois de Daniel: Oseias ~56912, Joel ~60124, Amós ~61411, Abdias ~64191, Miqueias ~64582, Zacarias ~67292, Malaquias ~72436 (Jonas, Naum, Habacuc, Sofonias e Ageu: não localizados pelo título no OCR).
- Sinopse pseudo-Crisóstomo: `cache/sabedoria/crys-synopsis.pdf.txt`, a partir da linha ~2940.

#### Arquivos deste grupo por capítulo
1: 10 · 2: 16 · 3: 14 · 4: 13 · 5: 7 · 6: 9 · 7: 23 · 8: 10 · 9: 15 · 10: 10 · 11: 8 · 12: 21 · 13: 16 · 14: 3


---

## Relatório do grupo mod (passagens latinas, modernos, Magistério e liturgia)

### Daniel, pré-pesquisa: grupo mod (2026-12-28)

Total: 161 arquivos, 505 trechos, 730 pistas, nos 14 capítulos.

#### Cortado (`pesquisa/daniel/<ccc>/base/`)
- Latinos (`dn-mod-latinos.py`, Corpus Corporum em cache): por sigla, frase da Vulgata e texto do livro. Teto 12.
- Inteiros: Agostinho, De civ. Dei XX, 23 (007) e XVIII, 34 (002); sermão 343 sobre Susana (013); sermões supostos sobre os três jovens (003) e sobre Susana (013).
- Tomás (`dn-mod-tomas.py`): Suma e páginas em cache; o pseudo-Tomás In Danielem é do grupo lat.
- Santos (`dn-mod-santos.py`): Sales, Vianney, Granada, Bossuet, Belarmino; Newman (inclui as quatro preleções sobre o Anticristo inteiras, `007/base/newman-antichrist.md`).
- Afonso, concordância «dan» do IntraText (`dn-mod-afonso.py`).
- Papas, Catecismo, liturgia, Escrivá (`dn-mod-igreja.py`). `dn-mod-conferir.py`: 420 trechos, nenhum saiu.

#### Aproximado ou não conferido
- Escolha e corte por máquina, sem leitura; há mais folga que em Jeremias (frase célebre explicada basta): pode haver trecho que só cita.
- A medida usa a Nova Vulgata (a Vulgata antiga não está em cache). Colunas do Corpus Corporum; links não abertos.
- Sermões inteiros: achados pelo título; fronteiras não conferidas uma a uma. «Incertus» guarda a atribuição da PL.
- OCR não corrigido (Granada, Sales, Belarmino, Bossuet).
- Laudes com Dn 3 (indicação à mão): de memória: conferir.
- Papas: não é varredura completa; João Paulo II 1987–1990 e 2001–2003 em cache; Bento XVI quase nada.

#### O que falhou ou ficou de fora
- Santo Afonso: web.archive recusando conexão; 23 das 34 páginas não baixaram (26 citações em pista) e a concordância «daniele» não veio. Repetir `dn-mod-afonso.py --gravar` e `dn-mod-conferir.py` (baixar antes `3/EB.HTM` como `c_daniele.htm`).
- Sem trecho: Teresa, João da Cruz, Teresinha, Montfort; latinos sem Boaventura, Máximo de Turim e poetas. Nenhum sermão sobre Daniel na cova achado pelo título.
- Lourenço de Bríndisi não visto; Bossuet, *Discours sur l'histoire universelle*, não baixado.

#### Por autor (arquivos, trechos)
- afonso-passagens-sobre-daniel: 6, 12
- agostinho-civ-xviii-34: 1, 1
- agostinho-civ-xx-23: 1, 1
- agostinho-passagens-sobre-daniel: 9, 37
- ambrosio-passagens-sobre-daniel: 5, 6
- bellarmino-passagens-sobre-daniel: 10, 19
- bernardo-passagens-sobre-daniel: 5, 6
- bossuet-passagens-sobre-daniel: 3, 4
- catecismo-sobre-daniel: 1, 1
- cipriano-passagens-sobre-daniel: 5, 8
- escriva-pontos-que-citam-daniel: 6, 9
- granada-passagens-sobre-daniel: 7, 20
- gregorio-magno-passagens-sobre-daniel: 9, 17
- jeronimo-passagens-sobre-daniel: 12, 36
- liturgia: 10, 33
- liturgia-comuns: 3, 8
- medievais-passagens-sobre-daniel: 14, 141
- newman-antichrist: 1, 1
- newman-passagens-sobre-daniel: 7, 30
- padres-passagens-sobre-daniel: 12, 54
- papas-sobre-daniel: 9, 24
- sales-passagens-sobre-daniel: 6, 12
- sermao-7338-1: 1, 1
- sermao-7338-2: 1, 1
- sermao-7340-3: 1, 1
- sermao-7342-1: 1, 1
- tertuliano-passagens-sobre-daniel: 5, 6
- tomas-passagens-sobre-daniel: 9, 14
- vianney-passagens-sobre-daniel: 1, 1

#### Por capítulo (só o grupo mod)
| Dn | arquivos | trechos | pistas |
|---|---|---|---|
| 1 | 8 | 12 | 23 |
| 2 | 17 | 59 | 61 |
| 3 | 19 | 72 | 99 |
| 4 | 11 | 27 | 55 |
| 5 | 8 | 16 | 24 |
| 6 | 8 | 20 | 32 |
| 7 | 18 | 69 | 93 |
| 8 | 4 | 11 | 20 |
| 9 | 18 | 82 | 80 |
| 10 | 10 | 31 | 53 |
| 11 | 3 | 11 | 21 |
| 12 | 15 | 43 | 60 |
| 13 | 15 | 38 | 82 |
| 14 | 7 | 14 | 27 |

