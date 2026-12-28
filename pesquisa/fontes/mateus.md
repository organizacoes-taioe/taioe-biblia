# Mateus: mapa das fontes (pré-pesquisa de 2026-12-28)

Mapa de Mateus (28 capítulos) para a pesquisa de cada capítulo, feito numa conversa manual em paralelo ao trabalho contínuo (branch `base-mateus`), com os relatórios dos três
grupos copiados abaixo (originais e `PEDIDO.md` em `pesquisa/cache/mateus/relatorios/`). É o primeiro Evangelho feito por este método; os módulos dos quatro
(`_mateus_comum.py`, `_marcos_comum.py`, `_lucas_comum.py`, `_joao_comum.py`) vieram no mesmo PR.

- **Onde estão os textos**: `mateus/<ccc>/base/<autor>-<obra>.md`; índice `mateus/<ccc>/BASE.md`. 1458 textos ao todo, 372 orientais (por capítulo: 50, 50, 50, 45, 63, 69, 52, 52, 46, 54, 57, 56, 59, 43, 54, 51, 55, 50, 53, 47, 50, 51, 46, 46, 56, 54, 48, 51).
- **Scripts**: `pesquisa/ferramentas/base/mt-{lat,gregos,ori,mod}-*.py`. Nos módulos dos Evangelhos, `lxx()` e `pontuar()` leem o grego do Novo Testamento (MorphGNT/SBLGNT, em
  `pesquisa/cache/morphgnt/`; baixar com `python3 pesquisa/ferramentas/grego.py --baixar`); o nome `lxx` ficou por herança.
- **Numeração**: a mesma na NV, na Vulgata e no grego (Mt 17,21, 18,11 e 23,14 faltam no texto crítico).
- **Comentários corridos**: latinos, nos 28 capítulos, Hilário, Jerônimo, o pseudo-Beda, Rábano, Pascásio Radberto, Cristiano de Stavelot, a Glosa ordinária, Tomás (a lectura e a
  **Catena aurea**, inteira por capítulo), Glosa com Lira, Hugo de São Caro, Dionísio, Alberto Magno, Maldonado, Lápide, Jansênio e Knabenbauer; Agostinho, *De sermone Domini in monte* (5–7);
  Ruperto (15 capítulos: salta Mt 13–25); Cromácio (3). Gregos: Crisóstomo, as 90 homilias (1–28); Orígenes, tomos X–XVII (Mt 13–22), a *series* latina (22–27) e fragmentos;
  Teofilato (1–28); Eutímio, só a versão latina (1–28); Cirilo de Alexandria, fragmentos (27 capítulos); Efrém em latim (20).
- **Inteiros, por perícope**: Agostinho, sermões 51–94; Leão, Gregório Magno, Crisólogo, Máximo de Turim, Beda, Bernardo, Cesário; sobre o Pai-Nosso, Cipriano, Tertuliano, Ambrósio,
  Teresa (*Caminho* 27–42), Nissa e Cirilo de Jerusalém; Bossuet, *Méditations* (o Sermão da Montanha).
- **Só pista**: o *Opus imperfectum* (ariano), Teodoro de Heracleia, Apolinário, Narsai; o que comenta o paralelo de Lucas ou de Marcos.
- **Não conferido**: miolo não lido, OCR sem correção; Maldonado 7 mede o 8 e Ruperto 28 traz o livro XIII inteiro; a *series* de Orígenes e Eutímio cortados por página; nas passagens,
  muitas só citam; números dos sermões de Máximo e de Beda são a ordem no arquivo, não os da PL; colunas da PL e festas litúrgicas em parte de memória. Sem texto: Antônio de Pádua,
  Boaventura, Máximo (PG 90), a catena de Cramer.
- **Marcos, Lucas e João**: cada relatório diz onde estão, nos mesmos volumes, os comentários aos outros três Evangelhos.

---

## Relatório do grupo lat (latinos)

### Grupo lat, Mateus: relatório (2026-12-28)

24 obras cortadas, 555 arquivos `pesquisa/mateus/<ccc>/base/*.md`. Auditoria: `auditoria-lat.md`.

