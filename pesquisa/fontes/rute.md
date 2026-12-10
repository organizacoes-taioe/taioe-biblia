# Rute: mapa das fontes (pré-pesquisa de 2026-12-10)

Mapa de Rute (4 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo antes do primeiro capítulo (PR próprio,
branch `rute-base`). Montado dos relatórios dos três grupos (latinos; gregos e orientais; passagens e modernos).

- **Onde estão os textos**: `rute/<ccc>/base/<autor>-<obra>.md`; o índice de cada capítulo é `rute/<ccc>/BASE.md`
  (`ferramentas/base-indice.py`). Em cada `base/`, os `_ausentes-<grupo>.md` e os `_pistas-<grupo>.md`.
- **Como refazer**: `systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-tudo.py`
  roda os 36 scripts `rt-*.py` (modernos, latinos, gregos e orientais, nessa ordem) e o `base-indice.py --todos`; com o cache
  pronto, reproduz a base sem diferença (conferido em 2026-12-10). Módulos comuns: `_rute_comum.py` (Nova Vulgata, LXX `Ruth`,
  palavras-chave dos 4 capítulos, gravação) e `_rute_mod_passagens.py` (passagens por nota de Migne «(Ruth N)» e palavra-chave).
- **A pré-pesquisa só baixa e corta**: não traduz nem escolhe. Quase todos os cortes são **aproximados** (dito no campo «Cobre»):
  conferir na fonte antes de citar.
- **Nomes de arquivo distintos por obra e grupo**: `C.finalizar()` apaga, em cada capítulo, o arquivo de mesmo nome que a rodada
  não gravou. Ambrósio e Jerônimo aparecem nos dois grupos (latinos: obras inteiras; modernos: passagens): dedupar na pesquisa.

## 1. Numeração

Nova Vulgata = hebraico = Vulgata = LXX nos 4 capítulos (as notas de Migne dizem «Ruth N»). Rute 4,18-22 (a genealogia) volta em
1 Cr 2,10-15 e em Mt 1,3-6 e Lc 3,31-33: muita citação de Rute vem pela genealogia de Cristo (Crisóstomo, Ambrósio In Lucam, Catena aurea).

## 2. Quantos textos por capítulo

106 textos (20 orientais), contados nos `BASE.md` (as pistas e a liturgia contam como fonte).

| Rt | textos | orientais |
|---|---|---|
| 1 | 38 | 5 |
| 2 | 18 | 5 |
| 3 | 16 | 4 |
| 4 | 34 | 6 |

Fracos: Rt 3 e Rt 2 (só Rábano, Glossa, Lápide, Dionísio, Comestor, Ambrósio e o sermão LVI os comentam). Para eles, a pesquisa do
capítulo procura fora da base: a catena de Nicéforo (Leipzig 1772, inclui Rute; a melhor lacuna aberta), Tostado e Serário (archive.org,
não baixados), Agostinho q. 44 (o feixe esquecido, Rt 2), e Savonarola (Homiliae in Ruth) só como pista (excomungado).

## 3. Latinos
Textos latinos por capítulo: **Rt 1: 25 · Rt 2: 10 · Rt 3: 8 · Rt 4: 20** (nenhum oriental). Capítulos fracos: Rt 2 e sobretudo Rt 3.
Scripts `pesquisa/ferramentas/base/rt-lat-*.py` (20); saída em `pesquisa/rute/<ccc>/base/`.

### Obras (script → arquivos)
- `rabano` Commentarium in Ruth (CC 8896; 16 caput lidos nos títulos): Rt 1–4. Comentário principal, inteiro.
- `glosa` Glossa ordinária, Liber Ruth (CC 8968, PL 113): Rt 1–4.
- `lapide` Lápide, Commentaria in Ruth (OCR archive.org, Lyon t. II, mesmo volume de Juízes): Rt 1–4 (Rt 1 traz o Argumentum).
- `dionisio` Dionísio Cartuxo, Enarratio in Ruth (archive.org 1552): Rt 1–4. OCR ruim (s longo).
- `caetano` Cardeal Caetano, annotationes (archive.org 1533): só Rt 1 (ele só anota o cap. 1). OCR ruim.
- `comestor` Historia scholastica, cap. XXIII: Rt 1–4 (corte pelas chamadas [520]–[523]).
- `aurora` Pedro de Riga, Aurora (versos): Rt 1, 2, 4. Volume da PL não consta do Corpus: a conferir.
- `isidoro` Quaestiones in VT, In Ruth: Rt 1 e 4. `isidoro-alegorias` nºs 82–83: Rt 1–4. `isidoro-prooemia` nº 26: Rt 1.
- `pseudobeda` Quaestiones super librum Ruth (CC 8488): Rt 1 e 4 (cópia de Isidoro).
- `hugo` Adnotatiuncula in Ruth (CC 11056): só Rt 4 (3 linhas).
- `ruperto` De Trinitate, In Ruth (caps. XXVIII–XXIX): Rt 1; mais In Deut. XXXVI (levirato, Ruth e Booz): Rt 4.
- `sermao` Sermo LVI «De anima obediente» (CC 11103, PL 177, autoria incerta): Rt 1–3.
- `ambrosio` Exp. Luc. III §§30–35 (Rt 1–4), De fide III §§69–70 (Rt 4), De viduis VI §33 (Rt 1–2).
- `jeronimo-cartas` Ep. 39 §4, 53 §8, 54 §17, 108 §31: só Rt 1.
- `agostinho` Q. in Hept. V q. 35 (Rt 1, 4) e q. 46 (Rt 4); De bono viduitatis (Rt 1, 4).
- `rabano-outras` Hom. CLXIII (Rt 1, 4) e Enarratio in Deut. VII (Rt 1) e XX (Rt 4): cortes por janela de linhas.
- `outros` Haymo, Is 16,1 (Rt 1, 4) e Godofredo de Admont, Hom. LXXV (Ruth e Maria) (Rt 1, 4): janelas.

### Ausentes confirmados
Paterio (nada de Rute em CC 8106); Beda autêntico; Angelomo, Cláudio de Turim e Bruno de Segni (sem comentário a Rute; Angelomo e Bruno de Asti só citam de passagem); Cassiodoro (só lista de livros); Hugo: sem nota sobre Rt 1–3; Isidoro/pseudo-Beda: nada de Rt 2–3; Ruperto: nada de Rt 2–4 em In Ruth; Cesário/Jerônimo (Onomástico): sem Rute. Rt 3 não tem comentário em Isidoro, Hugo, Ruperto, Caetano, Aurora, Jerônimo (só Rábano, Glossa, Lápide, Dionísio, Comestor, Ambrósio, sermão).

### Pistas (não cortadas), em `_pistas-lat-*.md`
Gerhoh (Liber de aedificio Dei c. LI), Tomás Cisterciense (Cantica), Mt 1 (Bruno de Asti, Anselmo de Laon, Pascásio, Ruperto Mt, Alcuíno, Aquino), Angelomo/pseudo-Jerônimo Quaest. Hebr./Hugo Regum/Haymo Hist. sacra, Damião (Collectanea V), Rábano (De universo, Paralipomena), Agostinho q. 44 (feixe esquecido, Rt 2), Jerônimo Ep. 62 e 71, Comestor (Dt 23,3). Não encontrado no Corpus: Tostado (Abulense), Lira, Serário (há Tostado e Lápide no archive.org, não baixados). Savonarola (Homiliae in Ruth, archive.org bub_gb_MzWLpK4KO88C, 1556) ficou de fora por ser excomungado; só como pista.

### Armadilhas
- Corte aproximado (campo «Cobre»): Comestor, sermão, Aurora (±2 linhas), Isidoro/pseudo-Beda (por §), `rabano-outras` e `outros` (janelas de linhas, não o capítulo), Ep. 53 (janela ±6).
- **Sobreposição com `modernos`**: `ambrosio-passagens-sobre-rute.md`, `jeronimo-passagens-sobre-rute.md` etc. (rt-mod-*) têm trechos das mesmas obras (Exp. Luc. col. 1602C; Comm. Is). Nomes de arquivo distintos; o principal pode dedupar.
- Lápide/Dionísio/Caetano: OCR do archive.org (páginas impressas estimadas ±3; folha = página + 8). Dionísio e Caetano: tipo do séc. XVI, conferir na imagem.
- Sermão LVI: «Sermones centum» (atribuídos a Hugo de São Vítor, autoria incerta, PL 177 a conferir). Aurora: PL sem volume.
- O Corpus Corporum tem busca de texto: `https://mlat.uzh.ch/php_modules/fulltext_search.php?&query=Booz&offset=0&limit=100&order_by=&index_type=s` (XML; por frase). Usei para achar obras com Rute (rascunho em `latinos/buscar.py`).

### Origem dos .txt (em `pesquisa/cache/rute/`)
Corpus Corporum (`cc_<idno>.txt`): 8896 Rábano Ruth; 8968 Glossa; 8488 pseudo-Beda; 11056 Hugo; 21433 e 8202 e 8215 Isidoro; 10873 Ruperto; 11575 Comestor; 11794 Aurora; 11103 sermão; 6965, 21369, 6977 Ambrósio; 7132 Jerônimo Epist.; 7312, 7393 Agostinho; 8913, 8897 Rábano; 9072 Haymo; 11043 Godofredo. Copiados de `cache/juizes/`: cc_8895…, `lapide_lyon_t2_djvu.txt`. Baixados: `dionisio_1552_djvu.txt` e `caetano_1533_djvu.txt` (archive.org). Vários `cc_*` e `lxx_*`, `nv-ruth.html` também vieram de outros grupos.

## 4. Gregos e orientais
Todos os arquivos têm «Oriental: sim». Scripts em `pesquisa/ferramentas/base/`.

### Textos por capítulo (base/)
- Rt 1: 5 (Teodoreto I; Orígenes, escólio; Crisóstomo Mt hom. 3; pseudo-Crisóstomo, Sinopse; Procópio, Dt 23)
- Rt 2: 4 (Teodoreto I; Crisóstomo hom. 3; pseudo-Crisóstomo; Procópio, Lv 19)
- Rt 3: 4 (Teodoreto II; Crisóstomo hom. 70; pseudo-Crisóstomo; Efrém, Natividade 1)
- Rt 4: 6 (Teodoreto II; Crisóstomo hom. 1, 3 e 70; pseudo-Crisóstomo; Procópio Gn 11, Dt 23, Dt 25; Afraates Dem. 16 e Dem. 23)
- Total 19 arquivos (todos orientais).

### Obras e scripts
- `rt-gregos-teodoreto.py`: Quaestiones in Ruth I e II (PG 80). A I vai a Rt 1–2, a II a Rt 3–4 (cortes por frase, aproximados). Edição de 1979 do khazarzar: citação curta.
- `rt-gregos-origenes.py`: um escólio (PG 12, 989) sobre Rt 1,4. Só Rt 1. Não há homilias gregas sobre Rute.
- `rt-gregos-crisostomo.py`: In Matthaeum hom. 1 (as mulheres da genealogia), hom. 3 (Rute e Raab, a Igreja; entra inteira em Rt 1, 2 e 4) e hom. 70 (levirato, Mt 22; Rt 3–4). Mais a Synopsis scripturae sacrae (espúria): resumo de Rute, igual nos 4 capítulos. As 399 obras de Crisóstomo (cache do ex6-10) foram varridas: nada mais.
- `rt-gregos-procopio.py`: Procópio NÃO tem comentário a Rute em PG 87/1 (Juízes passa direto a 1 Reis). Achados em outros livros do volume: Gn 11 (Rt 4), Lv 19,34 (Rt 2), Dt 23 (Rt 1 e 4), Dt 25 (Rt 4); OCR com grego ruim; colunas não determinadas.
- `rt-gregos-efrem.py`: ausente confirmado (Assemani salta de Juízes a Samuel). Pistas nos hinos.
- `rt-ori-siriaco.py gravar`: Digital Syriac Corpus por 4/3-gramas da Peshitta de Rute (ETCBC) e por nomes (ܪܥܘܬ + Booz, Noemi, Tamar, Raab, Obed…). Passaram: Afraates Dem. 16 e 23 (Rt 4), Efrém, Natividade 1 (Rt 3, Rute e Booz). Filtrados: Evangelhos/Atos (Mt 1,5) e Romance de Juliano (falso positivo, ܪܥܘܬ comum).
- `rt-gregos-pistas.py`: ausências e pistas gerais.

### Só pista
- Crônica de Zuqnin pt. 1 (miafisita; genealogia). Dionísio bar Salibi (só tem Juízes no corpus), Isho`dad, Teodoro bar Koni, Teodoro de Mopsuéstia, Diodoro, Jacó de Sarug: não conferidos, só pista.
- Pseudo-Crisóstomo In Psalmos 101–107 (Sl 107,8, «Moab»; leitura de «um hebreu»): pista Rt 1.
- Catena de Nicéforo Teotoques (Leipzig 1772; Gênesis–Rute, inclui Rute): não baixada; é a melhor lacuna aberta. Isidoro de Pelúsio (PG 78): não conferido (sem PDF acessível). Efrém, Hinos da Natividade (Beck, CSCO) e Comentário ao Diatessaron (Leloir): pista. Eusébio/Africano (genealogia): pista.

### Ausentes confirmados (busca por Ῥούθ/Βοὸζ nos textos)
Cirilo de Alexandria (Glaphyra só Pentateuco; De adoratione; Collectio dictorum VT; Fragmenta in Reges), Gregório de Nissa (3 obras), Dídimo (extrato), Gregório de Nazianzo (só a lista do cânon, Carm. 1,1,12), Procópio (comentário a Rute), Efrém (comentário a Rute), Orígenes (Rt 2–4).

### Armadilhas
- Teodoreto: só duas perguntas para o livro todo; o corte por capítulo é meu (frases-âncora no código). Números soltos (313, 314…) são páginas da edição de 1979.
- Procópio: OCR intercala grego (ruim) e latim; cortes por linha, pontas imprecisas.
- Crisóstomo hom. 3: peça única, cortar à mão por capítulo. Texto de Mt vem do `.txt` do cache de ex6-10 (∆/µ normalizados para Δ/μ).
- Siríaco: achado por máquina; ܪܥܘܬ também é palavra comum («pastoreio, vontade»); capítulo atribuído por nomes é aproximado.
- `cache/rute/orientais` é link para `cache/juizes/orientais` (clone do corpus, Judges.txt, TSV de Juízes); o TSV desta rodada é `siriaco-achados-rute.tsv` e `Ruth.txt`.

### Origem dos .txt no cache (`pesquisa/cache/rute/`)
- `teodoreto-qoct.pdf(.txt)`, `proc_lat_djvu.txt`, `efrem_djvu.txt`, `cris-heb.pdf.txt`: copiados de `cache/juizes/`.
- `cirilo-glaphyra.pdf.txt`: de `cache/levitico/`; `cirilo-deadoratione.pdf.txt`: de `cache/josue/`.
- `cris-mt.txt`: de `~/.cache/taioe-cont-ex6-10/gregos/crisos/In_Matthaeum.txt`; também lidos de lá Synopsis_scripturae_sacrae.txt e In_Psalmos_101_107.txt.
- Baixados agora (khazarzar): `origenes-in-ruth.pdf`, `cirilo-collectio.pdf`, `cirilo-reg.pdf`, `nazianzo-{dogm,mor,se}.pdf`. Peshitta de Rute: raw.githubusercontent.com/ETCBC/peshitta (Ruth.txt).

## 5. Passagens dos Padres latinos e pistas modernas
Scripts em `pesquisa/ferramentas/base/` (auxiliar `_rute_mod_passagens.py`, copiado do de Juízes; REGRAS e nota de Migne «(Ruth N)»). Rodar com `systemd-run ... python3 -I -X utf8`.

### Obras, scripts e arquivos (base/ de cada capítulo)
| Script | Arquivo | Caps | Trechos |
|---|---|---|---|
| rt-mod-agostinho | agostinho-passagens-sobre-rute | 1, 4 | 5 (Sermo 51/Sermones de Scripturis, De doctrina christiana, De bono viduitatis 3) |
| rt-mod-ambrosio | ambrosio-passagens-sobre-rute | 1–4 | 18 (Expositio in Lucam III, De viduis, De fide…) |
| rt-mod-jeronimo | jeronimo-passagens-sobre-rute | 1, 3, 4 | 31 (Epistolae, Isaías, Mateus 1,5, Oséias, Adv. Iovinianum, De nominibus Hebraicis…) |
| rt-mod-padres | padres-passagens-sobre-rute | 1, 4 | 19 (Gregório Magno, Isidoro, Beda, Gaudêncio, Alcuíno, Hilário) |
| rt-mod-medievais | medievais-passagens-sobre-rute | 1–4 | 62 (Alcuíno a Pedro de Blois; Pascásio, Ruperto, Hugo S. Vítor, Gerhoh, Pedro Damião etc.) |
| rt-mod-bernardo | bernardo-passagens-sobre-rute | 1 | 1 (69 textos de Bernardo varridos; só um «Appendix», provável pseudo) |
| rt-mod-suma | tomas-suma-pecas-que-citam-rute | 1, 3, 4 | 5 peças (por «Ruth N» e por nome: Ruth, Booz, Noemi; I-II q. 105 a. 3-4 (lei sobre estrangeiros e Moabitas), III q. 31 a. 3 (Rute na genealogia), III q. 81 a. 1) |
| rt-mod-catena | tomas-catena-aurea-mt1-rute | 4 | Catena aurea Mt 1,5 (Crisóstomo, Jerônimo, Ambrósio, Remígio, Rábano) + frase de Ambrósio «Ruth Moabitis ponitur» |
| rt-mod-liturgia | liturgia.md (só pista) | 1, 2, 4 | Lecionário: 20ª sem. TC, sexta (Rt 1,1.3-6.14b-16.22; nº 423) e sábado (Rt 2,1-3.8-11; 4,13-17; nº 424), ano ímpar; Mt 1,1-17 (17/12, Vigília do Natal, 8/9) no Rt 4 |
| rt-mod-pistas | `_pistas-modernos.md`, `_ausentes-modernos.md` | 1–4 | CIC §§ 120, 489, 1611; Francisco (27/4/2022 Noemi; 25/4/2022; Avós 2024; 18/12/2024 genealogia); JPII 6/2/1999 (Rt 1,16) |
Total por capítulo (arquivos do grupo, sem contar `_`): Rt 1 = 9, Rt 2 = 3 (Ambrósio, medievais, liturgia), Rt 3 = 4 (Ambrósio, Jerônimo, medievais, Suma), Rt 4 = 10. Orientais: nenhum (grupo só latino/moderno).

### Ausentes confirmados
- Escrivá: nenhuma citação (índice bíblico sem «Rute»; varredura dos 4.546 pontos por Rut/Ruth/Noemí/Booz/moabita/Orfa: nada).
- Ofício das Leituras (1971): nenhuma leitura de Rute (vai de Jz 16 a 1 Sm 16). Missal/Breviário antigos (Divinum Officium): não varridos.
- Bento XVI: nenhuma catequese sobre Rute localizada (busca web; é só pista negativa).
- Santos modernos (Francisco de Sales, Afonso, Bossuet, Belarmino, Lourenço de Brindisi, Granada, Vianney): nada localizado, mas SÓ por busca na web; não varri os corpora (a confirmar na pesquisa do capítulo).
- Agostinho: poucos trechos (De civ. Dei e Contra Faustum não citam Rute por nome).

### Armadilhas
- Corte por palavra-chave: «Ruth», «Noemi» e «Orpha» sem contexto vão para Rt 1; «Booz» sem contexto, para Rt 4 (genealogia, Mt 1,5); capítulo e versículo exatos a conferir. Rt 2 e 3 quase só aparecem por nota de Migne de Ambrósio (In Lucam III) e Jerônimo (Ezequiel).
- Medievais e Gregório dão muito ruído em Rt 1 (34 e 12 trechos: tudo que cita «Ruth» cai no cap. 1).
- Tomás: Suma e Catena em latim do Corpus Thomisticum (conferir direitos). A *Lectura super Matthaeum* e a Catena in Lucam (genealogia, Lc 3) não foram localizadas/baixadas.
- Papas, CIC, liturgia: só pistas com link (direito autoral); a tradução da CNBB não se copia. CIC é pt-PT (vatican.va).
- Grupo latinos (Rábano, Ruperto, Hugo, Comestor, Lápide, Isidoro) fora desta saída. Obras no Corpus Corporum conhecidas só por idno do cache; Leão Magno, Cassiodoro e Beda além das já listadas não foram ampliados (mapa de idno parcial em `modernos/idx.txt`).

### Origem dos .txt do cache (`pesquisa/cache/rute/`)
- `cc_<idno>.txt` do Corpus Corporum: copiados de `cache/juizes/`, `cache/levitico/` etc. ou dos caches de `Software MEU/taioe/biblia/pesquisa/cache/*`; baixados de https://mlat.uzh.ch/php_modules/download.php?idno=N&type=file-txt: as obras de Agostinho adicionadas e as de Bernardo (11186–11330).
- `modernos/santos/sth*.html` (Suma): copiados de `cache/juizes/modernos/santos`; `cmt01.html` (Catena aurea Mt 1–2): baixado de https://www.corpusthomisticum.org/cmt01.html.
- `modernos/catecismo/` e liturgia (`cache/juizes/modernos/liturgia`, tabelas de Felix Just): copiados do Juízes.
- Rascunhos em `~/.cache/taioe-cont-rute-base/modernos/` (`idx.txt`: mapa parcial de idno).
