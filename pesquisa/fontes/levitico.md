# Levítico: mapa das fontes (pré-pesquisa de 2026-12-07)

Mapa do Levítico (27 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo antes do primeiro capítulo (PR próprio,
branch `levitico-base`). Montado dos relatórios dos três grupos (latinos; gregos e orientais; passagens e modernos).

- **Onde estão os textos**: `levitico/<ccc>/base/<autor>-<obra>.md`; o índice de cada capítulo é `levitico/<ccc>/BASE.md`
  (`ferramentas/base-indice.py`). Em cada `base/`, os `_ausentes-<grupo>.md` e os `_pistas-<grupo>.md`.
- **Como refazer**: `systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-tudo.py`
  roda os 26 scripts `lv-*.py` e o `base-indice.py --todos`. Módulos comuns: `_levitico_comum.py` (Nova Vulgata e LXX do Levítico,
  palavras-chave `KW_LAT` dos 27 capítulos, gravação), `_levitico_lat.py` (corte por 4-gramas de Rábano, Ruperto e Hesíquio),
  `_levitico_gregos.py`, `_levitico_mod_passagens.py` (passagens por nota de Migne; também usado por `lv-lat-cesario.py` e
  `lv-lat-bruno.py`). Muitos `.txt` do cache foram copiados de `cache/exodo/` e `cache/josue/`; os scripts baixam o que faltar.
- **A pré-pesquisa só baixa e corta**: não traduz nem escolhe. Quase todos os cortes de obras longas são **aproximados**
  (dito no campo «Cobre»): conferir na fonte antes de citar.

## 1. Numeração

Nova Vulgata = hebraico. A Vulgata de Jerônimo, a Clementina e a Vetus Latina numeram Lv 5,20-26 como 6,1-7 e Lv 6,1-23 como
6,8-30 (o cap. VI da Vulgata vai, nos scripts, em Lv 5 e 6). A LXX da base (Rahlfs) já segue o hebraico; o latim de Procópio
(Clauser) segue a Vulgata e foi convertido à mão. Lápide, Bruno, Hugo, Agostinho, Beda (atribuído) e Rábano seguem a Vulgata: os scripts convertem.

## 2. Quantos textos por capítulo

524 textos (128 orientais), contados nos `BASE.md` (as pistas e a liturgia contam como fonte). Mais fracos: Lv 27 (13), Lv 3 (15), Lv 18 (16), Lv 2 (17), Lv 9 (17).
Nenhum capítulo órfão: Rábano, Lápide, Hesíquio e Bruno cobrem os 27.

| Lv | textos | orientais | | Lv | textos | orientais | | Lv | textos | orientais |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 23 | 6 | | 10 | 24 | 7 | | 19 | 22 | 4 |
| 2 | 17 | 5 | | 11 | 23 | 5 | | 20 | 19 | 4 |
| 3 | 15 | 5 | | 12 | 20 | 5 | | 21 | 18 | 4 |
| 4 | 21 | 5 | | 13 | 23 | 6 | | 22 | 18 | 6 |
| 5 | 20 | 5 | | 14 | 22 | 6 | | 23 | 22 | 5 |
| 6 | 18 | 6 | | 15 | 18 | 3 | | 24 | 17 | 5 |
| 7 | 20 | 4 | | 16 | 22 | 4 | | 25 | 20 | 6 |
| 8 | 20 | 4 | | 17 | 18 | 4 | | 26 | 18 | 4 |
| 9 | 17 | 2 | | 18 | 16 | 3 | | 27 | 13 | 5 |

## 3. Latinos

Scripts `lv-lat-*.py` (auxiliar `_levitico_lat.py`, cópia do `_exodo_lat.py`: corte por 4-gramas da NV). Referências da Vulgata/LXX convertidas (Vulg. 6,1-7 = NV 5,20-26; 6,8-30 = NV 6,1-23).

### Obras

| Obra | O que é e como se divide → Lv NV | Edição | Fonte | Script | base/ |
|---|---|---|---|---|---|
| **Orígenes**, *Homiliae in Leviticum* (Rufino) | 16 homilias (H1 Lv 1; H2 Lv 4; H3 Lv 5,1-19; H4 §§1–5 Lv 5,20-26 e §§6–10 Lv 6,1-16; H5 §§1–5 Lv 6,17-23 e §§6–12 Lv 7; H6 §1 Lv 7,23-27 e §§2–6 Lv 8; H7 §§1–3 Lv 10,8-15 e §§4–7 Lv 11; H8 §1 Lv 11, §§2–4 Lv 12, §§5–9 Lv 13, §§10–11 Lv 13,45–14; H9 e H10 Lv 16; H11 Lv 19,2 e 20; H12 Lv 21,10-15; H13 §1 Lv 23, §§2–6 Lv 24,1-9; H14 Lv 24,10-23; H15 Lv 25,29-34; H16 Lv 26). Corte por § (marcas «N.» do OCR) | GCS 29 (Baehrens 1920), pp. 280–507; PG 12 | archive.org `origenes-werke.-bd-6-1920` (`_djvu.txt`, linhas 21060–36324) | `lv-lat-origenes.py` | 19: Lv 1, 4–8, 10–14, 16, 19–21, 23–26 |
| **Santo Agostinho**, *Quaestiones in Heptateuchum* III (In Leviticum) | 94 questões, cada uma com a referência da Vulgata no começo; convertidas; questão com vários capítulos vai em todos | PL 34; CSEL 28/2 | Corpus Corporum 7312 | `lv-lat-agostinho.py` | 21: Lv 4–13, 15–22, 24–26 |
| **Santo Agostinho**, *Locutiones in Heptateuchum* III (de Levitico) | notas de gramática da Vetus Latina, uma por entrada «[Ib. V, 1.]» | PL 34; CSEL 28/1 | Corpus Corporum 7311 | `lv-lat-agostinho.py` | 25: Lv 1, 2, 4–26 |
| **Santo Isidoro**, *Quaestiones in VT*, In Leviticum | 17 capítulos alegóricos de título por assunto (I figuras das hóstias; II o fogo; III–V mel, sal, óleo; VI quatro oblações; VII juramento; VIII Nadab e Abiú; IX alimentos; X partos; XI lepra; XII sumo sacerdote; XIII sacerdotes defeituosos; XIV ablução de Aarão; XV pecado do sacerdote; XVI animais com defeito; XVII outras cerimônias); por título, aproximado | PL 83 | Corpus Corporum 21433 (linhas 5201–~6053) | `lv-lat-isidoro.py` | 13: Lv 1, 2, 4, 5, 8, 10–14, 21–23 |
| **Beda (atribuído)**, *Commentarii in Pentateuchum*, «Explanatio in tertium librum Mosis» | seções com cabeçalho «CAPUT n» (Vulgata): I–III, IV, V, VI (= NV 5,20–6,23), VII, VIII–IX, X…XV, XVI–XX, XXI…XXV; seção de vários capítulos vai inteira em cada um; Lv 26–27 sem trecho; autoria duvidosa | PL 91, 321–~356 | Corpus Corporum 8461 (linhas ~6697–7876) | `lv-lat-beda.py` | 25: Lv 1–25 |
| **Rábano Mauro**, *Expositiones in Leviticum* | 7 livros (L. I = Lv 1–5; II = 6–10; III = 11–12; IV = 13–14; V = 15–18; VI = 19–23; VII = 24–27), versículo a versículo em texto corrido; 4-gramas da NV + piso/teto por livro; capítulo nunca recua; ±6 linhas | PL 108, 245–586 | Corpus Corporum 8900 (18,7 mil linhas; achado por varredura: 8893 = Êxodo) | `lv-lat-rabano.py` | 27: Lv 1–27 |
| **Ruperto de Deutz**, *De Trinitate*, In Leviticum | 2 livros (I: 39 caps., Lv 1–8; II: 46 caps., Lv 8–27), leitura espiritual; método de Rábano | PL 167, 743–~836 | Corpus Corporum 10873 (linhas 30988–36215) | `lv-lat-ruperto.py` | 21: Lv 1–16, 18, 23, 25, 26, 27 |
| **Hugo de São Vítor**, *Adnotationes elucidatoriae in Pentateuchon*: In Leviticum | introdução geral (nome do livro, sacrifícios, pessoas, tempos, lugares; vai em Lv 1) + notas curtas [89]–[108] «(LEVIT. N)», uma ou duas por capítulo | PL 175, 75–~90 | Corpus Corporum 11054 (o mesmo do Êxodo) | `lv-lat-hugo.py` | 20: Lv 1–5, 7–9, 11, 14–20, 22, 23, 26, 27 |
| **Cornélio a Lápide**, *Commentaria in Leviticum* | 27 capítulos (Vulgata), cada um com SYNOPSIS CAPITIS e comentário versículo a versículo; o *Argumentum in Leviticum* vai em Lv 1; o cap. VI de Lápide (Vulg. 6,1-30 = NV 5,20–6,23) vai em Lv 6 e (junto com o V) em Lv 5 | ed. **Vivès** (Paris 1866-68), t. II (Levítico, Números, Deuteronômio) | archive.org `commentariainscr02lapi_0` (OCR, linhas 1546–30810) | `lv-lat-lapide.py` | 27: Lv 1–27 |
| **Paterius**, *Liber testimoniorum* III «De Testimoniis libri Levitici» (Gregório Magno) | 15 capítulos curtos «CAP. n.-- título» com excertos de Gregório (Moralia, Hom. in Ezech., Reg. past.): 1→Lv 1; 2–4→5; 5–6→6; 7→7 e 3; 8→7; 9–10→11; 11→13; 12→15; 13–14→19; 15→21 | PL 79, 753–~775 | Corpus Corporum 8106 | `lv-lat-paterio.py` | 10: Lv 1, 3, 5, 6, 7, 11, 13, 15, 19, 21 |
| **Hesíquio de Jerusalém**, *Commentarius in Leviticum* (só em latim) | 7 livros, versículo a versículo: cada bloco abre com «Vers. a-b. « citação da Vulgata »» (215 marcas); capítulo pelo lema (4-gramas da NV), nunca recua, com piso pelos «CAPUT n» de Migne; prefácio a Eutiquiano em Lv 1 | PG 93, 787–1180 | archive.org `patrologiaecursu93mignuoft` (PDF 84 MB, extraído por coordenadas; o PDF foi apagado, fica `pg93_hes_cols.txt`) | `lv-lat-hesiquio.py` | 27: Lv 1–27 |
| **São Bruno de Segni**, *Expositio in Pentateuchum*: In Leviticum | 27 capítulos (Vulgata); o VI = NV 5,20–6,23 (vai em 5 e 6); resume e passa ao sentido moral e alegórico | PL 164 | Corpus Corporum 21403 (o mesmo de Números; linhas 11767–16208) | `lv-lat-bruno.py` | 27: Lv 1–27 |
| **São Cesário de Arles** (pseudo-Agostinho), *Sermones suppositii* (PL 39, Appendix) | não há sermão sobre o Levítico: só parágrafos que o citam (notas de Migne «Levit. XIX, 2», «XXVI, 12»; palavras-chave), aproximado | PL 39 | Corpus Corporum 7338 (o mesmo do Êxodo) | `lv-lat-cesario.py` | 9: Lv 10, 11, 13, 15, 16, 17, 19, 23, 26 |

### Pistas / já cobertas por outro grupo
- **Ambrósio, Jerônimo, Agostinho (outras obras), Gregório Magno, Beda autêntico, Isidoro (outras), Tertuliano, Cipriano, Hilário, Leão** etc.: as passagens que citam o Levítico já estão cortadas nos scripts do grupo `modernos` (`lv-mod-ambrosio.py`, `lv-mod-jeronimo.py`, `lv-mod-agostinho.py`, `lv-mod-padres.py`); não repeti.
- Pistas minhas (não conferidas no texto) em `_pistas-latinos-*.md`: Agostinho (Contra Faustum, Civ. Dei, Sermões; em Lv 11, 12, 16, 17, 19, 25), Beda (In Lucam/Homilia sobre a purificação, Lv 12; De tabernaculo, Lv 16), Gregório (Moralia I, Reg. past. I, 11; Lv 1 e 21).
- Orígenes: *Selecta* e fragmentos gregos em Lv ficam com o grupo `gregos` (`lv-gregos-origenes.py`).
- Não existe pseudo-Beda dialogado (*Quaestiones super Leviticum*) nem Beda autêntico contínuo ao Levítico; Alcuíno, Walafrido (*Glossa ordinaria*, PL 113), Pedro Lombardo e Lira (*Postilla*) não foram baixados (Walafrido e Lira ficam como sugestão para outra rodada; Tomás está em `lv-mod-suma.py`).

### Armadilhas
- **Orígenes (OCR da GCS 29)**: os títulos «HOMILIA …» saem com numeral errado («HOMILIA I.» no lugar da II; «VL»; «XIll»; a H15 sai como «XV» duas vezes); o OCR **repete páginas inteiras** (a mesma página duas vezes seguidas, 50–80 linhas depois): o script tira linhas longas repetidas dentro de cada homilia. Os § 6–12 da H5 e vários da H8 não foram achados pelo OCR (marcas «N.» faltando): os cortes usados são só os § conferidos pelas referências «Lev. N, v» do aparato. Cita Vetus Latina/LXX (numeração 5,20–26 = 6,1-7).
- **Agostinho**: a Quaest. XII sai sem ponto («XII [Ib. VI, 12.]»); a I é «QUAEST. I. [LEVIT. cap. V, V\ 1.]» (o «V\» é «v.» do OCR); «[In. XXI, 12.]» = «Ib.»; nas Locutiones, «[Ib. XV, 16.]» (entre V,3 e VI,9) é Lv 5,15-16 e «[Ib. 32.]» depois de VI,17 é Lv 7,2; a numeração é a da Vulgata (Vulg. VI = NV 5,20–6,23).
- **Isidoro**: corte só por título/assunto (aproximado nos caps. II, VI, XI, XIV, XVII); só 17 capítulos (Lv 3, 6, 7, 9, 15–20, 24–27 sem trecho).
- **Beda (atribuído)**: os cabeçalhos «CAPP. I-III», «VIII, IX» e «XVI-XX» cobrem vários capítulos: a seção vai **inteira em cada um** (Lv 17–20 recebem o mesmo texto de ~80 linhas); a seção «XXV» é a última (Lv 26–27 sem trecho). Autoria duvidosa: citar só «atribuído».
- **Rábano**: as 7 divisões em livros são só limites; o capítulo nunca recua (um comentário ao fim de um capítulo pode entrar no seguinte; ±6 linhas). Só 1 nota-âncora «(Levit. N)» acionada; o corte depende dos 4-gramas.
- **Ruperto**: sem trecho em Lv 17, 19–22, 24 (Ruperto pula; capítulo curto < 30 linhas foi anexado ao anterior no método do Êxodo, mas aqui Lv 9 (48 linhas), 12, 15, 18, 26 são trechos curtos). Aproximado.
- **Hugo**: só tem notas por capítulo (uma por capítulo, às vezes duas); Lv 6, 10, 12, 13, 21, 24, 25 sem nota; a nota [94] «(LEVIT. VI)» foi posta em Lv 5 (= Vulg. 6,1-7); a [108] «XXVI. XXVII.» vai em 26 e 27.
- **Lápide**: OCR do t. II (Vivès) estropia «æ» e mistura notas marginais; o cabeçalho de página lê mal o número («pp. ?–?» em alguns capítulos, sem estimativa). O cap. VI de Lápide vem inteiro em Lv 5 e 6 (junto com o V em Lv 5).
- **Paterius**: antologia de Gregório (o autor do texto é Gregório; a seleção, de Paterius); as notas de Migne dizem a obra de origem.
- **Hesíquio**: o `_djvu.txt` do archive.org vem com as duas colunas da PG **misturadas linha a linha**: por isso o texto foi extraído do PDF por coordenada de palavra (`pdftotext -bbox`, divisão pelo meio da página; cabeçalhos de página y<30 fora). O OCR lê «Vers.» como «Vrens./Vgns./Vins./Vrns.», e «CAPUT» com numerais errados (ΗΠ = III, ΣΙ = XII, XXY = XXV; falta o XIV); as notas de rodapé de Migne ficam misturadas. A obra só existe em latim (o grego se perdeu). A cópia local do texto é `pesquisa/cache/levitico/pg93_hes_cols.txt` (2,4 MB, no cache, fora do git): se faltar, o script baixa o PDF de 84 MB (um por vez), extrai e apaga.
- **Cesário**: não há sermão sobre o Levítico; trechos por palavra-chave são aproximados e podem ser só alusões.
- **Corpus Corporum**: baixa por `php_modules/download.php?idno=N&type=file-txt`; ids achados por varredura: 8900 = Rábano, Expositiones in Leviticum; 21403 = Bruno de Segni, Pentateuco; 8461 = Beda atribuído (Êxodo, Levítico, Números, Deuteronômio no mesmo texto). Os textos 7311, 7312, 8106, 8461, 8893, 10873, 11054, 21433, 7338 e a GCS 29 foram copiados do cache do Êxodo, com `C.baixar` como reserva nos scripts (Origenes, Lápide, Hesíquio baixam sozinhos se faltar).
- Os scripts `lv-lat-cesario.py` e `lv-lat-bruno.py` importam `_levitico_mod_passagens.py` (auxiliar do grupo modernos, só leitura; rodar depois dele existir).

## 4. Gregos e orientais

Scripts em `pesquisa/ferramentas/base/` (ordem no `lv-tudo.py`); módulo novo `_levitico_gregos.py`.
Numeração: a LXX da base (Rahlfs, eliranwong) usa a numeração do hebraico (5,26 e 6,23 versículos), por isso `C.pontuar` serve sem conversão; já o latim de Procópio
(lemas de Clauser) segue a Vulgata/LXX (6,1-7 = NV 5,20-26; 6,8-30 = NV 6,1-23) e foi convertido à mão.

### Obras

| Obra | O que é e como se divide → Lv NV | Edição | Fonte | Script | base/ |
|---|---|---|---|---|---|
| **Teodoreto de Ciro**, *Quaestiones in Octateuchum*: In Leviticum | 38 perguntas (tabela abaixo); a I (razão dos sacrifícios) entra inteira em Lv 1–4 | PG 80, 297 ss.; o PDF segue Fernández Marcos–Sáenz-Badillos 1979 (sem colunas: **citação curta**) | khazarzar `Theodoretus of Cyrrhus_PG 80-84/Quaestiones in Octateuchum.pdf` | `lv-gregos-teodoreto.py` | 26: Lv 1–8, 10–27 (menos 9) |
| **São Cirilo de Alexandria**, *Glaphyra in Leviticum* | 4 partes: sacrifícios (o texto inteiro cortado por pontuação LXX em Lv 1–2 / 3 / 6 / 17), purificação do leproso (14,1-32), a Sinagoga e a lepra da casa (14,33 ss.), o Dia da Expiação (16) | PG 69, 539–590 (colunas pelos marcadores «69.NNN») | khazarzar `Cyril of Alexandria_PG 68-77/Glaphyra in Pentateuchum.pdf` | `lv-gregos-cirilo.py` | 7: Lv 1, 2, 3, 6, 14, 16, 17 |
| **São Cirilo de Alexandria**, *De adoratione* (falas que citam o Levítico) | falas {ΚΥΡ.}/{ΠΑΛΛ.} com ≥ 12 4-gramas da LXX e ≥ 40% do mais citado: **aproximado** (pode misturar paralelos do Êx, Nm e Dt) | PG 68, 133–1125 | mesmo site, `De adoratione et cultu in spiritu et veritate.pdf` | `lv-gregos-cirilo.py` | 25: Lv 1–15, 17, 19–27 (menos 16 e 18) |
| **Procópio de Gaza**, *Commentarii in Octateuchum*: In Leviticum | catena com o latim de Clauser; **fronteiras (BORDAS) lidas à mão** nos lemas latinos; Lv 13 e 14 em dois trechos cada (Procópio trata 14,1-32 antes de 13,47-59); o prólogo vai em Lv 1 | PG 87/1, 691–794 (colunas estimadas) | https://archive.org/details/patrologiaecurs267unkngoog (OCR, linhas 41945–47448) | `lv-gregos-procopio.py` | 27: Lv 1–27 |
| **Orígenes** (grego), *Selecta*, *Adnotationes* in Leviticum + fragmentos gregos das *Homiliae in Leviticum* | Selecta cortada à mão por lemas (Lv 1; 4; 5; 6; 10; 11; 13; 14); Adnotationes em Lv 4, 12, 13, 23, 27 (pelo marcador «ΚΕΦ.») + o trecho sobre a lepra (13); Homiliae: pp. 332–334 (prólogo, Lv 1), 395 (Lv 12), 402–409 (Lv 13), 409–416 (Lv 14) | PG 12, 397–405; PG 17, 17–22; GCS 29, pp. 332–416 | khazarzar `Origenes_PG 11-17/` (Adnotationes, Homiliae, Selecta in Leviticum) | `lv-gregos-origenes.py` | 11: Lv 1, 4, 5, 6, 10–14, 23, 27 |
| **Santo Efrém**, *Explanatio in Leviticum* | comentário em siríaco, latim de Assemani (resumo, sem versículos); curto e seletivo; faixas de linha lidas à mão (OVERRIDES) + palavras-chave: **aproximado**; a ordem do OCR de colunas troca trechos | Assemani, Opera Syriaca et Latina I, Roma 1737, pp. ~250–285 (estimadas) | https://archive.org/details/assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1 (OCR, linhas 44612–47009) | `lv-orientais-efrem.py` | 22: Lv 1–8, 10–14, 16, 18–24, 26 |
| **Afraates** e outros siríacos pelo Digital Syriac Corpus | busca por 4-gramas da Peshitta do Levítico (ETCBC); só blocos com ≥ 2 versículos do capítulo; Afraates (Dem. 2, 4, 12, 14, 19, 20), Liber Graduum (Memra 22), Tito de Bostra, João Solitário | Parisot, PS I (1894) etc. | https://syriaccorpus.org/<n> | `lv-ori-siriaco.py gravar` | 10 arquivos em 6 capítulos (Lv 10, 13, 22, 24, 25, 27) |
| **Pistas gregas** (só referência) | Pseudo-Barnabé, Justino, Crisóstomo, Basílio, Gregório de Nissa e de Nazianzo, Clemente, Atanásio, Epifânio, Eusébio, Hesíquio, Isidoro de Pelúsio, Cirilo | de memória, a CONFERIR | — | `lv-gregos-pistas.py` | `_pistas-gregos-pistas.md` em 20 capítulos |

### Correspondências

#### Teodoreto, *Quaestiones in Leviticum* (pergunta → Lv NV)
I (os sacrifícios) → 1–4 · II → 5 · III–V → 6 · VI–VII → 7 · VIII (unção do ouvido, mão e pé) → 8 · IX–X (fogo estranho, vinho) → 10 · XI–XIII → 11 · XIV → 12 · XV–XVIII (lepra; XVIII também a casa) → 13 (XVIII também 14) · XIX → 14 · XX–XXI → 15 · XXII → 16 · XXIII → 17 · XXIV–XXVI → 18 · XXVII–XXVIII → 19 · XXIX (ventríloquo) → 19, 20 · XXX → 21 · XXXI → 22 · XXXII → 23 · XXXIII–XXXIV → 24 · XXXV → 25 · XXXVI–XXXVII → 26 · XXXVIII → 27. Nenhuma pergunta sobre Lv 9. Lidas pelo conteúdo, conferidas em parte pela pontuação LXX (impressa no log do script).

#### Cirilo, *Glaphyra in Leviticum* (parte → Lv NV; PG 69)
a Paixão e os sacrifícios (539–548): abertura → 1, 2 · o sacrifício de comunhão, gordura e rins → 3 · o sacrifício pelo pecado e a parte dos sacerdotes → 6 · o sangue e a gordura → 17 · «Περὶ τοῦ καθαρισμοῦ τῆς λέπρας» (c. 553–561) → 14 · «Περὶ τῆς τῶν Ἰουδαίων Συναγωγῆς» (c. 564–585 aprox.) → 14 · «Περὶ τοῦ μὴ εἰσέρχεσθαι τὸν Ἀαρὼν διὰ παντός» (c. 584–590) → 16. O livro não trata 4–5, 7–13, 15, 18–27.

#### Procópio, *In Leviticum* (linha do OCR → Lv NV; linhas 1-based do grep)
41945 → 1 (prólogo e 1) · 42434 → 2 · 42641 → 3 · 42691 → 4 · 42894 → 5 · 43152 → 6 · 43192 → 7 · 43328 → 8 · 43412 → 9 · 43532 → 10 · 43820 → 11 · 44002 → 12 · 44093 → 13 · 44437 → 14 (a purificação) · 44601 → 13 (as roupas, 13,47 ss.) · 44630 → 14 (a casa) · 44735 → 15 · 44772 → 16 · 44862 → 17 · 45075 → 18 · 45190 → 19 · 45888 → 20 · 46158 → 21 · 46235 → 22 · 46432 → 23 · 46623 → 24 · 46789 → 25 · 47125 → 26 · 47180 → 27 (fim na linha 47448; Números começa em 47449).

#### Orígenes grego, Selecta (lemas) e fragmentos
Selecta: «Καὶ ἀνεκάλεσε Μωϋσῆν» e o sentido dos sacrifícios → 1 · «Ἐὰν δὲ ψυχὴ μία ἁμάρτῃ ἀκουσίως» → 4 · «Ἡ ψυχὴ ἐκείνη ἥτις ἐὰν ἅψηται» → 5 · «Πᾶς ὃς ἐὰν ἅψηται αὐτῶν ἁγιασθήσεται» → 6 · «Καὶ οὐ μὴ ἀποθάνητε», Nadab e Abiú → 10 · «Ταῦτα τὰ κτήνη ἃ φάγεσθε» → 11 · «Ἀνθρώπῳ ἐάν τινι γένηται ἐν δέρματι» → 13 · «Καὶ σφάξουσι τὸ ὀρνίθιον» → 14.

### Armadilhas

- **Teodoreto (PDF do khazarzar)**: edição moderna de 1979, sem colunas da PG: citação curta; números soltos no texto (154–190) são páginas. A pergunta I é geral e entra inteira em 1–4 (cortar).
- **Cirilo, *Glaphyra***: o PDF é o Pentateuco todo; o Levítico vai de «ΓΛΑΦΥΡΩΝ ΕΙΣ ΤΟ ΛΕΥΙΤΙΚΟΝ ΒΙΒΛΙΟΝ» à do livro dos Números (69.540–589); só 4 partes. A divisão da 1.ª parte (sacrifícios) é pelos 4-gramas da LXX e pode errar uma unidade (~900 caracteres).
- **Cirilo, *De adoratione***: falas que citam o Levítico junto com Êxodo e Números (tabernáculo, sacrifícios): a pontuação pela LXX do Lv confunde paralelos (Lv 1–7 × Êx 29; Lv 23 × Nm 28–29). Conferir antes de citar.
- **Procópio**: OCR com grego quebrado e latim legível; as marcas «[V, 17.]» de Clauser só aparecem em ~25 lemas e seguem a numeração LXX/Vulgata. O lema da maioria dos blocos é apenas «etc.»; **Procópio não é monotônico em Lv 13–14**. Colunas estimadas (691–794).
- **Orígenes grego**: escólios de cadeia (atribuição incerta); as Homiliae gregas são fragmentos de Hom. Lev. (a homilia de cada um não foi conferida); o texto completo é o latim de Rufino (grupo latinos).
- **Efrém**: «s longo» no OCR; o siríaco sai como lixo; o latim de Assemani é paráfrase curta; a ordem do OCR por colunas mistura trechos (p. ex. Lv 5 antes de Lv 2); faltam, no OCR ou no comentário, Lv 9, 15, 17, 25 e 27. O Efrém do corpus (Digital Syriac Corpus) pode ser outro texto.
- **Siríaco do corpus**: resultado de máquina; falso positivo (Lv × Dt/Nm/Sl). **Joseph Hazzaya** (Igreja do Oriente) foi desviado para pista. Dionísio bar Salibi, *Literal Commentary on Leviticus* (corpus nº 230) comenta o livro inteiro, mas está fora da comunhão: **só pista, não vai ao site** (o mesmo para Isho`dad, bar Koni, Narsai, Filoxeno, Moshe bar Kepha, Gregório bar Hebreu). Afraates e Tito de Bostra: em comunhão (ou anteriores à ruptura). *Liber Graduum* («Book of Steps», Memra 22): tratado como em Êx (texto anônimo). João Solitário (Dialogue on the Soul): anterior a Calcedônia, mas a conferir antes de usar.
- **Hesíquio de Jerusalém** (*Interpretatio in Leviticum*, PG 93, 787–1180) existe só em latim e não está no khazarzar: coberto, se for o caso, pelo grupo dos latinos; aqui só pista.
- **LXX × NV**: a base LXX já usa a numeração hebraica; o latim e os Padres antigos (Vulgata/LXX) usam 6,1-7 = 5,20-26. Para Procópio, a conversão foi lida à mão.

## 5. Passagens dos Padres latinos e pistas modernas

### Scripts
Sem argumentos, qualquer ordem (cada um usa grupo/arquivos próprios); ordem no `lv-tudo.py`. Módulos: `_levitico_mod_passagens.py` (passagens por nota de Migne «(Levit. N, v)»/«(Lev. N, v)» e palavra-chave; Vulgata 6,1-7 → NV 5,20-26 e 6,8-30 → NV 6,1-23; `REGRAS` = regex latinos dos 27 capítulos; `rodar()`) e `_levitico_comum.py`.
1. `lv-mod-pistas.py` (cache `cache/levitico/modernos/{catecismo,liturgia,do,papas}`, copiado de `cache/josue/modernos`; os papas foram baixados à parte do vatican.va, ver armadilhas). `--ver N` mostra o capítulo N; `baixar` baixa só Catecismo e tabelas do Lecionário.
2. `lv-mod-escriva.py` · 3. `lv-mod-suma.py` (84 páginas do Corpus Thomisticum, ~4 min de download na 1ª vez) · 4. `lv-mod-ambrosio.py` · 5. `lv-mod-jeronimo.py` · 6. `lv-mod-agostinho.py` · 7. `lv-mod-padres.py`.
Os textos do Corpus Corporum (`cc_<idno>.txt`) são copiados do cache dos outros livros (`~/Geremias/Software MEU/taioe/biblia/pesquisa/cache/*/`, só leitura) ou baixados.

### Obras
| Obra | O que é e como se divide → Lv NV | Edição | Fonte | Script | base/ |
|---|---|---|---|---|---|
| **Liturgia** (Lecionário da Missa 1981, Ofício das Leituras) | Missa: Lv 13,1-2.44-46 (6º dom. TC B), 19,1-2.17-18 (7º dom. TC A), 19,1-2.11-18 (2ª fer. 1ª sem. Quar.), 23,1.4-11.15-16.27.34b-37 (6ª 17ª sem. TC, ano I), 25,1.8-17 (sáb. 17ª sem. TC, ano I); Ofício das Leituras: Lv 19,1-18.31-37 (3ª 4ª sem. Quar.) e outros (Lv 8, 9, 16); só tabela e links, sem texto | Lecionário 1981; LoH 1971 | catholic-resources.org (Felix Just); Palavra do Dia: vaticannews.va (5 links conferidos: trazem o Lv do dia) | `lv-mod-pistas.py` | `liturgia.md` em Lv 8, 9, 13, 16, 19, 23, 25 |
| Catecismo (CIC, pt-PT) | 12 pares (§, capítulo): §§ 433, 436, 613, 1539 (Lv 8; 16), 1807, 2055, 2434, 2811 (Lv 19), 2260 (17,14), 2388 (18,7-20), 2550 (26,12), 2813 (citado «Lv 14,44», a conferir); só pista (direito autoral) | CIC vatican.va | vatican.va/archive/cathechism_po | `lv-mod-pistas.py` | `_pistas-modernos.md` em Lv 8, 14, 16, 17, 18, 19, 26 |
| Papas e Concílio | 15 documentos varridos por «Lv N,v»/«Levítico» (vatican.va, pt): Bento XVI, *Deus caritas est* § 1 (Lv 19,18) e *Verbum Domini* § 77 (Lv 11,44; 19,2); João Paulo II, *Tertio millennio adveniente* §§ 12, 13, 51 (jubileu, Lv 25), *Veritatis splendor* §§ 10, 115 (Lv 19,2; 26,12), *Evangelium vitae* §§ 25, 40, 94 (Lv 17,11; 19,18; 19,3); Francisco, *Laudato si’* §§ 67, 71 (Lv 25; 19,9-10), *Fratelli tutti* §§ 59, 61 (Lv 19,18; 19,33-34), *Gaudete et exsultate* §§ 10, 103, *Evangelii gaudium* § 197 (Lv 5,7); Leão XIV, *Dilexi te* §§ 20, 24–25 (Lv 12,8; 19,18) | vatican.va | | `lv-mod-pistas.py` | pistas em Lv 5, 11, 12, 17, 19, 25, 26 |
| Missal antigo e Breviário (Divinum Officium) | Missa: Lv 19,1-2.11-19.25 (4ª fer. 5ª sem. Quar.), Lv 23,9-11.15-17.21 e 26,3-12 (sáb. Têmporas de Pentecostes), Lv 23,26-32 e 39-43 (sáb. Têmporas de setembro); Matinas de 2/2: Lv 12,1-5 e 6-8 | | cache de Josué (`modernos/do`) | `lv-mod-pistas.py` | pistas em 12, 19, 21, 23, 26 |
| **Tomás de Aquino**, *Suma teológica* | Toda a Suma varrida por «Levit. N» (94 peças): I-II qq. 102–103 (as cerimônias da Lei antiga) cortadas **por peça** (objeção, sed contra, corpo, resposta) pelo capítulo citado, em latim e, em inglês (New Advent, 1920, domínio público), por parágrafo; as outras (I-II qq. 77, 98–108; II-II; III) só pistas | Corpus Thomisticum (latim; direitos da edição a conferir) e New Advent | corpusthomisticum.org/sthNNNN.html; newadvent.org/summa/2102.htm, 2103.htm | `lv-mod-suma.py` | `tomas-suma-i-ii-q102-103.md` (Lv 1, 4, 7, 8, 10, 11, 14, 16, 19, 20, 21); `…-en.md` (Lv 1, 4, 7–10, 12, 14, 16, 17, 19–21, 23); `_pistas-modernos-suma.md` em 23 caps |
| Escrivá | índice bíblico: Lv 6,12 (Cartas II, Carta 6, n. 10), Lv 22,20 (Amigos de Deus 55); mais 25 pontos do corpus por palavra-chave em espanhol (leproso, jubileu, «sede santos»…), só indício de tema | escriva.org | `pesquisa/fontes/escriva-indice.md` e corpus `cache/base/escriva` | `lv-mod-escriva.py` | `_pistas-modernos-escriva.md` em 8 caps |
| **Santo Ambrósio** (passagens) | sem comentário; 21 obras (Expositio in Lucam, Expositio Ps. 118, Epistolae, De Cain, De officiis, De Tobia, De sacramentis, Hexaemeron…), por nota de Migne e palavra-chave | PL 14–16 | Corpus Corporum (idnos no script) | `lv-mod-ambrosio.py` | `ambrosio-passagens-sobre-o-levitico.md` em 20 caps (1, 6, 7, 9–20, 23–27) |
| **São Jerônimo** (passagens) | sem comentário ao Lv; 23 obras (Epistolae, Comentários a Isaías, Ezequiel, Mateus, profetas menores, Paulo, Contra Pelagianos…) | PL 22–26 | Corpus Corporum | `lv-mod-jeronimo.py` | `jeronimo-passagens-sobre-o-levitico.md` em 24 caps (todos menos 3, 6, 27) |
| **Santo Agostinho** (outras obras) | 27 obras (Contra Faustum, De civ. Dei, Enarrationes, Tract. in Io., Sermões, Cartas, Opus imperfectum, anti-donatistas, pseudo-Agostinho: Breviarium in Ps., Quaestiones V. et N.T., Sermones suppositii); *Quaestiones in Heptateuchum* é do grupo dos latinos | PL 33–45 | Corpus Corporum | `lv-mod-agostinho.py` | `agostinho-passagens-sobre-o-levitico.md` em 22 caps (1–5, 9–20, 22–26) |
| **Outros Padres** | Tertuliano (Adv. Marcionem, De pudicitia…), Cipriano (Testimonia), Hilário (Tr. super psalmos), Zeno, Cromácio, Gaudêncio, Cassiano, Leão Magno, Crisólogo, Salviano, Gregório Magno (Moralia, Hom. Ev., Hom. Ez., Reg. past.), Beda (Hom., In Lucam, In Ioannem), Isidoro (De eccl. officiis), Alcuíno: 36 obras | PL (vols. no rótulo de cada trecho) | Corpus Corporum | `lv-mod-padres.py` | `padres-passagens-sobre-o-levitico.md` em 27 caps |

### Correspondências
- **Numeração**: notas de Migne e a Suma citam a Vulgata; `converter()` põe Vulgata 6,1-7 em NV 5 e 6,8-30 em NV 6. A Suma cita «Levit. VI» sem versículo: vai para NV 6 (conferir).
- **Palavras-chave** (`REGRAS` em `_levitico_mod_passagens.py`): 13 → `lepra/leprosus`; 14 → «ostende te sacerdoti», pássaros, cedro; 16 → bode emissário, Azazel, dia da expiação; 19 → «diliges proximum», «sancti estote»; 23 → feixe, Pentecostes, tendas; 25 → jubileu. Ruído conhecido: Lv 13 e 19 (lepra e amor ao próximo aparecem em todo lugar, via Evangelhos).

### Armadilhas
- Corte APROXIMADO: cada trecho é o parágrafo da nota de Migne ou da palavra-chave (≤ 3500 caracteres), com o bloco de notas; o capítulo atribuído pode errar. «achado por nota de Migne» é o mais seguro; «palavra-chave» exige conferência. Máximo de 3–4 trechos por (obra, capítulo).
- Notas de Migne só pegam a 1ª referência de cada parêntese («(Levit. XVI, 8; Num. …)»); referências sem «Levit./Lev.» escapam.
- A Suma do Corpus Thomisticum só traz «Levit. N» sem versículo; I-II qq. 102–103 também citam o Levítico sem nomeá-lo («sicut dicitur in lege»): essas peças não entram. O latim do Corpus Thomisticum é edição Marietti/Busa: conferir os direitos antes de levar ao site; o inglês de New Advent é domínio público.
- Catecismo, papas e Escrivá têm direito autoral: só números de parágrafo e links; os papas foram conferidos por script (busca do vatican.va por «Lv»/«Levítico»), sem leitura integral.
- Documentos conciliares (LG, DV, GS, SC, PO), *Centesimus annus*, *Novo millennio ineunte*, *Misericordiae vultus*, *Amoris laetitia* e *Sacramentum caritatis* não citam o Levítico pela sigla «Lv».
- Palavra do Dia (Vatican News): conferidas só as 5 datas acima (2023 a 2025).
- Boaventura, Francisco de Sales, Newman, Afonso, Bossuet, Belarmino: nenhuma passagem localizada com endereço; nada fabricado.

### Só pista (não cortado)
- Bula *Incarnationis mysterium* (JPII 1998; Lv 25) e *Spes non confundit* (Francisco 2024; Jubileu): a página testada deu 404; Mediator Dei, Mystici corporis: sem página em português; audiências, Angelus e homilias dos papas sobre Lv 16, 19 e 25 (jubileu 2000 e 2025): conferir à mão.
- Cesário de Arles (Morin, CCSL 103; a Lv aparece nos Sermões 95–106?) e Orígenes (homilias): grupo dos latinos.
- Boaventura, *Breviloquium* e *Collationes in Hexaemeron* (Quaracchi): citam Lv 16 e 25; sem endereço fixado.