#### Textos cortados
| Obra | Caps | Script (`pesquisa/ferramentas/base/`) |
|---|---|---|
| Santo Tomás de Aquino (1225–1274), Catena aurea in Matthaeum | 28 | `mt-lat-tomas.py` |
| Santo Tomás de Aquino (1225–1274), Super Evangelium Matthaei lectura | 28 | `mt-lat-tomas.py` |
| São Jerônimo (c. 347–420), Commentariorum in Evangelium Matthaei libri IV | 28 | `mt-lat-curtos.py` |
| São Pascásio Radberto (c. 790–865), Expositio in Matthaeum, libri XII | 28 | `mt-lat-curtos.py` |
| Pseudo-Beda (atribuído a São Beda, † 735), In Matthaei Evangelium expositio | 28 | `mt-lat-curtos.py` |
| São Cromácio de Aquileia († c. 408), Tractatus in Evangelium S. Matthaei | 3 | `mt-lat-curtos.py` |
| Santo Agostinho (354–430), De sermone Domini in monte, libri II | 3 | `mt-lat-curtos.py` |
| Santo Agostinho (354–430), Quaestiones evangeliorum, liber I (sobre Mateus) | 17 | `mt-lat-curtos.py` |
| Santo Agostinho (354–430), Quaestiones XVII in Matthaeum | 6 | `mt-lat-curtos.py` |
| Santo Hilário de Poitiers (c. 310–367), Commentarius in Matthaeum | 28 | `mt-lat-curtos.py` |
| João Maldonado SJ (1533–1583), Commentarii in quatuor Evangelistas: in Matthaeum | 28 | `mt-lat-ocr.py` |
| Cornélio a Lápide (1567–1637), Commentaria in Matthaeum | 28 | `mt-lat-ocr.py` |
| Joseph Knabenbauer SJ (1839–1911), Commentarius in Evangelium secundum Matthaeum, 2 tomos | 28 | `mt-lat-ocr.py` |
| Dionísio Cartuxo (1402–1471), Enarratio in Evangelium secundum Matthaeum | 28 | `mt-lat-ocr.py` |
| Hugo de São Caro (c. 1200–1263), Postilla super Matthaeum | 28 | `mt-lat-ocr.py` |
| Santo Alberto Magno (c. 1200–1280), Enarrationes in Evangelium Matthaei | 28 | `mt-lat-ocr.py` |
| Glosa ordinaria com Nicolau de Lira († 1349), Biblia sacra cum Glossa ordinaria et Postilla, t. V, In Matthaeum | 28 | `mt-lat-ocr.py` |
| Cornélio Jansênio, bispo de Gand (1510–1576), Commentariorum in suam Concordiam ac totam historiam evangelicam partes IV | 28 | `mt-lat-jansenio.py` |
| Rábano Mauro (c. 780–856), Commentariorum in Matthaeum libri VIII | 28 | `mt-lat-medievais.py` |
| Cristiano de Stavelot (Drutmaro, séc. IX), Expositio in Matthaeum Evangelistam | 28 | `mt-lat-medievais.py` |
| Glosa ordinaria (escola de Anselmo de Laon, séc. XII; na PL sob Valafrido Estrabão), Glossa ordinaria, Evangelium secundum Matthaeum | 28 | `mt-lat-medievais.py` |
| Ruperto de Deutz (c. 1075–1129), De gloria et honore Filii hominis super Matthaeum, libri XIII | 15 | `mt-lat-medievais.py` |
| Pedro Comestor († c. 1178), Historia scholastica, Historia evangelica | 17 | `mt-lat-medievais.py` |
| Santo Isidoro de Sevilha (c. 560–636), Allegoriae quaedam Scripturae sacrae (Novo Testamento) | 18 | `mt-lat-medievais.py` |

#### Arquivos por capítulo
1: 20, 2: 21, 3: 20, 4: 19, 5: 21, 6: 22, 7: 19, 8: 22, 9: 20, 10: 20, 11: 21, 12: 22, 13: 21, 14: 19, 15: 20, 16: 19, 17: 20, 18: 19, 19: 19, 20: 19, 21: 19, 22: 19, 23: 18, 24: 19, 25: 18, 26: 21, 27: 19, 28: 18

