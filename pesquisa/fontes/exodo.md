# Êxodo: mapa das fontes (pré-pesquisa de 2026-12-04)

Mapa do Êxodo (40 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo antes do primeiro capítulo (PR próprio,
branch `exodo-base`). Montado dos relatórios dos três grupos (latinos; gregos e orientais; passagens e modernos).

- **Onde estão os textos**: `exodo/<ccc>/base/<autor>-<obra>.md`; o índice de cada capítulo é `exodo/<ccc>/BASE.md`
  (`ferramentas/base-indice.py`). Em cada `base/`, os `_ausentes-<grupo>.md` e os `_pistas-<grupo>.md`.
- **Como refazer**: `systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ex-tudo.py`
  roda os 23 scripts `ex-*.py` e o `base-indice.py --todos`. Módulos comuns: `_exodo_comum.py` (Nova Vulgata e LXX do Êxodo,
  palavras-chave dos 40 capítulos, gravação), `_exodo_lat.py` (corte por 4-gramas de Rábano e Ruperto), `_exodo_gregos.py`
  (pontuação pela LXX convertida à NV), `_exodo_mod_passagens.py` (passagens por nota de Migne). Alguns `.txt` do cache foram
  copiados de `cache/josue/` (Cirilo *De adoratione*, Nissa, Procópio, Efrém, Catecismo e Lecionário); num cache limpo, rodar
  antes `ex-mod-pistas.py baixar`.
- **A pré-pesquisa só baixa e corta**: não traduz nem escolhe. Quase todos os cortes de obras longas são **aproximados**
  (dito no campo «Cobre»): conferir na fonte antes de citar.

## 1. Numeração

Nova Vulgata = hebraico. A Vulgata de Jerônimo, a Clementina, a Vetus Latina e a LXX numeram Êx 7,26-29 como 8,1-4; 8,1-28 como
8,5-32; 21,37 como 22,1; 22,1-30 como 22,2-31. A LXX põe Êx 35–40 noutra ordem (os scripts gregos não convertem esses
capítulos). Lápide, Hugo, Agostinho e Rábano seguem a Vulgata: os scripts convertem.

## 2. Quantos textos por capítulo

742 textos (221 orientais), contados nos `BASE.md` (as pistas e a liturgia contam como fonte). Mais fracos: Êx 37 (4), Êx 39 (4), Êx 36 (6), Êx 38 (7), Êx 40 (11), Êx 29 (12).

| Êx | textos | orientais | | Êx | textos | orientais | | Êx | textos | orientais | | Êx | textos | orientais |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 24 | 6 | | 11 | 16 | 4 | | 21 | 21 | 8 | | 31 | 15 | 6 |
| 2 | 22 | 6 | | 12 | 27 | 10 | | 22 | 16 | 5 | | 32 | 24 | 9 |
| 3 | 28 | 11 | | 13 | 24 | 8 | | 23 | 16 | 7 | | 33 | 17 | 3 |
| 4 | 24 | 8 | | 14 | 23 | 6 | | 24 | 18 | 5 | | 34 | 17 | 4 |
| 5 | 20 | 6 | | 15 | 25 | 7 | | 25 | 20 | 6 | | 35 | 14 | 3 |
| 6 | 17 | 7 | | 16 | 27 | 9 | | 26 | 18 | 5 | | 36 | 6 | 0 |
| 7 | 23 | 6 | | 17 | 28 | 10 | | 27 | 18 | 5 | | 37 | 4 | 0 |
| 8 | 18 | 4 | | 18 | 18 | 4 | | 28 | 21 | 5 | | 38 | 7 | 1 |
| 9 | 17 | 5 | | 19 | 24 | 8 | | 29 | 12 | 4 | | 39 | 4 | 0 |
| 10 | 19 | 4 | | 20 | 24 | 8 | | 30 | 15 | 3 | | 40 | 11 | 5 |

## 3. Latinos

### Obras

| Obra | O que é e como se divide → Êx NV | Edição | Fonte | Script | base/ |
|---|---|---|---|---|---|
| **Orígenes**, *Homiliae in Exodum* (Rufino) | 13 homilias (tabela 4.1); H4 (dez pragas) e H9 (tabernáculo) postas inteiras em cada capítulo de 7–12 e 25–30 (aproximado) | GCS 29 (Baehrens 1920), pp. ~145–285; PG 12 | https://archive.org/details/origenes-werke.-bd-6-1920 (OCR `_djvu.txt`, linhas ~11745–21060) | `ex-lat-origenes.py` | 26: Êx 1, 2, 4, 5, 7–12, 14–21, 25–30, 34, 35 |
| **Santo Agostinho**, *Quaestiones in Heptateuchum* II (In Exodum) | 176 questões + a q. 177 «De tabernaculo» (texto contínuo por seção); q. → Êx pela referência da Vulgata convertida (tabela 4.2) | PL 34, 597 ss.; CSEL 28/2 | Corpus Corporum 7312 | `ex-lat-agostinho.py` | 38: tudo menos Êx 37 e 39 |
| **Santo Agostinho**, *Locutiones in Heptateuchum* II (de Exodo) | notas de gramática da Vetus Latina; entradas «[Ib. IV, 10.]»; sem capítulo continua no último citado | PL 34, 501 ss.; CSEL 28/1 | Corpus Corporum 7311 | `ex-lat-agostinho.py` | 35 |
| Agostinho em outras obras (só pistas) | *Contra Faustum* XXII, 60 ss. (Êx 2,12); *De doctr. christ.* II, 40, 60 (vasos dos egípcios); Sermões 8 e 9 (dez pragas × dez mandamentos); Ep. 55 (Páscoa); *Contra mendacium* (parteiras) | PL 33–42 | — (não conferidos) | `ex-lat-agostinho.py` | `_pistas-latinos-agostinho.md` em Êx 1, 2, 3, 7–12, 20 |
| **Santo Isidoro**, *Quaestiones in VT*, In Exodum | 59 capítulos alegóricos, de título por assunto, em ordem do Êxodo; corte por título (tabela 4.3); aproximado nos caps. X, XIII, XIV, XVII, XXX, XXXI, XLI, XLVII | PL 83, 287–~320 | Corpus Corporum 21433 (linhas ~3426–5016) | `ex-lat-isidoro.py` | 32 |
| **pseudo-Beda**, *Quaestiones super Exodum* | 56 capítulos, em diálogo «Discipulus/Magister»; mesma ordem e assuntos de Isidoro mas texto reescrito (não é cópia literal como em Josué); mapa 4.3 | PL 91/93, 363 ss. | Corpus Corporum 8481 | `ex-lat-isidoro.py` | 32 |
| **Rábano Mauro**, *Commentaria in Exodum* | 4 livros (L. I = Êx 1–12; II = 12–19; III = 19–35 leis e tabernáculo; IV = 28–40), versículo a versículo, texto corrido sem lema marcado; corte por 4-gramas da NV e notas «(Exod. N)», capítulo nunca recua; ±6 linhas nas fronteiras | PL 108, 9–246 | Corpus Corporum 8893 | `ex-lat-rabano.py` | 36: Êx 1–35 e 40 |
| **Ruperto de Deutz**, *De Trinitate*, In Exodum | 4 livros (I: 40 caps.; II: 38; III: 46; IV: 44), leitura espiritual; mesmo método de Rábano | PL 167, 565–~744 | Corpus Corporum 10873 (linhas 20756–30988; a Bíblia inteira de Ruperto) | `ex-lat-ruperto.py` | 29: Êx 1–10, 12–21, 23–28, 32–34 |
| **São Beda**, *De tabernaculo et vestibus sacerdotum* | 3 livros (9 + 13 + 14 caps.) de título por peça; mapa 4.4; Êx 24,12–30,21 e a execução (atrio, 38) | PL 91, 393–498 | Corpus Corporum 8463 | `ex-lat-beda.py` | 7: Êx 24, 25, 26, 27, 28, 30, 38 |
| **Beda (atribuído)**, *Commentarii in Pentateuchum*, Êxodo | «Explanatio in secundum librum Mosis»; cabeçalhos «CAPUT n» (Vulgata) com lacunas; entre dois cabeçalhos, 4-gramas + KW; autoria duvidosa (mistura Isidoro e Rábano): citar só como «atribuído» | PL 91, 285–336 | Corpus Corporum 8461 (linhas 4491–6693) | `ex-lat-beda.py` | 27: Êx 1–10, 12–21, 25–28, 32–34 |
| **Paterius**, *Liber testimoniorum* II «De Testimoniis libri Exodi» (Gregório Magno) | 62 capítulos curtos com um versículo-título e excertos de Gregório (Moralia, Hom. in Ezech., in Evang., Dialogi, Reg. past.); mapa 4.5 | PL 79, 723–~760 | Corpus Corporum 8106 | `ex-lat-paterio.py` | 26: Êx 1, 3–5, 7, 8, 10, 12–14, 16, 17, 19–22, 24–26, 28, 30, 32–35, 38 |
| **Cornélio a Lápide**, *Commentaria in Exodum* | 40 capítulos (numeração da Vulgata), cada um com SYNOPSIS CAPITIS e comentário versículo a versículo; o *Argumentum in Exodum* vai em Êx 1 | ed. **Vivès** (Paris 1865-66), t. I (Gênesis e Êxodo), pp. ~427–760 (±3) | https://archive.org/details/commentariainscr01lapi (OCR, linhas 81947–135447) | `ex-lat-lapide.py` | 40: Êx 1–40 |
| **Hugo de São Vítor**, *Adnotationes elucidatoriae in Pentateuchon*: In Exodum | notas curtas literais [55]–[88] (uma por capítulo, «(EXOD. N.)»); Hugo diz que nada escreveu além de Êx 33 | PL 175, 61–74 | Corpus Corporum 11054 (o mesmo de Josué) | `ex-lat-hugo.py` | 32: Êx 1–8, 10–33 |

### Correspondências

#### Orígenes, *Homiliae in Exodum*
H1 (Êx 1,1-14; proêmio: a Escritura como semente) → 1 · H2 §§1–3 (1,15-22, as parteiras) → 1, §4 (2,1-10, Moisés no cesto) → 2 · H3 §§1–2 (4,10, «sou fraco de voz») → 4, §3 (5,1) → 5 ·
H4 (as dez pragas, inteira) → 7–12 · H5 §§1–2 (12,37; 13,20) → 12, §§3–5 (14,2; o mar) → 14 · H6 (o cântico, 15,1-21) → 15 · H7 §§1–4 (Mara; Elim, 15,22-27) → 15, §§5–8 (maná, 16) → 16 ·
H8 (Decálogo, 20,2-6) → 20 · H9 (o tabernáculo, inteira) → 25–30 · H10 (a mulher grávida, 21,22-25) → 21 · H11 §§1–4 (17: Rafidim, Amalec) → 17, §§5–6 (18: Jetro) → 18 e 19 (§6 no fim, 19,2.10-15) ·
H12 (o rosto de Moisés, 34,29-35) → 34 · H13 (as ofertas, 35) → 35. Sem homilia: Êx 3, 6, 13, 22–24, 31–33, 36–40.

#### Agostinho, *Quaestiones* II → Êx NV
(referências da Vulgata convertidas: Vulg. 8,1-4 → NV 7,26-29; 8,5-32 → 8,1-28; 22,1 → 21,37; 22,2-31 → 22,1-30; a q. 167 «XXV, 1» é erro de OCR por 35,1)
Êx 1: q. 1 · 2: 2 · 3: 3–6 · 4: 7–12, 17 · 5: 13–14 · 6: 15–16 · 7: 18–22 · 8: 23–29 · 9: 30–35 · 10: 36–38 · 11: 39–40 · 12: 41–47 · 13: 48–50 · 14: 51–53 · 15: 54–57 · 16: 58–63 ·
17: 64–65 · 18: 66–69 · 19: 70 · 20: 71–76 · 21: 77–83 · 22: 84–86 · 23: 87–94 · 24: 95–103 · 25: 104–106 · 26: 107–112 e q. 177 (§§1, 3–8, 14) · 27: 113 e q. 177 (§§ 9, 11) ·
28: 114–122 · 29: 123–130 · 30: 131–137 · 31: 138–140 · 32: 141–148 · 33: 149–154 · 34: 155–166 · 35: 167–169, 172 · 36: 170–171 · 38: q. 177 (§ do átrio, 38,9-18) · 40: 173–176. Sem questão: Êx 37 e 39.
Q. 177 «De tabernaculo» (6161–6916): uma só questão, seções «1.…23.», cortadas pela referência «[Ib. XXVI, 1.6]» etc.; a seção 1 (introdução) vai com a primeira.

#### Isidoro (I–LIX) e pseudo-Beda (I–LVI)
Isidoro: I–IV → 1 · V–VI → 2 · VII (a sarça) → 3 · VIII–X (a vara, a mão leprosa, a água em sangue) → 4 · XI → 5 · XII–XIII (a vara-dragão, a obstinação) → 7 · XIV (dez pragas) → 7–12 ·
XV–XVI (Páscoa, tesouros dos egípcios) → 12 · XVII (pães ázimos) → 12, 13 · XVIII (coluna) → 13 · XIX (o mar) → 14 · XX–XXII (cântico, águas amargas, doze fontes) → 15 · XXIII (maná) → 16 ·
XXIV–XXV (a rocha, Amalec) → 17 · XXVI (Jetro) → 18 · XXVII–XXVIII (o monte, os trovões) → 19 · XXIX–XXXIV (decálogo, as duas tábuas, o altar de terra, as pedras, os degraus) → 20 (XXX–XXXI também 31) ·
XXXV–XXXVI (o servo hebreu, o talião) → 21 · XXXVII (dízimos) → 22 · XXXVIII–XL (o bezerro, os três mil, as tábuas quebradas) → 32 · XLI (os quarenta dias) → 24 e 34 · XLII (as costas de Deus) → 33 ·
XLIII (o rosto glorioso) → 34 · XLIV–XLVI, XLVIII–XLIX (arca, urna, propiciatório, mesa, candelabro) → 25 · XLVII (altar) → 27 · L–LV (tabernáculo, colunas, cortinas, véus) → 26 · LVI (donativos) → 35 · LVII–LVIII (unguento, incenso) → 30 · LIX (veste do pontífice) → 28.
pseudo-Beda: segue a mesma ordem com 56 capítulos (I «Exodus quae in se contineat» → 1; II–V → 1; VI–VII → 2; VIII → 3; IX–XI → 4; XII → 5; XIII–XIV → 7; XV → 7–12; XVI–XVIII → 12 (XVIII também 13);
XIX → 13; XX («X» no impresso) → 14; XXI–XXIII → 15; XXIV → 16; XXV–XXVI → 17; XXVII → 18; XXVIII–XXIX → 19; XXX–XXXIV → 20 (XXXI também 31); XXXV–XXXVI → 21; XXXVII → 22; XXXVIII–XL → 32;
XLI → 24 e 34; XLII → 33; XLIII → 34; XLIV–XLVI, XLVIII–XLIX → 25; XLVII → 27; L–LII → 26; LIII (donativos) → 35; LIV–LV → 30; LVI → 28.

#### Beda, *De tabernaculo*
L. I: caps. 1–2 (Moisés sobe ao monte) → 24; 3 (as primícias) → 25; 4–9 (arca, propiciatório, mesa, vasos, candelabro, lâmpadas) → 25 ·
L. II: caps. 1–10 (tabernáculo, cortinas, sagas, cobertas, tábuas, travessas, véus e colunas, tenda da entrada) → 26; 11–12 (altar do holocausto, grelha) → 27; 13 (átrio e vasos) → 27 e 38 ·
L. III: cap. 1 (o óleo, 27,20-21) → 27; 2–10 (sacerdócio, éfod, racional, túnica, lâmina, byssus e tiara, calções, as quatro cores) → 28; 11–12 (altar do incenso, 30,1-10; o incenso) → 30; 13 (o preço das almas, 30,11-16) → 30; 14 (o lavabo, 30,17-21) → 30.

#### Paterius, L. II (cap. → Êx)
1 → 1 · 2–8 (a sarça, a missão) → 3 · 9 → 4 · 10–11 → 5 · 12 → 7 · 13–15 (rãs, mosquitos, moscas) → 8 · 16–17 → 10 · 18–19 → 12 · 20–22 → 13 · 23 → 14 · 24 → 16 · 25 → 17 · 26–28 → 19 · 29–30 → 20 · 31–32 → 21 · 33 → 22 ·
34 → 24 · 35–40 → 25 · 41–45 → 26 · 46–50 → 28 · 51 → 30 · 52–55 (o bezerro) → 32 · 56–59 → 33 · 60 → 34 · 61 → 35 · 62 → 38.

### Armadilhas

- **Orígenes (OCR da GCS 29)**: os títulos «HOMILIA …» saem com numeral errado («HOMILIA ἢ», «Υ», «VvM»; a H8 sai como «VII»); as posições e a divisão em § foram achadas à mão pelos títulos «De…» e pelos «1.» no começo de linha.
  Atenção: H5 §3 é Êx **14,2** (Epauleum, Magdolum, Beelsefon), e não Êx 13. A H3 mistura Êx 4,10 e 5,1. Aparato crítico e linhas «Lomm.»/«Del.» entram no texto.
- **Agostinho**: referências da Vulgata (Êx 7–8, 21–22) convertidas à NV pela função `nv()`; conferidas pelo lema (4-gramas da NV) onde a frase do lema bate; as 13 divergências achadas eram falsos positivos do lema ou erro de OCR (ex.: q. 167).
  A q. 177 não tem referência de Migne a cada seção; vão pela referência das seções («[Ib. XXVI, 12, 9, 13.]» → 26). Q. 167 «[Ib. XXV, 1.]» = 35,1 (OCR). Nas Locutiones, as entradas XXXVI,8; XXXVI,37; XXXIX,31; XL,14 têm numeração da LXX e foram postas à mão em 39, 38, 39, 40.
- **Isidoro / pseudo-Beda**: corte só por título/assunto (aproximado nos capítulos com várias leituras). O pseudo-Beda de Êxodo (texto 8481) é *diferente* do de Josué (8486): aqui é dialogado e não cópia palavra por palavra; o cap. XX vem impresso «X».
- **Rábano e Ruperto** (o corte por 4-gramas): não há lema marcado; ±6 linhas nas fronteiras, e o comentário de um capítulo pode entrar na pasta do seguinte (e o de um capítulo sem lema próprio, como Êx 11 e 22 em Ruperto, cai no vizinho).
  Rábano: Êx 28 inclui o fim das vestes e a consagração (o que seria Êx 29); Êx 36–39 sem trecho (o L. IV pula da oferta e de Beseleel para a nuvem em Êx 40). Ruperto termina em Êx 34 (face de Moisés): nada em Êx 35–40, nem em Êx 11, 22, 29–31.
- **Beda**: o *De tabernaculo* é autêntico; o «Commentarii in Pentateuchum» de PL 91 (texto 8461) é atribuído, de autoria duvidosa; **não há comentário contínuo autêntico de Beda ao Êxodo**. O *De tabernaculo* cobre Êx 24–30 e 38; Êx 31–37 e 39–40 ficam para Rábano e Lápide.
- **Lápide**: o Êxodo está na edição **Vivès** t. I (`commentariainscr01lapi`), e não na de Lyon (que serviu a Josué). O OCR perde «æ», mistura notas marginais e lê mal os números de página (as páginas do campo Edição são estimadas ±3). Capítulos de Lápide = Vulgata: o VIII cobre NV 7,26–8,28 (fica em Êx 8) e o XXII cobre 21,37–22,30 (fica em Êx 22).
- **Hugo**: só tem notas de Êx 1–33; a nota [68] (Êx 14) e a [82] (Êx 27) vêm sem a marca «EXOD.» legível (inferidas pelos vizinhos); Êx 9 não tem nota.
- **Êx 36, 37, 39** (a execução do tabernáculo): só Lápide e (Êx 37, 39) nenhuma questão de Agostinho; Rábano e os alegoristas pulam. Agostinho trata Êx 36 (qq. 170–171).
- **Corpus Corporum**: baixa pelo `php_modules/download.php?idno=N&type=file-txt`; a página de navegação é JS. Os ids se descobrem por varredura em volta (ex.: 8478–8490 são pseudo-Beda e Beda).

### Só pista (não gravado como texto)

- Agostinho em outras obras: ver a linha acima (`_pistas-latinos-agostinho.md`; não conferidas no Corpus).
- Beda: *De ratione temporum* e *De celebratione Paschae* (a Páscoa, Êx 12); *Hexaemeron*; homilias (PL 94): não conferidos. Gregório Magno em *Moralia* e *Homilias sobre Ezequiel*: só pelo que Paterius reúne.
- Jerônimo (*Ep.* 78 sobre as 42 mansões do Êxodo, *De situ et nominibus*), Ambrósio, Cesário, Hilário e os outros latinos que passam pelo Êxodo: ficam com outro grupo.
- Bernardo, Tomás de Aquino (*Suma* I-II, q. 98–105, as leis do Êxodo) e Lira: não incluídos aqui (fora da lista); a ver com os modernos.

## 4. Gregos e orientais

Scripts em `pesquisa/ferramentas/base/` (todos rodam com `systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 <script>` a partir de WT).
Módulo novo: `_exodo_gregos.py` (pontuação pela LXX com numeração convertida para a NV: LXX 8,1-4 → 7,26-29; 8,5-32 → 8,1-28; 22,1 → 21,37; 22,2-31 → 22,1-30; Êx 35–40 da LXX NÃO convertidos).
**Ordem sugerida para o `ex-tudo.py`** (nenhum tem argumento; só o 5.º aceita `gravar`; o cache de `cache/exodo/` é preenchido por cada um; o 2.º baixa 4,7 MB e apaga; o 4.º reutiliza arquivos copiados de `cache/josue/`):
1. `ex-gregos-teodoreto.py` · 2. `ex-gregos-cirilo.py` · 3. `ex-gregos-procopio.py` · 4. `ex-gregos-nissa.py` · 5. `ex-gregos-origenes.py` · 6. `ex-orientais-efrem.py` · 7. `ex-ori-siriaco.py gravar` · 8. `ex-gregos-pistas.py`.
Dependências de cache: `cirilo-deadoratione.pdf.txt`, `nissa-vita.pdf.txt`, `proc_lat_djvu.txt`, `efrem_djvu.txt` foram COPIADOS de `cache/josue/` (num ambiente limpo, o script baixa de novo, menos o Nissa, cujo `.txt` tem de existir ou o PDF é baixado do khazarzar); o clone do Digital Syriac Corpus é lido de `cache/josue/orientais/sc` (senão clona em `cache/exodo/orientais/sc`).
Grupos de extras: `gregos-teodoreto`, `gregos-cirilo`, `gregos-procopio`, `gregos-nissa`, `gregos-origenes`, `orientais-efrem`, `orientais-siriaco`, `gregos-pistas`.

### Obras

| Obra | O que é e como se divide → Êx NV | Edição | Fonte | Script | base/ |
|---|---|---|---|---|---|
| **Teodoreto de Ciro**, *Quaestiones in Octateuchum*: In Exodum | 72 perguntas (tabela 4.1); as longas (XII, XXIV, LX) entram inteiras em cada capítulo que cobrem | PG 80, 225 ss.; o PDF segue Fernández Marcos–Sáenz-Badillos 1979 (sem colunas: **citação curta**) | khazarzar `Theodoretus of Cyrrhus_PG 80-84/Quaestiones in Octateuchum.pdf` | `ex-gregos-teodoreto.py` | 29: Êx 1–7, 9, 11–17, 19–23, 25–27, 29, 31, 32, 34, 35, 40 |
| **São Cirilo de Alexandria**, *Glaphyra in Exodum* (Glaphyra in Pentateuchum, livros I–III do Êxodo) | 11 episódios com título «Περὶ…» (tabela 4.2) | PG 69, 385 ss. (colunas pelos marcadores «69.NNN») | khazarzar `Cyril of Alexandria_PG 68-77/Glaphyra in Pentateuchum.pdf` | `ex-gregos-cirilo.py` | 14: Êx 1–5, 12, 13, 15–17, 19, 24, 32, 34 |
| **São Cirilo de Alexandria**, *De adoratione* (falas que citam o Êxodo) | falas {ΚΥΡ.}/{ΠΑΛΛ.} com ≥ 12 4-gramas da LXX do capítulo e ≥ 40% do mais citado: **aproximado**; sobretudo tabernáculo, sacerdócio (Êx 25–30), Páscoa (12), decálogo e leis (20–23) | PG 68, 133–1125 | khazarzar `…/De adoratione et cultu in spiritu et veritate.pdf` | `ex-gregos-cirilo.py` | 31: Êx 1, 3–8, 10, 12–31 (menos 2, 9, 11), 35, 38, 40 |
| **Procópio de Gaza**, *Commentarii in Octateuchum*: In Exodum | catena com o latim de Clauser; **fronteiras (BORDAS) lidas à mão** nos lemas latinos; ordem não monotônica (25 → 27 → 30 → 26 → 27 → 28); sem comentário próprio a Êx 35–39 | PG 87/1, 513–692 (colunas estimadas) | https://archive.org/details/patrologiaecurs267unkngoog (OCR, linhas 33362–41943) | `ex-gregos-procopio.py` | 34: Êx 1–34, 40 |
| **São Gregório de Nissa**, *De vita Moysis* (Vida de Moisés) | livro I (história) §§ 1.16–1.61; livro II (contemplação) §§ 2.1–2.255; parágrafo → capítulo pelo episódio (tabela 4.3); § 2.10 não separado no PDF | PG 44, 297–430; o PDF segue Musurillo (GNO VII/1, 1964): **citação curta** | khazarzar `Gregory of Nyssa_PG 44-46/De vita Mosis.pdf` | `ex-gregos-nissa.py` | 31: Êx 1–5, 7–17, 19–28, 31–33, 35, 40 |
| **Orígenes** (grego), *Selecta*, *Fragmenta* e *Adnotationes in Exodum* + fragmentos gregos das *Homiliae in Exodum* | Selecta cortada por lemas (aproximado nas pontas): 3,7 / 12 / 13–14 / 16 / 17 / 20 / 19–20 / 21 / 23; Fragmenta = o endurecimento do coração de Faraó (inteiro em 4, 7, 9); Adnotationes = Êx 15,25; 20,4; 28,30; 31,1; Homiliae: Êx 18,5 e Decálogo | PG 12, 264–296; PG 17, 16; GCS 29, pp. 217–230 | khazarzar `Origenes_PG 11-17/` (Adnotationes, Fragmenta ex commentariis, Homiliae, Selecta in Exodum) | `ex-gregos-origenes.py` | 17: Êx 3, 4, 7, 9, 12–21, 23, 28, 31 |
| **Santo Efrém**, *Explanatio in Exodum* | comentário em siríaco com latim de Assemani (paráfrase, sem numeração de versículos); fronteiras lidas à mão (BORDAS) + palavras-chave, **aproximado**; o arquivo de Êx 1 abre com o sumário do livro todo; Efrém trata 20–23 e 25–31 em dois lugares | Assemani, Opera Syriaca et Latina I, Roma 1737, pp. ~194–244 (estimadas) | https://archive.org/details/assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1 (OCR, linhas 37183–44611) | `ex-orientais-efrem.py` | 34: Êx 1–30, 32–34, 40 |
| **Afraates** e outros siríacos pelo Digital Syriac Corpus | busca por 4-gramas da Peshitta do Êxodo (ETCBC); só blocos com ≥ 2 versículos do capítulo reconhecidos; Afraates, Efrém (Contra Mani, Disc. a Hipácio), Liber Graduum, Jacó de Sarug, Antão, Tito de Bostra | Parisot, PS I (1894) etc. | https://syriaccorpus.org/<n> | `ex-ori-siriaco.py gravar` | 30 arquivos em 15 capítulos (Êx 2, 3, 4, 6, 12, 13, 16, 17, 19, 20, 21, 23, 25, 31, 32) |

#### Só pista (`gregos-pistas`, `ex-gregos-pistas.py`: 17 pistas em 18 capítulos, referências de memória a CONFERIR)
Crisóstomo, *In I Cor.* hom. 23 (1Cor 10,1-4: nuvem e mar → Êx 13–14; maná → 16; rocha → 17); *In Hebr.* hom. 26 (Hb 11,23-29: Êx 2, 12, 14) e hom. 5–6 (Hb 3: Êx 3–4); *Adv. Iudaeos* (bezerro, Êx 32); Basílio, *De Spiritu Sancto* 14 (§§ 31–32, nuvem e mar → Êx 13–14) e 26 (a treva do Sinai, Êx 20); Clemente de Alexandria, *Strom.* I, 23–26 (Êx 2–3), V, 6 (tabernáculo e veste, Êx 25–28), II, 2 e V, 12 (a treva, Êx 20); Gregório Nazianzeno, Or. 45 (Páscoa) e Or. 28, 2–3 (Êx 33,18-23); Atanásio (*Epist. fest.* 6 e 11; *Orat. c. Arianos*) a conferir; Cirilo de Jerusalém, *Cat. myst.* I, 2–3 (Êx 14).
Outras pistas: siríacos fora da comunhão (Narsai, Filoxeno, Dionísio bar Salibi, Isaac de Nínive, Gregório bar Hebreu, Tito…) em `_pistas-orientais-siriaco.md` (inclui o *Literal Commentary on Exodus* de Dionísio bar Salibi, nº 229 do corpus); Jacó de Sarug (memre de Bedjan não conferidos); Isho`dad de Merv; hinografia da travessia do mar. Orígenes: o fragmento sobre o endurecimento de Faraó tem pistas em Êx 10, 11, 12, 14.

### Correspondências

#### Teodoreto, *Quaestiones in Exodum* (pergunta → Êx NV)
I, II → 1 · III, IV → 2 · V–VIII → 3 · IX–XI → 4 · XII (o endurecimento de Faraó) → 4 e 7 · XIII → 5 · XIV (o anjo quer matar Moisés) → 4 · XV, XVI → 6 · XVII–XX → 7 · XXI (o granizo) → 9 · XXII (os primogênitos) → 11, 12 · XXIII (os vasos de ouro e prata) → 3, 11 · XXIV (a Páscoa) → 12, 13 · XXV → 14 · XXVI (Mara) → 15 · XXVII (1Cor 10, nuvem e mar) → 14 · XXVIII (a rocha) → 17 · XXIX–XXXII (maná) → 16 · XXXIII, XXXIV (Amalec) → 17 · XXXV, XXXVI → 19 · XXXVII–XLIV (decálogo, altar de pedra) → 20 · XLV–XLIX → 21 · L → 22 (Êx 21,37 LXX = 22,1 NV) · LI, LII → 22 · LIII–LIX → 23 · LX (a tenda) → 25, 26, 27 · LXI–LXIV → 29 · LXV (sábado) → 31 · LXVI–LXVIII → 32 · LXIX (o véu) → 34 · LXX → 26 · LXXI (Bezeleel) → 31, 35 · LXXII → 40. Perguntas lidas uma a uma; nenhuma pergunta sobre 8, 10, 18, 24, 28, 30, 33, 36–39.

#### Cirilo, *Glaphyra in Exodum* (episódio → Êx NV)
Livro I: nascimento de Moisés → 1, 2; a sarça → 3. Livro II: o cordeiro (Páscoa) → 5, 12, 13; Mara → 15; maná e codornizes → 16; os três sinais de Moisés (vara, mão, água) → 3, 4. Livro III: a rocha ferida → 17; a descida no Sinai → 19; a subida de Moisés, Aarão, Nadab, Abiú e dos 70 → 24; o bezerro → 32; o véu → 34. (Conferido por blocos pela pontuação da LXX.)

#### Gregório de Nissa, *Vida de Moisés* (parágrafo → Êx NV)
Livro I: 1.16 → 1, 2 · 1.17–1.19 → 2 · 1.20 → 3 · 1.21 → 3, 4 · 1.22 → 4 · 1.23 → 4, 5 · 1.24 → 5 · 1.25–1.26 → 7 · 1.27 → 8 · 1.28 → 8, 9, 10 · 1.29 → 11, 12 · 1.30 → 13 · 1.31–1.32 → 14 · 1.33–1.34 → 15 · 1.35 → 17 · 1.36–1.38 → 16 · 1.39–1.40 → 17 · 1.41 → 16, 17 · 1.42–1.46 → 19 · 1.47 → 20 · 1.48 → 20–23 · 1.49 → 24, 25 · 1.50 → 25, 26 · 1.51 → 25, 28 · 1.52–1.56 → 28 · 1.57 → 31, 32 · 1.58–1.60 → 32 · 1.61 → 35, 40 · 1.62 em diante é Números.
Livro II: 2.1–2.18 → 2 · 2.19–2.26 (a sarça) → 3 · 2.27–2.51 (a vara, a mão, Zípora, Aarão) → 4 · 2.52–2.57 → 5, 7 · 2.58–2.63 (a palha e o barro) → 5 · 2.64–2.67 → 7 · 2.68–2.72 (as rãs) → 8 · 2.73–2.79 → 7, 8 · 2.80–2.88 (pragas do ar, mosquitos, treva) → 8–10 · 2.89–2.95 → 11, 12 · 2.96–2.116 (a Páscoa) → 12 · 2.117–2.130 (o mar) → 13, 14 · 2.131–2.134 (Mara, Elim) → 15 · 2.135–2.146 (o maná) → 16 · 2.147–2.151 (Amalec) → 17 · 2.152–2.166 (o Sinai, a treva) → 19, 20 · 2.167–2.188 (a tenda) → 25, 26, 27 · 2.189–2.202 (as vestes) → 28 · 2.203–2.217 (o bezerro) → 32 · 2.218–2.255 («as costas de Deus») → 33 · 2.256 em diante é Números. **Leitura minha do começo de cada parágrafo (paráfrase, sem citação): conferir os limites.**

#### Orígenes grego (Selecta, linhas do texto extraído → Êx)
2–27 (3,21-22; 7,14) → 3, 7 · 28–115 (o cordeiro) → 12 · 116–133 (Sucot, Fi-Hairot) → 13, 14 · 134–145 (16,23) → 16 · 146–160 (17,6) → 17 · 161–230 (20,5) → 20 · 231–235 → 19, 20 · 236–238 (21,6) → 21 · 239–fim (as festas) → 23.

### Armadilhas

- **Teodoreto / Nissa (PDFs do khazarzar)**: seguem edições modernas (Fernández Marcos–Sáenz-Badillos 1979; Musurillo 1964), sem colunas da PG: citação curta; números soltos no texto são páginas. No Nissa, os parágrafos «1.1»–«2.321» estão no texto, mas o § 2.10 colou-se ao 2.9, e o rodapé do Egeu aparece no meio de alguns (limpado).
- **Teodoreto, numeração**: a pergunta L (o ladrão de bois) é Êx 21,37 LXX = 22,1 NV; LI–LII são 22,27 e 22,30 NV. As perguntas XII, XXIV e LX são enormes (8–9 KB) e entram inteiras em vários capítulos.
- **Cirilo, *Glaphyra***: o PDF é o Pentateuco todo (4,7 MB, 11.800 linhas); o Êxodo começa em «ΓΛΑΦΥΡΩΝ ΕΙΣ ΤΗΝ ΕΞΟΔΟΝ ΛΟΓΟΣ ΠΡΩΤΟΣ» e vai até «ΓΛΑΦΥΡΩΝ ΕΙΣ ΤΟ ΛΕΥΙΤΙΚΟΝ»; os títulos dos episódios quebram linha no PDF (busca por espaços flexíveis).
- **Cirilo, *De adoratione***: a atribuição por 4-gramas é aproximada; a Glaphyra só comenta 11 episódios do Êxodo (não o tabernáculo nem as leis): para o tabernáculo e o sacerdócio, o que há é o *De adoratione* (livros IX–XII, falas sobre Êx 25–30).
- **Procópio**: OCR com grego quebrado e latim legível; as marcas «[XX, 15.]» de Clauser seguem a numeração LXX/Vulgata e só existem de Êx 9 em diante; a ordem de Procópio em 25–31 não é a do livro (25 → altar do holocausto → incenso → tenda → óleo → vestes). Sem comentário próprio sobre Êx 35–39 (o último lema, 39,51 LXX, é Êx 40,33). **Usar o OCR de PG 87/1, não confiar nas colunas estimadas.**
- **Efrém**: «s longo» no OCR; as marcas «CAP. N.» vêm da coluna siríaca e valem pouco (a 4 e a 13 coincidem com o capítulo); o latim de Assemani é um resumo, sem versículos. Êx 20–23 e 25–31 aparecem em dois lugares do comentário.
- **Orígenes grego**: escólios de cadeia (atribuição incerta); o «Selecta» tem lemas de Êx 3–23 só; as homilias gregas são pouca coisa (GCS 29, 217–230). Texto completo das homilias: o latim de Rufino (grupo dos latinos).
- **Siríaco**: resultado de máquina (falso positivo: Êx × Dt/Nm/Sl); o Efrém do corpus pode ser distinto do comentário de Assemani; Dionísio bar Salibi (nº 229) comenta o Êxodo inteiro, mas está fora da comunhão: só pista.
- **LXX × NV**: `pontuar` do `_exodo_comum.py` devolve a numeração da LXX; para Êx 7–8 e 21–22 usar `_exodo_gregos.pontuar_nv`. Êx 35–40: a LXX reordena (36,8–38,20 etc.) e a pontuação aí vale só como indício.

## 5. Passagens dos Padres latinos e pistas modernas

### Scripts
Sem argumentos, qualquer ordem (cada um usa grupo/arquivos próprios):
1. `ex-mod-pistas.py` (pede o cache `pesquisa/cache/exodo/modernos/{catecismo,liturgia}`, copiado de `cache/josue/modernos`; sem cópia, rodar antes `ex-mod-pistas.py baixar`, que baixa o Catecismo e as tabelas do Lecionário; `--ver N` só mostra o capítulo N). Baixa a Suma (New Advent) para `cache/exodo/modernos/santos/`.
2. `ex-lat-cesario.py` · 3. `ex-lat-agostinho-outras.py` · 4. `ex-lat-ambrosio.py` · 5. `ex-lat-jeronimo.py` · 6. `ex-lat-hilario.py`.
Os que usam textos do Corpus Corporum copiam `cc_<idno>.txt` do cache de Josué/outros livros se existir; senão baixam.

### Obras
| Obra | O que é e como se divide → Êx NV | Edição | Fonte | Script | base/ |
|---|---|---|---|---|---|
| **Liturgia** (Lecionário da Missa 1981, Ofício das Leituras) | Missa: Êx 3,1-8a.13-15 (3º dom. Quar. C), 17,3-7 (A), 20,1-17 (B), 12,1-8.11-14 (Quinta Santa), 14,15–15,1 (Vigília), 16,2-4.12-15 (18º B), 17,8-13 (29º C), 19,2-6a (11º A), 22,20-26 (30º A), 24,3-8 (Corpus B), 32,7-14 (Quar., 24º C), 34,4b-6.8-9 (Trindade A); TC ano I, 15ª–17ª semana: Êx 1–3, 11–12, 14, 16, 19–20, 24, 32–34, 40; Ofício: Êx 1–40 na Quaresma | Lecionário 1981; LoH 1971 | catholic-resources.org (Felix Just); Palavra do Dia: vaticannews.va | `ex-mod-pistas.py` | `liturgia.md` em 27 caps (links de Palavra do Dia conferidos) |
| Catecismo (CIC, pt-PT) | 83 pares (§, capítulo): §§ 205–208, 446 (Êx 3); 2056 ss. (Êx 20); 2575 (Êx 3) etc.; só pista (direito autoral) | CIC vatican.va | vatican.va/archive/cathechism_po | `ex-mod-pistas.py` | `_pistas-modernos.md` |
| Escrivá | índice bíblico: só Êx 15,18 (Es Cristo que pasa 180), 20,12 (Conversaciones 101), 22,27 (Es Cristo que pasa 7) | escriva.org | `pesquisa/fontes/escriva-indice.md` | `ex-mod-pistas.py` | pistas |
| Papas | Bento XVI, 1/6/2011 (Êx 32,7-14; de passagem 8–10, 24, 33–34); Francisco 2018, Mandamentos 1–14 (Êx 19–20, 2,23-25, 3,13-15, 32,1) | vatican.va | | `ex-mod-pistas.py` | pistas em 2, 3, 8, 19, 20, 32, 33 |
| Missal antigo e Breviário (Divinum Officium) | leituras: Êx 3,1-6 (Matinas Quad4-0), 12,1-11, 13 (Matinas 2/2), 14,24-31 e 15,1 (Vigília), 15,27–16,7, 20,12-24, 23,20-23, 24,12-18, 32,7-14 | | cache de Josué (`modernos/do`) | `ex-mod-pistas.py` | pistas em 3, 12–16, 20, 23, 24, 32 |
| **Tomás de Aquino**, *Suma* | 70 citações «Exodus N:v» por artigo: I q. 13 a. 11 (Êx 3,14), I-II qq. 98–108, II-II qq. 40, 81–99, 122… | New Advent | newadvent.org/summa | `ex-mod-pistas.py` | pistas |
| **Cesário de Arles** (pseudo-Agostinho), *Sermones suppositii* XVI–XXVII | XVI → 1; XVII → 1; XVIII → 2; XIX → 3; XX → 7–12; XXI → 7–12 e 20; XXII → 9; XXIII → 14; XXIV → 8 e 14; XXV → 15 e 16; XXVI → 17; XXVII → 32 (provável Cesário 95–106) | PL 39, App. | texto 7338 (CC) | `ex-lat-cesario.py` | 15 |
| Agostinho em outras obras | só pistas: Contra Faustum, De civ. Dei, Enarrationes, Tract. in Io., Sermões (6–8: Êx 3 e pragas; 352), Cartas; 408 pistas | PL 33–42 | textos 7432, 21364, 7329, 21385, 7323, 7334, 7335, 7342, 21440, 7300 | `ex-lat-agostinho-outras.py` | `_pistas-latinos-agostinho-outras.md` em 32 caps |
| **Santo Ambrósio** (passagens) | sem comentário; 19 obras (De mysteriis, De sacramentis, De officiis, In Lucam…) por nota de Migne e palavra-chave (aproximado) | PL 14–16 | Corpus | `ex-lat-ambrosio.py` | 33 |
| **São Jerônimo** | Ep. 64 (vestes) → 28, 39; Ep. 78 (as estações) → 12, 13, 14, 15, 16, 17, 19, 20; passagens de 13 obras → 38 caps (aprox.); Onomástico «De Exodo» → 11 caps; De nom. Hebr. «De Exodo» → 20 caps | PL 22–26; PL 23 | Corpus (7132, 7154, 21373…) | `ex-lat-jeronimo.py` | ver nomes `jeronimo-*` |
| **Santo Hilário**, *Tractatus mysteriorum* I, §§ 27–42 («De Moyse») | §§ 27–29 → 1, 2; § 30 → 3; § 31 → 4, 7; §§ 32–38 → 15; §§ 39–42 → 16 | CSEL 65 (Feder 1916) | archive.org/details/CSEL65 (OCR) | `ex-lat-hilario.py` | 7 |

### Correspondências
- **Cesário/PL 39 App.** (Cesário de Morin): XVI=95, XVII=96, XVIII=97, XIX=98, XX=99, XXI=100, XXII=101, XXIII=102, XXIV=103, XXV=104, XXVI=105, XXVII=106 (provável, pela contagem de 12; NÃO conferido no CCSL 103). XXX do OCR vem como «SERMO XXX Du thuribulis» (Números).
- **Jerônimo, Ep. 78**: Ramesses e Soccoth (estações 1–2) → 12; Etham (3) → 13; Phiahiroth (4) → 14; Mara (5) e Elim (6) → 15; mar Vermelho, Sin, Dephca, Alus (7–10) → 16; Raphidim (11) → 17; Sinai (12) → 19, 20.

### Armadilhas
- `C.cc_linhas` remove o cabeçalho e muda os números de linha em relação ao `.txt` cru: limites de cortes sempre por regex, nunca por número copiado do arquivo cru (o primeiro corte da Ep. 78 saiu errado por isso).
- Palavra do Dia (Vatican News): as páginas de dias úteis de 2023 não têm texto; usei 2025 (ano I), pulando as três festas que ocupam o dia (16, 26 e 29/7). 14/9/2025 é a Exaltação da Santa Cruz: o 24º domingo C ficou em 11/9/2022.
- Agostinho, Cesário e Ambrósio citam pela Vulgata/LXX: converti Êx 8 e 21–22 para a NV nas notas de Migne; as palavras-chave são aproximadas (muito Êx 20 e Êx 3 em Agostinho).
- Ambrósio, Jerônimo e Agostinho: corte aproximado, parágrafo ≤ 3500 caracteres, até 4–5 trechos por obra e capítulo; capítulos fracos (36–40) só têm ocorrências soltas.
- Hilário: OCR ruim do CSEL 65; o trecho do Moisés é o do livro I, § 27–42 (não o «De Iesu Naue» de Josué).
- Papas: a busca interna do vatican.va não funciona por script; Francisco 2018, Mandamentos 4 (11–25/7) e 5 não abriram (404); audiências 8–14 não citam o Decálogo por versículo.
- Escrivá: só 3 entradas do índice (o cache `cache/base/escriva` tem mais pontos, mas o índice é a fonte).

### Só pista (não cortado)
- Cesário, CCSL 103 (Morin; direito); Hilário, *Tractatus super psalmos* (Êx nos Sl 113–114, 117 etc.); Jerônimo, Comentários a Isaías/Jeremias/Ezequiel (varridos só por palavra-chave, 4 trechos por obra); Ambrósio, *Expositio Ps. 118* (idno não achado) e *De Moyse* (não existe: o De Jacob et vita beata e o De fuga saeculi foram varridos).
- Papas: Angelus e homilias de Páscoa e do 3º domingo da Quaresma, JPII e Francisco sobre o Êxodo (Terra Santa, Monte Nebo 2000/2009); conferir à mão.
- Santos modernos de domínio público (Afonso, Francisco de Sales, Bossuet, Newman, Belarmino): sem passagem localizada com endereço; nada fabricado.
- Divinum Officium: as demais lições de Êxodo do Breviário de Pio V (Matinas de domingos/semanas) não estão nessa edição digital.
