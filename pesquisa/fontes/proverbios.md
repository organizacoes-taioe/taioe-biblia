# Provérbios: mapa das fontes (pré-pesquisa de 2026-12-26)

Mapa de Provérbios (31 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo (branch `proverbios-base`), dos
relatórios dos três grupos (latinos corridos; gregos e orientais; passagens e modernos), copiados abaixo e guardados em
`pesquisa/cache/proverbios/relatorios/` (com o `PEDIDO.md`).

- **Onde estão os textos**: `proverbios/<ccc>/base/<autor>-<obra>.md`; índice `proverbios/<ccc>/BASE.md` (`ferramentas/base-indice.py`);
  em cada `base/`, os `_ausentes-<grupo>*.md` e `_pistas-<grupo>*.md`. 930 textos ao todo.
- **Scripts**: `pesquisa/ferramentas/base/pv-{lat,gregos,ori,mod}-*.py`. Módulos: `_proverbios_comum.py` (Nova Vulgata «Liber
  Proverbiorum», LXX `Prov` já levada aos capítulos hebraicos, gravação; sem `KW_LAT`: corta-se pelo lema), `pv-lat-comum.py`,
  `pv-gregos-comum.py`, `pv-mod-comum.py`. Refazer tudo: `pv-tudo.py` (não rodado inteiro; cada script rodou sozinho em 2026-12-26).
- **Numeração**: nossa = NV = hebraico = Vulgata. A LXX põe 30,1-14, 24,23-34, 30,15-33 e 31,1-9 depois de 24,22, e 25–29 depois deles,
  com muitos versos a mais ou a menos; o arquivo de Rahlfs numera 32–36 o que é hebr. 25–29. Os cortes automáticos (lema da NV,
  pontuação na LXX) são quase todos **aproximados** (campo «Cobre»): conferir na fonte antes de citar.
- **Principais**: Lápide (os 31, corte exato, o melhor); Beda e Rábano (alegóricos; Rábano depende de Beda; Beda *De muliere forti*
  no 31); Hugo de São Caro; Bossuet (notas); Salônio (seletivo); Glosa com Lira, Dionísio e Caetano (OCR ruim a péssimo); Procópio
  (OCR ruim, sem o 30); Orígenes (fragmentos e *Expositio*, esta misturada com Evágrio); Crisóstomo (*Fragmenta*, atribuídos);
  Basílio Hom. 12 (Pr 1); **Pr 8,22-31** com Atanásio *Contra Arianos* II, Nazianzeno Or. 30, Nissa, Basílio, Cirilo, Hilário XII.
- **Só pista** (não vão ao site): Evágrio (*Scholia* e *Expositio*, condenado em 553), Dionísio bar Salibi (siríaco).
- **Textos por capítulo**: 1: 41 2: 29 3: 39 4: 31 5: 33 6: 37 7: 30 8: 48 9: 29 10: 29 11: 29 12: 24 13: 23 14: 31 15: 27 16: 30
  17: 34 18: 28 19: 30 20: 30 21: 26 22: 30 23: 30 24: 28 25: 26 26: 24 27: 30 28: 21 29: 20 30: 32 31: 31. Mais fracos: 29, 28, 13, 12, 26.
- **Ruído**: `medievais-passagens-sobre-proverbios.md` (~180 obras) e as `*-passagens` gregas (paralelos de Sabedoria e Eclesiástico);
  «Parab.» de Migne às vezes são as parábolas do Evangelho.
- **Não feito** (para a pesquisa do capítulo): santos modernos (Francisco de Sales, Afonso, Teresinha, João da Cruz); catequeses dos
  Papas; Agostinho *De civitate Dei* XVII, 20 e Hilário XII, 35–51 inteiros (cortar à mão); Glossa da PL 113 e Alcuíno (Corpus
  Corporum fora do ar em 2026-12-26: refazer quando voltar).


## Relatório do grupo LAT: comentários latinos de Provérbios (31 capítulos), pré-pesquisa de 2026-12-26

Scripts em `pesquisa/ferramentas/base/`: `pv-lat-*.py` (um por obra) e o módulo `pv-lat-comum.py` (registro, corte por lema/cabeçalho). Rodados um por vez, com `systemd-run ... pesado.slice`.
Progresso: `progresso-lat.md`; achados: `achados-lat.json` (esta pasta). Textos em `proverbios/<ccc>/base/`.
**Corpus Corporum (mlat.uzh.ch) fora do ar** (sem resposta): tudo veio de OCR do archive.org (PL 91, 53 e 111; Lápide, Bossuet, Hugo, Dionísio, Caetano, Glossa de 1603). Qualidade do OCR anotada em cada arquivo.

### Textos cortados

| script | obra e fonte | corte | capítulos | OCR |
|---|---|---|---|---|
| pv-lat-beda.py | Beda, *Super Parabolas Salomonis allegorica expositio* (PL 91, 937–1040), arquivo `beda-super-parabolas-salomonis`; archive.org `bim_early-english-books-1641-1700_1850_91` | início de cada capítulo pelo lema da NV (n=3, 2 trigramas) ou pelo cabeçalho «CAPUT N» (o menor); o Livro I abre no cap. 1 | 1–31 | médio |
| pv-lat-beda.py | Beda, *De muliere forti* (Pr 31,10-31; PL 91, 1039–1052), `beda-de-muliere-forti` | trecho inteiro, versículo a versículo (ALEPH, BETH…) | 31 | médio |
| pv-lat-beda.py | pseudo-Beda, *In Proverbia ... allegoricae interpretationis fragmenta* (achados num códice antigo; PL 91, 1051 ss.), `beda-fragmenta-in-proverbia` | por cabeçalho «IN CAPUT N» | 7, 26, 30, 31 | médio |
| pv-lat-rabano.py | **Rábano Mauro, *Expositio in Proverbia Salomonis*** (3 livros; PL 111, 679–792), `rabano-expositio-in-proverbia`; archive.org PL 111 (1852) | cabeçalho «CAPUT N» + lema; caps. 26–27 fixados à mão (OCR «XXVlL») | 1–31 | médio |
| pv-lat-lapide.py | Cornélio a Lápide, *Commentaria in Proverbia* (t. III, ed. Viviès 1854), `lapide-commentaria-in-proverbia`; archive.org `bub_gb_c_zard4mK88C` | exato: 31 cabeçalhos «CAPUT … / Synopsis capitis»; cap. 1 leva o Argumentum, os Commentatores e os Parallela | 1–31 (7 MB) | razoável; duas colunas misturadas |
| pv-lat-hugo.py | Hugo de São Caro, *Postilla in Proverbia* (Opera omnia t. III, Veneza 1754), `hugo-postilla-in-proverbia`; archive.org `bub_gb_7_vY32B4lvYC` | lema (f=s) + cabeçalho «Caput N» da página; prólogos no cap. 1 | 1–31 | médio |
| pv-lat-bossuet.py | Bossuet, *Libri Salomonis … cum notis* (Provérbios; Prefácio e notas), `bossuet-libri-salomonis-proverbia`; archive.org `bub_gb_nboTmYFdmqkC` | lema (f=s); Prefácio no cap. 1 | 1–31 | médio («ſ» lido como «f») |
| pv-lat-glosa.py | Glossa ordinária com a Postilla de Lira (1603, t. 3), `glossa-ordinaria-lira-proverbios`; archive.org `bibliorumsacroru03strauoft` (mesmo volume de Jó e Salmos, l. 234350–257689) | lema (f=s) + cabeçalho «CAP.»; caps. 19 e 31 fixados à mão | 1–31 | ruim |
| pv-lat-dionisio.py | Dionísio Cartuxo, *Enarratio in Proverbia* (Colônia 1555, nos *Quinque libri Sapientiales*), `dionisio-enarratio-in-proverbia`; archive.org `ARes21116` | lema (f=s), adiantado pelo «Elucidatio cap. N» | 1–28, 30, 31 | ruim |
| pv-lat-salonio.py | Salônio de Genebra, *Expositio mystica in Parabolas Salomonis* (PL 53, 967–994), `salonio-expositio-mystica-in-parabolas`; archive.org PL 53 (1847) | do primeiro versículo reconhecido ao do capítulo seguinte (obra curta e seletiva) | 1, 3, 5, 6, 8–12, 14, 16–27, 31 | médio |
| pv-lat-caetano.py | Cardeal Caetano, *In Parabolas Salomonis commentarii* (Opera omnia t. III, Lyon 1639), `caetano-in-parabolas-salomonis`; archive.org `bub_gb_LVKd0w3rcfsC` | **vocabulário/DP (aproximado)**; o lema não serve (tradução própria + OCR péssimo) | 1, 3, 4, 6, 7, 8, 10, 11, 13–17, 19, 22–24, 26–28, 30 | **péssimo** |

### Achado novo

- **Rábano Mauro comentou Provérbios** (PL 111, 679–792, três livros): o catálogo `latinos.md` só o dava para o Pentateuco e Números. Depende muito de Beda (o cap. 1 coincide quase palavra por palavra); usar os dois juntos.
- Fragmentos «in antiquo codice reperta» no fim do tomo 91 (Pr 7, 26, 30, 31): autoria de Beda duvidosa.

### Ausentes e pistas (`_ausentes-lat-*.md`, `_pistas-lat-ausentes.md`)

- Alcuíno: sem comentário a Provérbios (pelo catálogo; não reconferido no texto, Corpus Corporum fora do ar). Anotado no cap. 1.
- Salônio: não trata os capítulos 2, 4, 7, 13, 15, 28, 29, 30 (ou o lema não foi reconhecido). Dionísio: sem corte próprio no cap. 29 (vai no 28). Caetano: sem trecho próprio em 2, 5, 9, 12, 18, 20, 21, 25, 29, 31 (OCR péssimo; o texto vai com o vizinho). Todos registrados como ausentes por capítulo.
- Pistas: Rábano ↔ Beda (cap. 1); Beda, *De muliere forti* e fragmentos (cap. 31); Pr 8,22-31 (leitura cristológica nos latinos; polêmica ariana no grupo gregos).

### O que falhou / limitações

- Corpus Corporum fora do ar: Glossa PL 113, Alcuíno e Beda foram pelo OCR do archive.org (Migne 1847–1852), com «ſ» lido como «f», acentos e letras estropiados: **conferir antes de citar**.
- **Caetano é o pior**: OCR péssimo e comentário sobre tradução própria do hebraico; os cortes por vocabulário erram vários capítulos (cap. 7 e 22 saíram enormes). Cabeçalhos «CAPVT N» do OCR achados em 5, 9?, 13, 14, 16, 18, 19, 21, 22, 24, 25, 26, 28, 30 (leitura incerta) poderiam fixar os cortes numa segunda rodada; se o Corpus Corporum voltar, vale trocar por um texto melhor. Quem não achar o capítulo ali, procurar nos vizinhos.
- Glossa de 1603 e Dionísio (1555) em OCR ruim: capítulo certo na maioria, limites aproximados (cap. 9 de Dionísio ficou com só 50 linhas; cap. 7 da Glossa, 140 linhas).
- Não feitos: Glossa de PL 113 (texto limpo; Corpus fora do ar); Beda autêntico para além de PL 91; Lápide só o t. III de 1854 (sem conferir a edição de 1702); Dionísio na edição crítica (Montreuil t. VII, não achada).

### Contagem por capítulo (arquivos de texto do grupo lat)

1: 9, 2: 7, 3: 9, 4: 8, 5: 8, 6: 9, 7: 9, 8: 9, 9: 8, 10: 9, 11: 9, 12: 8, 13: 8, 14: 9, 15: 8, 16: 9, 17: 9, 18: 8, 19: 9, 20: 8, 21: 8, 22: 9, 23: 9, 24: 9, 25: 8, 26: 10, 27: 9, 28: 8, 29: 6, 30: 9, 31: 10 (cap. 26: Beda fragmento; cap. 31: Beda *De muliere forti* e fragmento). Total: 31+1+4+31+23+31+30+21+31+31+31 = 265 arquivos.

### Para a pesquisa dos capítulos

- Leitura mais útil por capítulo: Lápide (tudo, com Synopsis e Padres citados), Beda/Rábano (alegórico), Hugo (quatro sentidos), Bossuet (notas filológicas curtas). Glossa/Lira, Dionísio e Caetano só com a imagem do original ao lado.
- Pr 8 e Pr 31: Lápide, Beda (inclusive *De muliere forti*) e Rábano; para o cap. 31 ver ainda Salônio (14 lemas).

## Relatório gregos/orientais, Provérbios (grupos `gregos` e `ori`)

Numeração: nossa versificação = hebraico = Nova Vulgata. Os gregos citam pela LXX, com 30,1-14 e 24,23-34 fora de ordem e 25–29 depois de 31,9; todos os cortes por LXX usam `C.pontuar`/`C.lxx` (capítulos já hebraicos) e uma DP monótona na ORDEM DE LEITURA da LXX (1–24, 30, 25–29, 31), em `pv-gregos-comum.py`. Tudo o que não é por marca do próprio texto é aproximado.

### Textos cortados (`pesquisa/proverbios/<ccc>/base/`)

| Script | Obra | Arquivo | Caps | Corte |
|---|---|---|---|---|
| pv-gregos-origenes | Orígenes, *Fragmenta ex commentariis in Proverbia* (PG 13, 17–34; catena) | `origenes-frag-prov.md` | 1, 2, 3, 5, 6, 8, 10, 11, 12, 16, 25, 30 | marcas «ΚΕΦ.» (as ilegíveis recompostas pela LXX); a PG segue a numeração grega no fim: conferir 25 e 30 |
| pv-gregos-origenes | Orígenes, *Expositio in Proverbia* (PG 17, 161–252; parte é de Evágrio) | `origenes-expositio-prov.md` | 1, 2, 6, 7, 8, 10, 15–25, 27, 29, 30, 31 | LXX (DP), blocos de ~1400 caracteres; aproximado |
| pv-gregos-crisostomo | Crisóstomo (atribuído), *Fragmenta in Proverbia* (PG 64, 659–740; catena) | `crisostomo-fragm-prov.md` | 1–20, 23, 24, 25, 30, 31 | marcas «ΚΕΦΑΛ.»; autoria duvidosa |
| pv-gregos-didimo | Dídimo, *Fragmenta in Proverbia* (PG 39, 1621–1646) | `didimo-fragm-prov.md` | 1, 5, 12, 14, 22, 30 | LXX (DP) |
| pv-gregos-procopio | Procópio de Gaza, *Commentarii in Proverbia* (PG 87/1, 1221–1544; **OCR** do archive.org, grego com o latim de Clauser intercalado) | `procopio-comm-prov.md` | 1–29, 31 (sem 30) | LXX normalizada para o OCR (κ=χ=x), DP; OCR ruim, conferir na PG |
| pv-gregos-evagrio | Evágrio, *Scholia in Proverbia* (Géhin, SC 340) | `evagrio-scholia-prov.md` | 1–31 | números «cap, v» da edição; **só pista** (condenado em 553) |
| pv-gregos-evagrio | Evágrio, *Expositio in Proverbia Salomonis* (PG) | `evagrio-expositio-prov.md` | 1, 3, 5, 6, 7, 9–31 | LXX (DP); **só pista** |
| pv-gregos-pr8 | Basílio, *Homilia 12 sobre o início de Provérbios* (PG 31, 388–424) | `basilio-hom12-principio-proverbios.md` | 1 | a homilia inteira |
| pv-gregos-pr8 | Atanásio, *Contra Arianos* II, c. 44–82 (PG 26, 236–321) | `atanasio-contra-arianos-ii-44-82.md` | 8 | por colunas da PG; início (c. 44) aproximado |
| pv-gregos-pr8 | Nazianzeno, Or. 30, § 2 | `nazianzeno-or30-2.md` | 8 | pelo número do §; ed. moderna (Gallay): citação curta |
| pv-gregos-pr8 | Nissa, *Contra Eunomium* III, 1, 21–53 e I, 1, 297–301 | `nisseno-contra-eunomium-iii-pr8.md`, `…-i-pr8.md` | 8 | marcas «3.1.N»/«1.1.N» da GNO; ed. moderna: citação curta |
| pv-gregos-pr8 | Basílio, *Adv. Eunomium* II (PG 29, 616–624) e IV (espúrio, 704–708) | `basilio-contra-eunomio-ii-pr8.md`, `basilio-contra-eunomio-iv-espurio-pr8.md` | 8 | por colunas da PG |
| pv-gregos-pr8 | Cirilo de Alexandria, *Thesaurus*, Logos XV (Pr 8,22) e *Fragmentum in Proverbia* | `cirilo-thesaurus-xv-pr8.md`, `cirilo-frag-prov.md` | 8 | pelos títulos dos Logoi |
| pv-gregos-citacoes | Passagens que citam a LXX de Provérbios em ~500 obras da PG do cache (Crisóstomo, Basílio, Atanásio, Nisseno, Nazianzeno, Cirilo, Teodoreto, Damasceno, Eusébio, Orígenes, Dídimo, Clemente, Epifânio, Hesíquio etc.) | `<autor>-passagens.md` (220 arquivos, 22 autores) | 1–31 | ≥5 4-gramas da LXX em 40 palavras, contexto de ~700 caracteres; evágrio com `Uso: só pista` |
| pv-ori-siriaco | Dionísio bar Salibi, *Comentário literal a Provérbios* (Digital Syriac Corpus 239, siríaco) | `dionisio-bar-salibi-prov.md` | livro inteiro no cap. 1 | `Uso: só pista (…; não vai ao site)` |

### Pistas e ausentes (`_pistas-gregos-*.md`, `_ausentes-gregos-extras.md`, `_pistas-ori-siriaco.md`, `_ausentes-ori-siriaco.md`; cap. 1, e cap. 8 para Pr 8,22)

- **Hipólito**, *In Proverbia*: sem grego baixável (khazarzar tem só o ANF em inglês; PG 10 só nos fragmentos de catena): ausente/pista.
- **Crisóstomo**: nenhum comentário autêntico a Provérbios (só os *Fragmenta*, atribuídos). **Basílio**: só a Hom. 12; **Nazianzeno, Nissa, Atanásio**: sem comentário corrido (só Pr 8,22).
- **Atanásio**, *Contra Arianos* I, 53–64 e II, 18–43 (PG 26, 184–236): primeira parte da exegese de Pr 8,22, não cortada (pista no cap. 8).
- Catena de Nicetas/Ecumênio sobre Provérbios, Hesíquio de Jerusalém: sem texto digital limpo (pista). Teodoreto: não comentou Provérbios.
- **Efrém**: sem comentário a Provérbios (Assemani II tem Jó, Isaías, Jeremias, Ezequiel, Daniel…): ausente. Digital Syriac Corpus: 3 textos citam «os Provérbios de Salomão» (Eusébio siríaco, Moisés bar Kefa e o próprio 239); Isho`dad e Teodoro bar Koni (fora do corpus): só pista.
- Pr 8,22-31: também Eusébio (*Contra Marcelo*, *De eccl. theologia*), Clemente (*Strom.*), Orígenes (*De princ.* I, 2): ver as `*-passagens` do cap. 8.

### O que falhou ou ficou fraco

- **Procópio**: só OCR; cap. 30 sem trecho, divisão aproximada. **Orígenes Expositio e Evágrio Expositio**: sem marcas, DP por LXX; Orígenes, *Expositio* mistura escólios de Evágrio (autoria a conferir).
- **Dídimo** (6 caps.) e **Orígenes Frag.** (12 caps.): catenas curtas; os números «ΚΕΦ.» da PG seguem a ordem grega nos caps. 24–31 (conferir).
- **Hipólito** e o khazarzar: nada. Nenhum Wayback foi preciso; khazarzar e o OCR do cache responderam.
- Nissa (GNO), Nazianzeno (Gallay) e Basílio-Eunomio II: edições modernas, só citação curta; o PDF do Nissa traz o livro III duplicado (usada só a 1ª cópia).
- As `passagens` incluem paralelos (Salmos, Sabedoria, Eclesiástico) e falsos positivos possíveis; a atribuição de autor de ~10 obras `g-*` foi por título.
- Colunas da PG nos arquivos de Cirilo (Fragmentum), Nazianzeno e Nissa não foram confirmadas (campo diz «a conferir»).

### Contagem de arquivos por capítulo (os dos gregos/orientais, `passagens` incluídas)

1:21; 2:12; 3:19; 4:14; 5:16; 6:19; 7:12; 8:29; 9:11; 10:8; 11:11; 12:6; 13:7; 14:12; 15:12; 16:11; 17:13; 18:11; 19:11; 20:14; 21:8; 22:12; 23:12; 24:11; 25:10; 26:7; 27:13; 28:5; 29:7; 30:15; 31:11.

Capítulos mais fracos: 28 (5), 12 (6), 13, 26 e 29 (7). Em todos há ao menos um comentário corrido (Procópio, Evágrio e Orígenes-Expositio), exceto o 30 sem Procópio.

Scripts: `pv-gregos-{comum,origenes,crisostomo,didimo,procopio,evagrio,pr8,citacoes,extras}.py` e `pv-ori-siriaco.py` em `pesquisa/ferramentas/base/`. Progresso: `progresso-gregos.md`, `progresso-ori.md`; `achados-gregos.json`, `achados-ori.json`.

## Relatório do grupo `mod` (Provérbios), 2026-12-26

Scripts em `pesquisa/ferramentas/base/pv-mod-*.py` (módulo comum `pv-mod-comum.py`, adaptado de Jó); saídas em `pesquisa/proverbios/<ccc>/base/`; progresso em `progresso-mod.md` e `achados-mod.json`.
Método (latim da PL): parágrafo que traz citação de Migne «(Prov. N, v)» / «Proverb.» / «Parab.» (nota ou texto) ou 7 palavras seguidas da Nova Vulgata de Provérbios que só ocorrem num capítulo. **Cortes APROXIMADOS**: o capítulo pode errar e há ruído (sobretudo `medievais`; «Parab.» também pega parábolas evangélicas). Numeração de Migne = Vulgata = hebraico = nossa. Nada traduzido nem escolhido; nada commitado; `base-indice.py` não rodado. Tudo veio do cache (Corpus Corporum fora do ar: ver adiante).

### Textos cortados (arquivo em `base/`)
| script | arquivo | caps | trechos |
|---|---|---|---|
| pv-mod-agostinho | `agostinho-passagens-sobre-proverbios.md` (89 obras: Enarr. in Ps, De civ. Dei [XVII, 20 sobre Pr 9: col. 0529–0556 aparecem], Epistolae, sermões, tratados, pseudo-Agostinho) | 30 (falta 15) | 476 |
| pv-mod-ambrosio | `ambrosio-passagens-sobre-proverbios.md` (38 obras: De officiis, Cartas, Expositio Lucae etc.) | 31 | 378 |
| pv-mod-jeronimo | `jeronimo-passagens-sobre-proverbios.md` (49 obras: cartas, comentários, Adv. Iovinianum…) | 30 (faltam 29) | 436 |
| pv-mod-padres | `padres-passagens-sobre-proverbios.md` (108 obras: Tertuliano, Cipriano, Hilário, Cassiano, Leão, Crisólogo, Fulgêncio, Cassiodoro, Isidoro, Zenão, Máximo…) | 31 | 457 |
| pv-mod-hilario | `hilario-de-trinitate-e-outras-sobre-proverbios.md` (De Trinitate [XII sobre Pr 8,22], Tractatus/Commentarius in psalmos, in Matthaeum) | 1, 2, 3, 5, 7, 8, 9, 10, 17, 18, 23, 31 | 32 |
| pv-mod-gregorio | `gregorio-magno-passagens-sobre-proverbios.md` (Regula pastoralis, Hom. in Ezechielem, Hom. in Evangelia, Dialogi; sem as Moralia) | 27 caps (faltam 8, 13, 23, 24) | 82 |
| pv-mod-bernardo | `bernardo-passagens-sobre-proverbios.md` (sermões e cartas, PL 182–184) | 29 (faltam 7, 15) | 215 |
| pv-mod-medievais | `medievais-passagens-sobre-proverbios.md` (~180 obras, 2 trechos por obra e capítulo) | 31 | 1562 (RUÍDO provável) |
| pv-mod-poetas | `poetas-passagens-sobre-proverbios.md` (Prudêncio, Dracôncio, Sedúlio, Venâncio, Paulino, Aldelmo, Beda poético) | 24 caps | 60 |
| pv-mod-escriva | `escriva-pontos-que-citam-proverbios.md` (citações do índice bíblico do escriva.org, livro «pr»; pontos inteiros, espanhol, link; Pr 8: 12 pontos) | 2, 7, 8, 10, 11, 12, 14, 16, 18, 21, 23, 24, 28 | 33 citações |
| pv-mod-liturgia | `liturgia.md`: Lecionário 1981 (25.ª semana, ano par: Pr 3,27-34; 21,1-6.10-13; 30,5-9; Trindade C: Pr 8,22-31; 20.º dom. B: Pr 9,1-6; 33.º dom. A: Pr 31,10-31) e Ofício das Leituras (Pr 1; 3; 8; 9; 10; 15–17; 31), texto latino da NV; Imaculada, Comum da Virgem e das Santas Mulheres só como indicação, A CONFERIR | 1, 3, 8, 9, 10, 15, 16, 17, 21, 30, 31 | 11 arquivos |
| pv-mod-catecismo | `catecismo.md`: citação curta (texto pt-PT, cache) | 6, 13, 14, 17, 19 | 5 números |
| pv-mod-papas | `papas-citacoes-de-proverbios.md`: citações curtas de «Pr N, v» em 19 documentos (Fides et ratio, Mulieris dignitatem, Verbum Domini, Laudato si', Amoris laetitia, Fratelli tutti, Dilexi te etc.; vatican.va pt) | 1, 3, 4, 9, 10, 12, 17, 19, 20, 22, 31 | ver arquivos |

### Pistas (sem corte)
- Suma de Santo Tomás (`pv-mod-suma`): 217 citações «Prov. N, v» em 31 capítulos, uma linha por peça em `_pistas-mod-suma.md` (rótulo, versículo, contexto, link do Corpus Thomisticum).
- Catecismo, notas de rodapé: 8 pistas em `_pistas-mod-catecismo.md` (Pr 8,22-31 [nota 112, cap. 8], Pr 8,1–9,6 [n. 90], Pr 1,8, 18,5, 19,9, 21,1, 25,9-10).
- `_pistas-mod-papas.md`: documentos que não abriram (nenhum no fim). Sem citação de Provérbios: Redemptoris Mater, Evangelium vitae, Dives in misericordia, Dominum et vivificantem, Deus caritas est, Spe salvi, Caritas in veritate, Evangelii gaudium, Gaudete et exsultate (ver `achados-mod.json`).

### Quem não comenta / ausentes
`_ausentes-mod-<obra>.md` em cada capítulo sem passagem (Agostinho cap. 15; Jerônimo cap. 29; Bernardo caps. 7 e 15; Gregório caps. 8, 13, 23, 24; Hilário 19 caps.). Nenhum capítulo ficou sem arquivo do grupo (mínimo 7 por capítulo).
Isidoro (Allegoriae, Sententiae, Differentiae) e Cassiodoro entram em `padres`; Beda poético em `poetas`. Bernardo, Hilário, Gregório: citam Provérbios em máximas soltas, não comentam o livro.

### O que falhou ou não foi feito
- Corpus Corporum (mlat.uzh.ch) fora do ar (conexão não abre): tudo veio do cache dos outros livros; só `Pedro Damião, Sermones` (idno 10048) ficou de fora. Textos novos fora do cache não puderam ser baixados.
- Não varrido: Agostinho fora do Corpus Corporum (sermões de agostinho.md, cartas só PL), Ambrósio fora da PL 14–16, *De civitate Dei* XVII, 20 só como parágrafos achados (cortar inteiro à mão), *Regula pastoralis* (cortes só onde há citação de Migne ou frase), Leão XIV e Francisco fora da lista de documentos; catequeses de João Paulo II e Bento XVI (audiências) não varridas; Liturgia das Horas: Laudes/Vésperas/responsórios de Pr 8 e da Imaculada (8/12) e o Comum da Virgem só por indicação; Missal tradicional não consultado.
- Santos modernos (Francisco de Sales, Afonso, Teresa de Lisieux, João da Cruz): NÃO feitos (nenhum script).
- São Josemaria: só as citações do índice bíblico (33 citações, 13 capítulos); o texto inteiro não foi varrido por «Proverbios».
- Citações «Parab.» de Migne podem ser parábolas dos Evangelhos (ruído). Os trechos sem citação explícita (comentário sem referência) ficam de fora; conferir *De civitate Dei* XVII, 20 e Hilário XII, 35–51 lendo as obras.
- Catecismo: texto em pt-PT (vatican.va), citação curta; só 5 números citam Provérbios no texto, o resto está nas notas.

### Contagem por capítulo (arquivos `base/` do grupo `mod`, sem pistas/ausentes)
1: 11, 2: 10, 3: 11, 4: 9, 5: 9, 6: 9, 7: 9, 8: 10, 9: 10, 10: 12, 11: 9, 12: 10, 13: 8, 14: 10, 15: 7, 16: 10, 17: 12, 18: 9, 19: 10, 20: 8, 21: 10, 22: 9, 23: 9, 24: 8, 25: 8, 26: 7, 27: 8, 28: 8, 29: 7, 30: 8, 31: 10.