#### O que é aproximado
- OCR sem correção: Glosa com Lira (a pior), Hugo, Alberto, Dionísio, Lápide, Maldonado, Knabenbauer, Jansênio, Rábano, Cristiano, Glosa PL 114.
- Fronteiras com folga (o arquivo traz o fim do capítulo anterior e o começo do seguinte): obras por OCR. Conferida só a medida do capítulo dominante; as fronteiras não foram lidas.
- Hilário e Cristiano: sem divisão por capítulo de Mateus; corte só por citações.
- Jerônimo, Pascásio: começo pela chamada da nota; pode errar um parágrafo.
- Ruperto: não trata Mt 13–25 (ausente); 26–27 por citações; no 28 entrou o livro XIII inteiro (cita pouco o texto; a medida aponta o 27).
- Maldonado cap. 7: a medida aponta o 8 (a folga e as citações do 8); conferir o começo.
- Comestor e Jansênio são harmonias: cada capítulo deles vai no capítulo de Mateus mais citado; tratam também dos paralelos.
- Knabenbauer: edição de 1922 (a de 1892–93 só tinha o t. I em texto).
- Tomás, lectura: duas reportationes onde se sobrepõem; inserções de Pedro de Scala marcadas (xmt*).
- Cromácio: a PL só traz Mt 3 e 5–6.

#### Problemas registrados pelos scripts
- João Maldonado SJ (1533–1583), Commentarii in quatuor Evangelistas: in Matthaeum: cap 7: dominante medido 8 (66 × 43)
- Ruperto de Deutz (c. 1075–1129), De gloria et honore Filii hominis super Matthaeum, libri XIII: cap 28: dominante medido 27 (30 × 5)

#### Pistas e não feito
- Cromácio CCSL 9A (os demais tractatus): pista nos capítulos.
- Comestor e Isidoro acima do teto: `_pistas-lat.md`.
- Anselmo de Laon, *Enarrationes in Matthaeum* (PL 162; atribuição de memória: conferir): não tentado; a Glosa (PL 114) entrou.
- Opus imperfectum: só pista nos 28 capítulos (autor ariano); lacunas dele não conferidas.

#### Falhas de acesso
- Corpus Corporum fora do ar: usado só o cache.
- Knabenbauer t. II de 1893 (`KnabenbauerMatth2`): só DjVu, sem texto; substituído pela ed. de 1922.
- Cristiano, Rábano: não havia no cache do Corpus Corporum; vieram do OCR da PL no archive.org.

#### Downloads
Em `pesquisa/cache/mateus/`: `*_djvu.txt` (archive.org), `tomas_*.html` (Corpus Thomisticum). `knab_mt1_djvu.txt`, `maldonado_1602_djvu.txt` não usados.

#### Marcos, Lucas e João
Em `pesquisa/cache/mateus/` salvo indicação (linhas aproximadas).

| Coleção | Marcos | Lucas | João |
|---|---|---|---|
| Lápide | `lapide_commentariainscr15lapi_djvu.txt` l. 106348 em diante | não visto (Vivès t. XVI, `commentariainscr16lapi`, archive.org) | idem |
| Maldonado 1611 | `maldonado_1611_djvu.txt` l. 81500 em diante | no t. II da obra (não baixado) | idem |
| Glosa com Lira t. V (1603) | `glossa_1603_05_djvu.txt` l. 68681 | l. 95891 | não localizado |
| Hugo t. VI (1645) | `hugo_t6_djvu.txt` l. 40811 | l. 58360 | l. 122254 |
| Glosa PL 114 | `pl114_djvu.txt` (cache/jeremias) l. 14536 | l. 19984 | l. 29121 |
| Cristiano (PL 106) | — | `pl106_djvu.txt`, depois da l. 117300 | idem (ca. l. 117333) |
| Dionísio | `dionisio_opera11_djvu.txt` l. 36669 | t. 12 (`operaomniainunum12deni`) | t. 12 ou 13: conferir |
| Alberto | `alberto21_djvu.txt` l. 38721 | Borgnet t. 22–23 (de memória: conferir) | t. 24 (de memória: conferir) |
| Knabenbauer | `commentariusinq01knabgoog` | `knabenbauer-commentarius-in-quatuor-s-evangelia-domini-n-iesu-christi` | `commentariusinq00knabgoog` |
| Jansênio | a mesma Concordia (`jansenio_1582_djvu.txt`) | idem | idem |
| Tomás, Catena (corpusthomisticum) | `cmc00a.html`… | `clc00.html`… | `cjo00.html`… |
| Tomás, lectura | — | — | `cih00.html`–`cih20.html` |
| Corpus Corporum (cache) | Beda 8471 | Beda 8470; Ambrósio 6965 | Agostinho 7323; Beda 8469 |


