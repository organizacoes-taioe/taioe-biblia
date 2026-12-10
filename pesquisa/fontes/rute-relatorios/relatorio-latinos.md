# Relatório do grupo latinos (Rute), 2026-12-10

Textos latinos por capítulo: **Rt 1: 25 · Rt 2: 10 · Rt 3: 8 · Rt 4: 20** (nenhum oriental). Capítulos fracos: Rt 2 e sobretudo Rt 3.
Scripts `pesquisa/ferramentas/base/rt-lat-*.py` (20); saída em `pesquisa/rute/<ccc>/base/`. Nada commitado. Não rodei `base-indice.py`.

## Obras (script → arquivos)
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

## Ausentes confirmados
Paterio (nada de Rute em CC 8106); Beda autêntico; Angelomo, Cláudio de Turim e Bruno de Segni (sem comentário a Rute; Angelomo e Bruno de Asti só citam de passagem); Cassiodoro (só lista de livros); Hugo: sem nota sobre Rt 1–3; Isidoro/pseudo-Beda: nada de Rt 2–3; Ruperto: nada de Rt 2–4 em In Ruth; Cesário/Jerônimo (Onomástico): sem Rute. Rt 3 não tem comentário em Isidoro, Hugo, Ruperto, Caetano, Aurora, Jerônimo (só Rábano, Glossa, Lápide, Dionísio, Comestor, Ambrósio, sermão).

## Pistas (não cortadas), em `_pistas-lat-*.md`
Gerhoh (Liber de aedificio Dei c. LI), Tomás Cisterciense (Cantica), Mt 1 (Bruno de Asti, Anselmo de Laon, Pascásio, Ruperto Mt, Alcuíno, Aquino), Angelomo/pseudo-Jerônimo Quaest. Hebr./Hugo Regum/Haymo Hist. sacra, Damião (Collectanea V), Rábano (De universo, Paralipomena), Agostinho q. 44 (feixe esquecido, Rt 2), Jerônimo Ep. 62 e 71, Comestor (Dt 23,3). Não encontrado no Corpus: Tostado (Abulense), Lira, Serário (há Tostado e Lápide no archive.org, não baixados). Savonarola (Homiliae in Ruth, archive.org bub_gb_MzWLpK4KO88C, 1556) ficou de fora por ser excomungado; só como pista.

## Armadilhas
- Corte aproximado (campo «Cobre»): Comestor, sermão, Aurora (±2 linhas), Isidoro/pseudo-Beda (por §), `rabano-outras` e `outros` (janelas de linhas, não o capítulo), Ep. 53 (janela ±6).
- **Sobreposição com `modernos`**: `ambrosio-passagens-sobre-rute.md`, `jeronimo-passagens-sobre-rute.md` etc. (rt-mod-*) têm trechos das mesmas obras (Exp. Luc. col. 1602C; Comm. Is). Nomes de arquivo distintos; o principal pode dedupar.
- Lápide/Dionísio/Caetano: OCR do archive.org (páginas impressas estimadas ±3; folha = página + 8). Dionísio e Caetano: tipo do séc. XVI, conferir na imagem.
- Sermão LVI: «Sermones centum» (atribuídos a Hugo de São Vítor, autoria incerta, PL 177 a conferir). Aurora: PL sem volume.
- O Corpus Corporum tem busca de texto: `https://mlat.uzh.ch/php_modules/fulltext_search.php?&query=Booz&offset=0&limit=100&order_by=&index_type=s` (XML; por frase). Usei para achar obras com Rute (rascunho em `latinos/buscar.py`).

## Origem dos .txt (em `pesquisa/cache/rute/`)
Corpus Corporum (`cc_<idno>.txt`): 8896 Rábano Ruth; 8968 Glossa; 8488 pseudo-Beda; 11056 Hugo; 21433 e 8202 e 8215 Isidoro; 10873 Ruperto; 11575 Comestor; 11794 Aurora; 11103 sermão; 6965, 21369, 6977 Ambrósio; 7132 Jerônimo Epist.; 7312, 7393 Agostinho; 8913, 8897 Rábano; 9072 Haymo; 11043 Godofredo. Copiados de `cache/juizes/`: cc_8895…, `lapide_lyon_t2_djvu.txt`. Baixados: `dionisio_1552_djvu.txt` e `caetano_1533_djvu.txt` (archive.org). Vários `cc_*` e `lxx_*`, `nv-ruth.html` também vieram de outros grupos.
