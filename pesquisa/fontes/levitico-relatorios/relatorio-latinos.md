# Relatório do grupo latinos: pré-pesquisa do Levítico (2026-12-07)

Scripts em `pesquisa/ferramentas/base/lv-lat-*.py` (mais o auxiliar `_levitico_lat.py`, cópia do `_exodo_lat.py`: corte por 4-gramas da NV, N=27). Ordem de execução: `lv-tudo-latinos.txt`.
Numeração: NV = hebraico; as referências dos Padres (Vulgata/LXX) foram convertidas (Vulg. 6,1-7 = NV 5,20-26; 6,8-30 = NV 6,1-23).
Nada rodado em segundo plano nem por subagente; sem commit.

## 3. Latinos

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

## Armadilhas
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

## Contagem de arquivos por capítulo (só do grupo latinos; arquivos `.md` de obra em `levitico/<ccc>/base/`)

| Lv | n | | Lv | n | | Lv | n |
|---|---|---|---|---|---|---|---|
| 1 | 11 | | 10 | 11 | | 19 | 11 |
| 2 | 9 | | 11 | 13 | | 20 | 9 |
| 3 | 8 | | 12 | 10 | | 21 | 10 |
| 4 | 11 | | 13 | 12 | | 22 | 9 |
| 5 | 12 | | 14 | 10 | | 23 | 11 |
| 6 | 10 | | 15 | 11 | | 24 | 8 |
| 7 | 11 | | 16 | 11 | | 25 | 9 |
| 8 | 11 | | 17 | 9 | | 26 | 10 |
| 9 | 9 | | 18 | 9 | | 27 | 6 |

Total: 12 scripts (mais `_levitico_lat.py`), 13 obras (as 2 de Agostinho contadas à parte) = **271 arquivos** (nenhum capítulo com menos de 6). Sem capítulo órfão. Mais `_ausentes-latinos-*.md` e `_pistas-latinos-*.md` gravados por `C.ausente`/`C.pista`.