---

## Relatório do grupo gregos (gregos e orientais)

### Pré-pesquisa de Mateus: grupo gregos e orientais (2026-12-28)

Scripts: `pesquisa/ferramentas/base/mt-gregos-*.py` e `mt-ori-*.py`. Saída em `pesquisa/mateus/<ccc>/base/`. Sem commit.
372 arquivos, cerca de 12 MB, nos 28 capítulos.

#### Textos cortados
| Obra | Caps | Observação |
|---|---|---|
| Crisóstomo, 90 homilias (`crisostomo-homiliae-in-matthaeum`) | 1–28 | por perícope; 90/90; miolo medido em todos |
| Orígenes, Commentarium X–XVII, grego | 13–22 | 244 seções, 10.1 a 17.36; miolo medido |
| Orígenes, Commentariorum series, latim (GCS 38, OCR) | 22–27 | corte por página (título corrente): as bordas transbordam; aproximado |
| Orígenes, fragmentos (GCS 41.1, OCR grego) | 1–28 | 513 entradas; aparato tirado por script; medida fraca ou nula em 3, 9, 14, 16, 17, 19, 20, 22, 24 |
| Orígenes, Scholia (PG 17) | 1, 7–8, 11–13, 18, 21, 24–25, 27–28 | pelos cabeçalhos ΚΕΦ. |
| Orígenes, De oratione 18–30 | 6 | |
| Teofilato (ed. Humphrey 1854, só o grego, OCR) | 1–28 | miolo medido em todos |
| Eutímio Zigabeno (Matthaei 1792), **só o latim de Henten** | 1–28 | o grego saiu ilegível no OCR; corte por página, aproximado; sem medida |
| Cirilo de Alexandria, fragmentos | 1–19, 21–28 | pelas referências «Mt c, v» |
| Damasceno, Fragmenta in Matthaeum | 3, 11, 17, 26–28 | |
| Gregório de Nissa, De beatitudinibus e De oratione dominica | 5, 6 | inteiras |
| Cirilo de Jerusalém, Mistagógica 5,11–18 | 6 | |
| Efrém, Diatessaron (latim de Mösinger, OCR) | 20 caps | **amostra** por script, não exaustiva; faltam 1, 3, 4, 14, 18, 19, 24, 27 |
| Tiago de Sarug, memrás (siríaco) | 2, 3, 6, 15, 16, 19, 20, 21, 26 | inteiras; atribuídas pelo título |
| Afraates, passagens (siríaco) | 12 caps | por frases da Peshitta; não conferido um a um |
| Didaqué | 5, 6, 28 | caps. 1, 8, 7 |
| Passagens: Atanásio, Basílio, Clemente, Damasceno, Epifânio, Ireneu, Justino, Nazianzeno, Nisseno | vários | teto de 8; achadas pelo grego (≥5 sequências, acima de Lc e Mc); muitas só citam |

#### Pistas, ausentes, o que falhou
- Catena de Cramer: baixada, OCR grego ilegível. Não cortada.
- Máximo, Expositio orationis dominicae (PG 90): o khazarzar só tem o PG 91. Não cortada.
- Eutímio em grego (PG 129): não achado legível. Conferir lá as citações.
- Inácio: não há texto das cartas no cache; não varrido. Justino: varrido o que há (Diálogo com Trifão e obras atribuídas); as Apologias não estão no cache.
- Narek: não há texto no cache; não varrido.
- Narsai (4, 13, 15, 20, 25), Teodoro de Heracleia, Apolinário, Opus imperfectum: só pista.
- Pedro de Laodiceia e as sinopses: não cortados. Basílio não tem homilias em série sobre Mateus.
- Clemente, Quis dives salvetur: comenta o texto de Marcos; pista para Marcos.
- Evágrio, Teodoro de Mopsuéstia e sírios fora da comunhão além de Narsai: não varridos.
- Sem ausentes declarados.

#### Arquivos por capítulo (só os deste grupo)
1:13 2:11 3:13 4:9 5:17 6:18 7:14 8:10 9:8 10:15 11:15 12:14 13:16 14:7 15:15 16:13 17:14 18:13 19:14 20:9 21:16 22:14 23:13 24:13 25:16 26:14 27:13 28:15

#### Fontes baixadas (em `pesquisa/cache/mateus/`)
`kh/orig-*` (khazarzar), `gcs38.txt`, `gcs41.txt`, `theophylact-humphrey.txt`, `commentariusinqu01euth.txt`, `commentariusinqu02euth.txt`, `efrem-moesinger.txt`, `cramer1.txt`; sem uso: `euthym-canggoog.txt`, `euthym2.txt`.

#### Marcos, Lucas e João
Caminhos a partir de `pesquisa/cache/`.
- Crisóstomo, In Joannem (88 homilias): `esdras/crisx-In-Joannem.pdf.txt`. Mesmo cabeçalho «ΟΜΙΛΙΑ»; o `mt-gregos-crisostomo.py` serve de modelo.
- Orígenes: `esdras/orig-Commentarii-in-evangelium-Joannis.pdf.txt` e `esdras/orig-Homiliae-in-Lucam.pdf.txt`. No khazarzar (pasta `Origenes_PG 11-17`): `Fragmenta in Lucam.pdf` e `Fragmenta in evangelium Joannis.pdf`.
- Cirilo de Alexandria: `tobias/cir-Commentarii-in-Lucam_.pdf.txt`; o de João está no cache como `Commentarii_in_Joannem.pdf.txt`.
- Eutímio: `mateus/commentariusinqu02euth.txt` (Matthaei t. 2: Marcos com certeza; Lucas e João não conferidos). O grego também sai ilegível.
- Teofilato: a edição Humphrey é só de Mateus; para os outros, PG 123 (não baixado).
- Cramer: `mateus/cramer1.txt` (t. I, Mt e Mc; OCR ilegível); o t. II (Lc e Jo) é `catenaegraecorum02cramuoft` no archive.org.
- Efrém: `mateus/efrem-moesinger.txt`, 15 711 linhas; cobre os quatro.
- Tiago de Sarug (`2samuel/orientais/sc/data/tei/`): 346–348 (batismo), 349 (Pai-Nosso, também Lc 11), 351 (filho pródigo), 352 (fariseu e publicano), 354 (Zaqueu), 355 (Lázaro). Narsai (só pista): 54, 75. Peshitta de Mateus: `100.xml`.


---

## Relatório do grupo mod (sermões e passagens latinas, modernos, Magistério e liturgia)

### Mateus, pré-pesquisa: grupo mod (2026-12-28)

532 arquivos `base/` nos 28 capítulos (5,5 MB), mais 186 arquivos `_pistas-mod-*.md` (≈3.800 linhas).

#### Cortado (scripts `pesquisa/ferramentas/base/mt-mod-*.py`)
- `sermoes`: inteiros, por perícope. Agostinho 51–94 (44, 19 caps), Crisólogo (52, 13), Leão (31, 6), Beda (21, 16), Máximo (16, 11), Gregório (11, 9), Bernardo (5, 3), Cesário (1).
  Cipriano, *De dominica oratione*; Tertuliano, *De oratione* 1–9; Ambrósio, *De sacramentis* V, 4 (cap. 6).
- `inteiros`: Teresa, *Caminho* 27–42 (cap. 6); Bossuet, *Méditations*, o Sermão da Montanha (caps. 5–7); pistas do *De consensu* (100 lugares).
- `latinos`: passagens avulsas dos Padres, teto 6 por autor e capítulo.
- `tomas`: Suma I-II q. 69 e q. 108 a. 3, II-II q. 83 a. 9, III q. 36, 39, 41, 45 (inteiros); trechos em 27 caps.; pistas por versículo.
- `santos`: Sales, Bossuet, Belarmino, Newman, Granada, João da Cruz, Montfort, Afonso (OCR), Vianney; teto 6.
- `igreja`: Papas (citação curta), Catecismo, liturgia, comuns, Escrivá (teto 8 por cap.).

#### Arquivos por capítulo
1: 17 · 2: 18 · 3: 17 · 4: 17 · 5: 25 · 6: 29 · 7: 19 · 8: 20 · 9: 18 · 10: 19 · 11: 21 · 12: 20 · 13: 22 · 14: 17 · 15: 19 · 16: 19 · 17: 21 · 18: 18 · 19: 20 · 20: 19 · 21: 15 · 22: 18 · 23: 15 · 24: 14 · 25: 22 · 26: 19 · 27: 16 · 28: 18

#### Falhou ou ficou de fora (só pista ou nada)
- Antônio de Pádua, Boaventura: sem texto no cache. Lourenço de Bríndisi: no cache só o *Mariale*, não cortado.
- Teresinha: nenhuma citação de Mateus achada pela sigla. Teresa: só o *Caminho* 27–42.
- Bossuet, *Méditations*, «Dernière semaine» (Mt 21–25): baixado, não cortado (pista). A Ceia não foi cortada (é sobretudo João).
- Santo Afonso: a concordância do IntraText não foi tentada para Mateus; só Novena e *Glorie* em OCR.
- Passagens de autores medievais (fora Bernardo): não recolhidas.
- Bento XVI e João Paulo II: só documentos já em cache e *Veritatis splendor*; não é varredura do magistério.
- Opera pseudo-agostinianas e pseudo-máximas: sem varredura própria.

#### Aproximado ou não conferido
- Corte e escolha por máquina; miolo não lido. Passagens podem só citar. OCR não corrigido.
- Sermões: perícope pelo título ou lema. Conferidos por amostra; a medida pela Vulgata é baixa em vários sermões de Leão (Epifania, Paixão) que citam pouco.
- Leão, Paixão (52–70): capítulo 26 ou 27 por medida automática.
- Máximo e Beda: número = ordem no arquivo, não o da PL; há peças espúrias (PL 57, PL 94).
- Colunas e volumes da PL dos cabeçalhos: de memória onde o arquivo não traz (conferir). Bernardo «In verba Evangelii»: atribuição a Godofredo de memória.
- Festas na liturgia: acrescentadas de memória (marcado no arquivo).
- Links do Corpus Corporum não abertos (fora do ar).

#### Marcos, Lucas e João (para as próximas pré-pesquisas; arquivos em `pesquisa/cache/`)
- Agostinho, Sermões `1cronicas/cc_7334.txt`: Marcos 95–97 (da linha 31947), Lucas 98–116 (da 32568), João 117–147 (da 36697 até 44516).
- Gregório, *Hom. in Evang.* `cc_8053.txt`: Lucas 1, 2, 8, 13, 15, 17, 20, 23, 31–37, 39, 40; João 7, 14, 18, 22, 24, 26–28, 30; Marcos 21, 29.
- Crisólogo `cc_7597.txt`: Lucas 1–6, 22–26, 39, 66, 86–95, 103–106, 121–126; Marcos 17, 32–36, 49, 51–52, 100, 170.
- Beda, homilias `1macabeus/cc_8509.txt`: o primeiro Evangelho do lema indica a perícope (muitas de Lucas, Marcos e João).
- Máximo `cc_7652.txt` / `cc_7653.txt`: peças de Lucas e João misturadas (ex.: Zaqueu, Samaritana).
- Comentários no cache: Ambrósio *In Lucam* `cc_6965`; Beda `cc_8469` (João), `cc_8470` (Lucas), `cc_8471` (Marcos); Agostinho `cc_7323` (João) e `cc_7324` (*Quaest. evang.*, livro II é Lucas).
- Teresa/Bossuet: `mateus/bossuet_meditations_djvu.txt`, a Ceia (João 13–17) na parte final.

