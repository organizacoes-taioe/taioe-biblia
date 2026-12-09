# Juízes: mapa das fontes (pré-pesquisa de 2026-12-08)

Mapa de Juízes (21 capítulos) para a pesquisa de cada capítulo, feito pelo trabalho contínuo antes do primeiro capítulo (PR próprio,
branch `juizes-base`). Montado dos relatórios dos três grupos (latinos; gregos e orientais; passagens e modernos).

- **Onde estão os textos**: `juizes/<ccc>/base/<autor>-<obra>.md`; o índice de cada capítulo é `juizes/<ccc>/BASE.md`
  (`ferramentas/base-indice.py`). Em cada `base/`, os `_ausentes-<grupo>.md` e os `_pistas-<grupo>.md`.
- **Como refazer**: `systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-tudo.py`
  roda os 30 scripts `jz-*.py` e o `base-indice.py --todos`. Módulos comuns: `_juizes_comum.py` (Nova Vulgata e LXX A e B de Juízes,
  palavras-chave dos 21 capítulos, gravação), `_juizes_lat.py` (corte por 4-gramas de Rábano e Comestor), `_juizes_mod_passagens.py`
  (passagens por nota de Migne e palavra-chave). Muitos `.txt` do cache vieram de `cache/josue/` e `cache/levitico/`; os scripts baixam o que faltar.
- **A pré-pesquisa só baixa e corta**: não traduz nem escolhe. Quase todos os cortes são **aproximados** (dito no campo «Cobre»):
  conferir na fonte antes de citar.
- **Rodar vários scripts seguidos**: `C.finalizar()` apaga, em cada capítulo, o arquivo de mesmo nome que a rodada não gravou; nome de
  arquivo e de grupo distintos por obra (um script de Ambrósio do grupo latinos já apagou os do modernos; refeitos: 12 arquivos).

## 1. Numeração

Nova Vulgata = hebraico = Vulgata nos 21 capítulos; LXX, Clementina e as notas de Migne («Judic. N») têm a mesma divisão de capítulos.
Versículos de Jz 5, 9, 11, 16 diferem pontualmente na LXX/Vulgata: o capítulo vai certo, o versículo a conferir. Orígenes (Rufino) cita
a Vetus Latina/LXX. Paralelos de Josué: Jz 1,10-15 = Js 15,13-19 e Jz 2,6-9 = Js 24,28-31 (citação pode ser de lá).

## 2. Quantos textos por capítulo

340 textos (85 orientais), contados nos `BASE.md` (as pistas e a liturgia contam como fonte). Mais fracos: Jz 12, 18, 21 (8),
Jz 10 e 17 (10), Jz 19 (11), Jz 1 e 20 (12). Mais fortes: Jz 6 (Gedeão, 26), 11 (Jefté, 24), 4 e 7 (23). Nenhum capítulo órfão:
Lápide e Comestor cobrem os 21; Efrém (atribuído) todos menos Jz 10.

| Jz | textos | orientais | | Jz | textos | orientais | | Jz | textos | orientais |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 12 | 3 | | 8 | 14 | 3 | | 15 | 22 | 6 |
| 2 | 18 | 5 | | 9 | 18 | 5 | | 16 | 19 | 3 |
| 3 | 18 | 3 | | 10 | 10 | 2 | | 17 | 10 | 3 |
| 4 | 23 | 5 | | 11 | 24 | 7 | | 18 | 8 | 3 |
| 5 | 19 | 3 | | 12 | 8 | 4 | | 19 | 11 | 3 |
| 6 | 26 | 6 | | 13 | 22 | 6 | | 20 | 12 | 4 |
| 7 | 23 | 5 | | 14 | 15 | 3 | | 21 | 8 | 3 |

Para os fracos, a pesquisa do capítulo procura fora da base: a catena de Nicéforo (pista grega), Josefo (contexto), Bar Salibi e
Narsai (só pista, fora da comunhão), e os Padres pelo assunto (Gabaá e o levita: Ambrósio, *De officiis*; as moças de Silo: Teodoreto q. XXVIII).

## 3. Latinos
Scripts `pesquisa/ferramentas/base/jz-lat-*.py`; módulo comum `_juizes_comum.py`; auxiliar `_juizes_lat.py` (cópia de `_levitico_lat.py`: corte de comentário corrido por 4-gramas da Nova Vulgata de Juízes, palavras-chave e faixas por capítulo; só Rábano e Comestor o usam).
Cada script grava `juizes/<ccc>/base/<autor>-<obra>.md`, `_ausentes-<grupo>.md` e `_pistas-<grupo>.md`. Download único em `pesquisa/cache/juizes/` (os `cc_*.txt` já baixados para Josué foram copiados do cache de Josué).
A pré-pesquisa só baixa e corta: não traduz nem escolhe.

### As obras

| Obra | O que é e como se divide → Jz | Edição | Fonte | Script | base/ |
|---|---|---|---|---|---|
| **Orígenes**, *Homiliae in librum Iudicum* (Rufino) | 9 homilias: H1 Jz 2,7; H2 Jz 2,8; H3 Jz 2,14–3,30; H4 Jz 3,31–4,3; H5 Jz 4; H6 Jz 5 (o cântico); H7 Jz 6,1; H8 Jz 6; H9 Jz 7 (trezentos). H3 e H4 inteiras nos dois capítulos | GCS 30 (Baehrens 1921), pp. 464–522 (PG 12 a conferir) | https://archive.org/details/origenes-werke.-bd-7-1921 (OCR; posições ~1304200–1458600) | `jz-lat-origenes.py` | 6: Jz 2–7. **Sem Jz 1 e 8–21** (a coleção de Rufino acaba em Gedeão) |
| **Santo Agostinho**, *Quaestiones in Heptateuchum* VII | 56 questões, cada uma com a referência da Vulgata; q. 17 (Jz 2,10 e 3,1-4) em Jz 2 e 3; a q. 49 (Jefté, Jz 11) tem ~600 linhas | PL 34, 791 ss.; CSEL 28/2 | texto 7312 do Corpus Corporum | `jz-lat-agostinho.py` | 13: Jz 1–11, 13, 15 |
| **Santo Agostinho**, *Locutiones in Heptateuchum* VII | notas de gramática da Vetus Latina; «[Ib. 21.]» sem capítulo continua no último citado | PL 34, 541 ss.; CSEL 28/1 | texto 7311 | `jz-lat-agostinho.py` | 13: Jz 1–9, 11, 13, 15, 16 |
| **Rábano Mauro**, *Commentaria in librum Judicum* | 2 livros (14 + 21 «caput»), versículo a versículo, compilação (Agostinho, Jerônimo, Josefo, Isidoro, Gregório); corte por DP com faixa por «caput» lida nos títulos | PL 108, 1111–1200 (aprox.) | texto 8895 | `jz-lat-rabano.py` | 15: Jz 1–11, 13, 15, 16, 20. **Não comenta Jz 12, 14 (o casamento de Sansão), 17–18**; Jz 19–21 só no resumo do caput XXI (40 linhas), posto em Jz 20 |
| **Santo Isidoro**, *Quaestiones in VT*, In librum Judicum | 8 capítulos alegóricos próprios (o 9.º é Rute e fica fora): I serv./libertação → 2–4; II Débora e Jael → 4, 5; III–IV Gedeão (anjo; velo) → 6; V os trezentos → 7; VI Abimelec → 8, 9; VII Jefté → 10, 11; VIII Sansão → 13–16 | PL 83, 379–391 | texto 21433 | `jz-lat-isidoro.py` | 14: Jz 2–11, 13–16 |
| **pseudo-Beda**, *Quaestiones super librum Judicum* | cópia de Isidoro, os mesmos 8 capítulos | PL 93, 423 ss. | texto 8487 | `jz-lat-pseudobeda.py` | 14 (iguais) |
| **Santo Isidoro**, *Allegoriae* nºs 76–81 (acrescentado) | itens de 1–4 linhas: 76 Gedeão → 6, 7; 77 Sísara e Jael → 4; 78 Débora → 4, 5; 79 Jefté → 11; 80 Sansão → 13–16; 81 Dalila → 16 | PL 83, 111–112 | texto 8202 | `jz-lat-isidoro-alegorias.py` | 9: Jz 4–7, 11, 13–16 |
| **Ruperto de Deutz**, *De Trinitate*, In librum Judicum | 27 capítulos curtos (o XXVIII em diante é Rute): I–III → 1 (II também 3); IV–VIII → 4, 5; IX–X → 6; XI → 7; XII → 11; XIII–XIV → 13; XV–XVI → 14; XVII–XX → 15; XXI–XXV → 16; XXVI e XXVII → 17–21 (inteiros em cada, aproximado) | PL 167, 1023–1057 | texto 10873 | `jz-lat-ruperto.py` | 16: Jz 1, 3–7, 11, 13–21 |
| **Hugo de São Vítor**, *Adnotatiunculae in librum Judicum* | notas curtas literais; corte da nota «[n]» que cita o capítulo (pela referência de Migne «JUD. N») até a do capítulo seguinte | PL 175, 87–96 | texto 11059 | `jz-lat-hugo.py` | 17: Jz 1–6, 9, 11–20 (sem 7, 8, 10, 21) |
| **Cornélio a Lápide**, *Commentaria in Judices* | 21 capítulos, cada um com SYNOPSIS e comentário versículo a versículo; o Argumentum e o prefácio do livro entram em Jz 1 | ed. **Lyon** (Pelagaud), t. II, pp. ~95–201 (estimadas, ±3; página = folha − 8) | https://archive.org/details/commentariainscr02lapi (o mesmo OCR de Josué, linhas 12680–27663) | `jz-lat-lapide.py` | 21: Jz 1–21 |
| **Paterius** (Gregório Magno), *Liber testimoniorum* VI (Judicum) | 8 excertos de Gregório (Moralia etc.): I → 6; II → 6, 7 (aprox.); III → 13; IV → 16; V → 15; VI, VII → 16; VIII (Gabaá) → 20 | PL 79, 788 ss. | texto 8106 | `jz-lat-paterio.py` | 6: Jz 6, 7, 13, 15, 16, 20 |
| **São Cesário de Arles** (pseudo-Agostinho), Sermo XXXVI «De Gedeon» | o único sermão sobre Juízes dos 114 da Appendix de PL 39; §§1–3 Jz 6,11-27, §§4–5 o velo (Jz 6,36-40). Atribuição a Cesário (Morin) NÃO conferida | PL 39, 1815–1818 | texto 7338 | `jz-lat-cesario.py` | 1: Jz 6 |
| **São Jerônimo**, *De situ et nominibus locorum Hebraicorum*, «De libro Judicum» | 68 entradas em 11 seções alfabéticas; atribuição AUTOMÁTICA pelo nome do lugar na NV (mais difflib ≥ 0,8); 36 entradas sem capítulo vão para `_pistas-jeronimo.md` (Jz 1) | PL 23, 859– | texto 7154 | `jz-lat-jeronimo.py` | 32 entradas, Jz 1–20 (18 arquivos) |
| **Pedro Comestor**, *Historia scholastica*, Historia libri Judicum (acrescentado) | recontagem escolar com glosas de Josefo, Jerônimo, Beda; 21 «CAP.» (o IX é parte do VIII; o XX «Incidentia», história profana, descartado); DP com faixa por «CAP.» | PL 198, 1271–1296 | texto 11575 | `jz-lat-comestor.py` | 21: Jz 1–21 (aproximado) |

### O que NÃO é deste grupo (ficou com o grupo `modernos`)
Ambrósio (*De Spiritu Sancto* I, prólogo e §§1–11: o velo de Gedeão; *De viduis*: Débora; *De officiis*: Jefté), Jerônimo (passagens) e Agostinho em outras obras: `jz-mod-ambrosio.py`, `jz-mod-jeronimo.py`, `jz-mod-agostinho.py` (arquivos `ambrosio-passagens-sobre-juizes.md` etc.). Um script meu de Ambrósio foi rodado por engano, **sobrescreveu e apagou os arquivos `ambrosio-passagens-sobre-juizes.md` do grupo modernos** (Jz 4–7, 11, 13–16, 19 sobrescritos; 5, 20, 21 apagados); rodei `jz-mod-ambrosio.py` de novo, que os refez (12 arquivos), e apaguei o meu script. Conferir ao final com `ls juizes/*/base/ambrosio-passagens-sobre-juizes.md | wc -l` (12).
Pontos de Ambrósio que o modernos precisa ter: *De Spiritu Sancto* I, prólogo e §§1–11 (Jz 6, 7); III (Jz 7,16 e Sansão, Jz 13–16); *De viduis* (Jz 4); *De officiis* (Jefté, Jz 11; Gabaá, Jz 19).

### Ausências e pistas
- **Beda autêntico**: nenhum comentário a Juízes (só o pseudo-Beda, cópia de Isidoro). **Pedro Crisólogo** (Sermones, texto 7597): 1 menção (Jefté). **Máximo de Turim** (7652–7654): 1 menção a Gedeão e 2 a Sansão: nada que valha corte. **Cassiodoro, Glossa ordinária** (Walafrid): não há comentário a Juízes no Corpus Corporum.
- **Cesário/Agostinho (7338)**: Sansão, Débora, Jefté, Jael, Abimelec e Dalila não aparecem em nenhum outro sermão da Appendix (busca no texto inteiro).
- **Orígenes**: Jz 1 e 8–21 sem homilia (`_pistas-origenes.md`). A coleção latina de Rufino não vai além do Gedeão de Jz 7; há escólios gregos (grupo gregos).
- **Hugo**: sem nota sobre Jz 7, 8, 10, 21. **Isidoro/pseudo-Beda**: nada sobre Jz 1, 12, 17–21 (o Isidoro não trata do Apêndice, Jz 17–21).
- **Rábano**: Jz 12, 14, 17, 18 ausentes; Jz 19, 21 só pelo resumo do caput XXI.
- **Jz 17–21**: só Lápide, Ruperto (XXVI–XXVII, cobrem tudo junto), Comestor e Rábano (resumo), mais Jerônimo (Onomástico) e Hugo (17–20). **Jz 12**: só Lápide, Comestor, Jerônimo, Hugo, Agostinho não (nada). **Jz 21**: só Lápide, Comestor, Ruperto.

### Scripts na ordem de rodar
Todos com `systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/<script>`; o Lápide e a Orígenes baixam OCR do archive.org (1,9 MB e 7,5 MB), os demais usam o Corpus Corporum. Ordem sugerida (independentes entre si):
1. `jz-lat-origenes.py`, 2. `jz-lat-agostinho.py`, 3. `jz-lat-isidoro.py`, 4. `jz-lat-pseudobeda.py`, 5. `jz-lat-isidoro-alegorias.py`, 6. `jz-lat-rabano.py`, 7. `jz-lat-ruperto.py`, 8. `jz-lat-hugo.py`, 9. `jz-lat-lapide.py`, 10. `jz-lat-paterio.py`, 11. `jz-lat-cesario.py`, 12. `jz-lat-jeronimo.py`, 13. `jz-lat-comestor.py`.
Cuidado ao rodar **vários scripts seguidos**: `C.finalizar()` apaga, em cada capítulo, o arquivo de mesmo nome que a rodada atual não gravou; nomes distintos entre grupos evitam o choque (o meu `jz-lat-ambrosio.py` quebrou essa regra).

### Capítulos fracos (arquivos do grupo `latinos` por capítulo)
Jz 1: 8 · 2: 10 · 3: 11 · 4: 12 · 5: 12 · 6: 14 · 7: 12 · 8: 8 · 9: 9 · 10: 7 · 11: 11 · 12: **4** · 13: 11 · 14: 8 · 15: 12 · 16: 10 · 17: **5** · 18: **5** · 19: **5** · 20: 7 · 21: **3**.
Fracos: **Jz 21** (Lápide, Comestor, Ruperto), **Jz 12** (Lápide, Comestor, Hugo, Jerônimo), **Jz 17–19** (Lápide, Ruperto, Comestor, Hugo, Jerônimo; Rábano só no 19 pelo resumo) e Jz 10. Os de 1 e 2 são por conta de Rábano e Orígenes só começando em Jz 2,7.

### Armadilhas
- **Orígenes (OCR da GCS)**: os numerais dos títulos estão errados («HOMILIA I» na H2, «Il» na H3, «VW» na H5, «VI» na H7, «VII» na H8, «IX» na H9); faltam os títulos de H1 (começa em «Lector quidem praesentis lectionis») e H6 («HOMI1Lla I», «De cantico»). Posições achadas pelos cabeçalhos «in Lib. Iudicum Homilia N, §». Página P = imagem n(P+36). A referência «PG 12, 951–990» é de memória (a conferir).
- **Rábano**: o comentário tem 35 «caput» (14 + 21) que não coincidem com os capítulos; Jz 5 (o cântico) ocupa ~840 linhas do caput XIII (o maior bloco depois de Jefté); Jz 11 absorve o caput XV inteiro (~700 linhas: Agostinho sobre o voto de Jefté), onde Jz 10,6-18 abre; Jz 12 não é comentado.
- **Agostinho**: as questões do livro VII vão de 1 a 56; a q. 1 usa «[JUD. cap. I.]», as demais «[Ib. N, v]»; q. 17 tem dois capítulos («II, 10 23, et III, 1, 4»).
- **Lápide**: mesmo volume (Lyon) de Josué; o OCR perdeu o «SYNOPSIS» do cap. V (linha 16036, base 1) e estropiou o do XVIII («SYNOPSTC PITIS»); as linhas dos 21 «SYNOPSIS» estão fixas no script (base 0). Página impressa estimada ±3; folha do archive.org = página + 8.
- **Isidoro/pseudo-Beda**: sem referência bíblica; o mapa capítulo → Jz é por assunto (aproximado nos caps. I, II, VI). O pseudo-Beda no Corpus Corporum é o texto 8487; o permalink é `cps_2.AuInBe.QuSuLiJ2`.
- **Ruperto**: o cap. XXVIII (Rute) não entra; XXVI e XXVII entram inteiros em cada um dos capítulos 17–21.
- **Jerônimo, Onomástico**: o Corpus Corporum tem as seções com duas grafias («DE LIBRO JUDICUM» e «DE JUDICUM LIBRO»); 36 de 68 entradas ficaram sem capítulo (nomes de 1 Samuel, ou grafia de Jerônimo distante da NV).
- **Comestor**: o CAP. IX não tem título no Corpus (Abimelec está no VIII); o «Incidentia» (XX) é história profana e fica fora.
- O `C.finalizar()` depende do nome do arquivo: nome de arquivo e nome de grupo (`_ausentes-<grupo>`) distintos por obra.

## 4. Gregos e orientais
Scripts `jz-gregos-*.py` e `jz-ori-siriaco.py` em `pesquisa/ferramentas/base/`; módulo comum `_juizes_comum.py` (nenhum auxiliar novo foi preciso). Cada script baixa uma vez
para `pesquisa/cache/juizes/` (os PDFs do khazarzar, o OCR do archive.org de Procópio e de Efrém e o clone do Digital Syriac Corpus foram copiados do cache de Josué; Orígenes
e Peshitta de Juízes baixados) e grava `juizes/<ccc>/base/<autor>-<obra>.md`. Progresso por obra: `progresso-gregos.md`. A pré-pesquisa só corta; nada foi traduzido nem escolhido.

### Obras

| Obra | O que é e como se divide → Jz | Edição | Fonte | Script | base/ |
|---|---|---|---|---|---|
| **Teodoreto de Ciro**, *Quaestiones in Octateuchum*: *In Judices* | 28 perguntas curtas (resposta de 1–3 parágrafos). Mapa pergunta → Jz, lido do conteúdo: I–VI → 1 (título do livro; Jerusalém; Axa; Jobab; cidade das palmeiras; Judá e Recab); VII → 1 e 2 (por que as nações ficaram; o anjo em Bocim); VIII → 3; IX → 1 e 3 (Otoniel); X–XII → 4 (Jabin; Hasor; Débora profetisa); XIII–XV → 6 (a «força» de Gedeão; o novilho de Baal; o velo); XVI → 7; XVII → 8 (o efod); XVIII → 9 e 10 («semeou-a de sal»; os amonitas); XIX → 12 (Chibolet); XX → 11 (a filha de Jefté); XXI → 13 e 14; XXII → 14 (o mel no leão); XXIII → 15 (as raposas); XXIV–XXV → 17; XXVI → 18; XXVII → 20; XXVIII → 21 (as moças de Silo) | PG 80, ~485 ss.; o PDF segue Fernández Marcos–Sáenz-Badillos, Madri 1979 (sem colunas da PG; **citação curta**) | khazarzar `Theodoretus of Cyrrhus_PG 80-84/Quaestiones in Octateuchum.pdf` | `jz-gregos-teodoreto.py` | 18: Jz 1–4, 6–15, 17, 18, 20, 21 |
| **Procópio de Gaza**, *Commentarii in Octateuchum*: *In Judices* | catena (Orígenes, Cirilo, Teodoreto…) com o latim de Clauser em colunas paralelas; seletiva. Fronteiras lidas à mão nos lemas latinos «[V, 17.]» e nos assuntos: prefácio e Jz 1 → 1; 2 → 2; 3 → 3; 4 → 4; Jz 5 (o cântico de Débora lema a lema, 41 KB) → 5; 6 → 6; 7 → 7; 8 → 8; 9 → 9; Jefté → 11; Abdon (só uma nota) → 12; Manoé → 13; **peça única sobre Sansão (c. 1073–1079) → 14, 15 e 16** (entra inteira nos três); o levita → 19; a guerra contra Benjamim → 20. **Aproximado** nas pontas | PG 87/1, c. 1041–1081 (colunas estimadas pelos cabeçalhos do OCR) | https://archive.org/details/patrologiaecurs267unkngoog (OCR `_djvu.txt`, linhas 63427–66279) | `jz-gregos-procopio.py` | 17: Jz 1–9, 11–16, 19, 20 |
| **Orígenes** (grego), *Adnotationes in Judices* e *Selecta in Judices* | escólios de cadeia. Adnotationes (PG 17, 37 e 40): Jz 15,19 (a fonte na queixada), 20,21 (por que Israel é vencido) e 21,20-21 (o rapto de Silo). Selecta (PG 12, 949–952): 11,30 (voto de Jefté), 12,6 (Chibolet), 13,2 e 13,5/16,17 (o nazireu), 17,5 (efod e terafim), 20,21 | PG 17, 37 e 40; PG 12, 949–952 | khazarzar `Origenes_PG 11-17/Adnotationes in Judices.pdf` e `Selecta in Judices.pdf` | `jz-gregos-origenes.py` | 8: Jz 11, 12, 13, 15, 16, 17, 20, 21 |
| **São João Crisóstomo**, *In epistulam ad Hebraeos* hom. 27 e hom. 3 | hom. 27 sobre Hb 11,32 («Gedeão, Barac, Sansão, Jefté»: a fé, não a vida inteira) → Jz 4, 6, 11 e 13 (o mesmo corte); hom. 3 sobre Hb 2,2 (anjos «em Bocim, nos Juízes, em Sansão») → Jz 2 e 13 | PG 63, 186–187 (hom. 27) e ~35 (hom. 3) | khazarzar `John Chrysostom_PG 47-64/In epistulam ad Hebraeos.pdf` | `jz-gregos-crisostomo.py` | 6 arquivos: Jz 2 (hom. 3), 4, 6, 11 (hom. 27), 13 (hom. 3 e hom. 27) |
| **Santo Efrém** (atribuído), *In librum Judicum Explanatio* | comentário latino de Assemani (a partir do siríaco), por versículos, com leitura alegórica (Cristo, a Igreja); tudo o que o OCR traz. Fronteiras (BORDAS) lidas à mão nos lemas: 1 → 1; 2 → 2; Cusã/Otoniel/Aod/Samgar → 3; Jabin, Jael → 4; cântico de Débora → 5; 6; 7; 8; 9; Jefté → 11; efraimitas → 12; Manoé → 13; Sansão: 14, 15, 16; Micas → 17; os danitas → 18; o levita → 19; Benjamim → 20; moças de Silo → 21. **Sem Jz 10**. **Aproximado** nas pontas e em Jz 12–16 (várias páginas só em siríaco, sem latim no OCR) | Assemani, *Opera Syriaca et Latina* I, Roma 1737, pp. ~307–331 (estimadas) | https://archive.org/details/assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-1 (OCR, linhas 58280–62996) | `jz-gregos-efrem.py` | 20: Jz 1–9, 11–21 |
| **Afraates**, Rabbula, outros siríacos (pelo Digital Syriac Corpus) | busca por 4-gramas e 3-gramas raros da Peshitta de Juízes em ~630 textos, filtrada: só entra bloco com nome próprio (Gedeão, Sansão, Débora, Sísara, Abimeleque, Otoniel, Dalila, Manoé, Jefté) ou com 3+ versículos reconhecidos. Passou: Afraates Dem. 7, 11, 14, 15, 23; Rabbula (carta a Gamalino); Anton de Tagrit (*Sobre a Providência*); João o Solitário (*Diálogo sobre a Alma*); memra anônimo 28. **Falso positivo possível**: confira o bloco | Parisot, PS I (1894) e as edições do corpus | https://syriaccorpus.org/<n>; Peshitta ETCBC `Judges.txt` | `jz-ori-siriaco.py gravar` | 16 arquivos `…-juizes.md`: Jz 2, 4, 5, 6 (2), 7 (2), 9 (2), 10, 11 (2), 15 (2), 18, 19 |
| Pistas gregas e siríacas (só referência) | ver «Pistas» abaixo | — | — | `jz-gregos-pistas.py`, `jz-ori-siriaco.py` | `_pistas-gregos-pistas.md` (Jz 1–21) e `_pistas-jz-ori-siriaco.md` |

### Correspondências e cortes que conferem

- **Teodoreto q. XXVIII = Orígenes, Adnotationes, ΚΕΦ. ΚΑʹ (Jz 21,20-21)**: é o mesmo texto (o escólio é tomado da obra de Teodoreto). Também **Orígenes, Selecta (Jz 20,21) = Adnotationes (ΚΕΦ. Κʹ)**.
- **Procópio** (c. 1073–1081) retoma Teodoreto q. XXI–XXIII (Sansão) e a pergunta de Jefté; o fim (c. 1079–1080) é a justiça de Deus nos dois lados da guerra contra Benjamim, em paralelo com o escólio de Orígenes (Jz 20,21).
- **Efrém (atribuído)** repete a leitura alegórica de Sansão como Cristo (o leão, o mel, a queixada, as portas de Gaza) que aparece em Isidoro/pseudo-Beda (grupo dos latinos).

### Ausências conferidas (também em `_ausentes-gregos-*.md` e `_ausentes-gregos-pistas.md`)

- Teodoreto: nada em Jz 5, 16, 19. Procópio: nada em Jz 10, 17, 18, 21 (seletivo). Efrém: nada em Jz 10. Orígenes grego: nada em Jz 1–10 (exceto o que está nas homilias latinas), 14, 18, 19.
- **Orígenes, *Homiliae in Judices***: não há PDF grego no khazarzar (404); o texto completo é o latim de Rufino (grupo dos latinos).
- Conferidos por palavras-chave de Juízes, **sem achado**: Cirilo de Alexandria, *De adoratione* (PG 68); Gregório de Nissa, *Vida de Moisés* e *In diem luminum*; Crisóstomo, *In Jordanem*, *In sanctam theophaniam*, *De baptismo Christi*; Dídimo, extrato do PDF de PG 39 (3 KB, de Gênesis). A *Glaphyra* de Cirilo só vai até o Deuteronômio.

### Pistas (a CONFERIR; nada baixado)

- Catena de Nicéforo Teotoques (Leipzig 1772–1773, 2 vols.): não está no khazarzar; precisa de Google Books / archive.org.
- Josefo, *Antiquitates* V (contexto, não é Padre). Clemente de Alexandria, *Strom.* I, 21 (cronologia dos Juízes); Eusébio, *Onomasticon* (lugares).
- Jefté: Crisóstomo, *De statuis* hom. 14–15 (juramentos), a conferir. Gedeão e o velo: Romano o Melode, Proclo de Constantinopla (hinografia e homilias marianas), a conferir.
- Siríacos fora da comunhão com Roma (só pista): Dionísio bar Salibi, *Comentário literal a Juízes* (https://syriaccorpus.org/235, ~16 KB); Narsai, *Sobre Sansão* (https://syriaccorpus.org/101); Isho`dad de Merv (Gibson, vol. de Juízes: **sem tradução acessível no corpus**, não conferido); Teodoro bar Koni; Jacó de Sarug (memre de Bedjan não conferidos).
- Teodoro de Mopsuéstia e Diodoro de Tarso: possíveis fragmentos de catena sobre Juízes, não localizados.

### Scripts na ordem de rodar

```
cd wt   # worktree
systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-gregos-teodoreto.py
systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-gregos-procopio.py
python3 -I -X utf8 pesquisa/ferramentas/base/jz-gregos-origenes.py
python3 -I -X utf8 pesquisa/ferramentas/base/jz-gregos-crisostomo.py      # precisa de cache/juizes/cris-heb.pdf.txt (copiado de cache/josue; o PDF baixa de novo se faltar)
python3 -I -X utf8 pesquisa/ferramentas/base/jz-gregos-efrem.py
python3 -I -X utf8 pesquisa/ferramentas/base/jz-ori-siriaco.py gravar     # clona o Digital Syriac Corpus (48 MB) se não houver
python3 -I -X utf8 pesquisa/ferramentas/base/jz-gregos-pistas.py
```

### Capítulos fracos (poucos textos gregos/orientais)

- **Jz 10**: só Teodoreto (q. XVIII, parte do capítulo) e achados siríacos de Afraates (falso positivo provável); Procópio e Efrém não comentam.
- **Jz 18**: Efrém (curto, 1 KB) e Teodoreto (q. XXVI); nenhum Procópio.
- **Jz 12**: Efrém, Teodoreto q. XIX, Orígenes (Chibolet) e uma nota de Procópio (Abdon).
- **Jz 5**: só Procópio (41 KB, o cântico) e Efrém; nada de Teodoreto (pergunta sobre Débora está em Jz 4).
- **Jz 17, 19, 21**: Teodoreto/Efrém/Orígenes em trechos curtos.

### Armadilhas

- **Procópio**: o OCR intercala o grego (ruim: letras trocadas) e o latim (bom); as colunas são estimadas; o comentário a Jz 14–16 é uma peça só (entra nos três capítulos, cortar à mão); as fronteiras de Jz 2–3 e 6–8 são ±poucas linhas.
- **Efrém**: «s longo» no OCR (f = s) e o siríaco em colunas vira lixo (cortado por proporção de letras latinas ≥ 90%); em Jz 12–16 há páginas só em siríaco: o latim daquelas faltou. «CAP. N.» do OCR não vale. Atribuição incerta («atribuído»).
- **Teodoreto (khazarzar)**: edição moderna (1979), possível direito autoral: citação curta. Números soltos no texto (290, 301…) são páginas da edição, não colunas da PG.
- **Orígenes (khazarzar)**: escólios de cadeia, atribuição incerta; o PDF tem marcas «17.37», «12.949» de coluna da PG.
- **Peshitta ETCBC `Judges.txt`**: tem muitos versículos «comuns» («os filhos de Israel disseram…»); por isso o filtro do script é por nome próprio ou 3+ versículos; falsos positivos mesmo assim (Dem. 14 em Jz 2/4–6, *Diálogo sobre a Alma* em Jz 11/18). Jz 1,10-15 = Js 15,13-19 e Jz 2,6-9 = Js 24,28-31 são paralelos de Josué: citações podem ser de lá.
- **khazarzar**: o texto do `pdftotext` vem em Unicode não normalizado: NFC antes de procurar frases gregas; rodapé do projeto («Ερευνητικό έργο…») no meio do texto.
- **Crisóstomo hom. 3**: o corte começa na primeira ocorrência de «Εἰ γὰρ ὁ δι᾽ ἀγγέλων λαληθεὶς» (4 KB), maior do que a passagem de Juízes; cortar à mão.

## 5. Passagens dos Padres latinos e pistas modernas
Scripts `jz-mod-*.py` em `pesquisa/ferramentas/base/`. Saída em `pesquisa/juizes/<ccc>/base/`. Só baixa e corta; nada traduzido nem escolhido.
Cache: `pesquisa/cache/juizes/` (Corpus Corporum `cc_*.txt` copiados dos outros livros) e `cache/juizes/modernos/` (`catecismo`, `liturgia` copiados do Levítico; `do` e `santos` ligados ao do Levítico).


Numeração: a da Nova Vulgata; Vulgata, Clementina, LXX e as notas de Migne («Judic. N») têm a mesma divisão de capítulos (versículos a conferir).
Corte dos Padres: por **nota de Migne** «N: (Judic. XIV, 14)» (o parágrafo da chamada [N]) e por **palavra-chave latina** por capítulo (`REGRAS` em
`_juizes_mod_passagens.py`: nomes e expressões como Aod/Eglon, Debora/Sisara/Jahel, Gedeon/vellus, Jephte, Sibboleth, Manue, Samson/leo/maxilla/Dalila/columnas, Michas,
Laïs, Gabaa, Jabes Galaad). Cada trecho é o parágrafo com as notas, limitado a ~3500 caracteres: APROXIMADO. Até 3–4 trechos por (capítulo, obra), notas primeiro.

| Obra | O que é e como se divide → Jz | Edição | Fonte | Script | base/ |
|---|---|---|---|---|---|
| Agostinho, outras obras (De civitate Dei, Contra Faustum, Contra Adimantum, Contra Gaudentium, De Trinitate, De Genesi ad litteram, Enarrationes, Tractatus in Ioan., Sermones, Cartas, pseudo-Agostinho…; ~30 obras) | passagens que citam ou comentam Juízes, por capítulo (Sansão e o suicídio, De civ. Dei I, 21 e 26; Jefté; Gedeão) | PL 26–45 (Migne) | Corpus Corporum (mlat.uzh.ch), idno no cabeçalho de cada arquivo | `jz-mod-agostinho.py` | `agostinho-passagens-sobre-juizes.md` (Jz 2, 4, 6–11, 13–17, 19; 76 trechos) |
| Ambrósio (De officiis I, 40–41 sobre o voto de Jefté; Expositio in Lucam, Sl 118, cartas, De virginibus, De Spiritu Sancto…; 23 obras) | idem | PL 14–17 | Corpus Corporum | `jz-mod-ambrosio.py` | `ambrosio-passagens-sobre-juizes.md` (Jz 4–7, 11, 13–16, 19–21; 69 trechos) |
| Jerônimo (cartas, comentários a Isaías, Ezequiel, Mateus, Jeremias, profetas menores, Paulo, Eclesiastes; Adv. Iovinianum, Dial. c. Pelagianos…; 23 obras) | idem | PL 22–26 | Corpus Corporum | `jz-mod-jeronimo.py` | `jeronimo-passagens-sobre-juizes.md` (Jz 1, 3–9, 11, 13, 14, 16, 17, 19, 21; 112 trechos) |
| Outros Padres (Tertuliano, Cipriano, Hilário, Zeno, Cromácio, Cassiano, Leão, Crisólogo, Salviano, **Gregório Magno**: Moralia, Hom. Ev., Hom. Ez., Regula pastoralis, Cartas, Dialogi; Beda, Isidoro, Alcuíno) | idem; o autor e a obra vão no rótulo de cada trecho | PL 1–100 | Corpus Corporum | `jz-mod-padres.py` | `padres-passagens-sobre-juizes.md` (Jz 2–7, 9, 11, 13, 15, 16; 50 trechos) |
| Tomás de Aquino, *Suma teológica* (toda, 83 páginas) | peças (objeção, sed contra, corpo, resposta) que citam «Judic. N»: II-II q. 64 a. 5 (Sansão), q. 88 a. 2 (o voto de Jefté), q. 95, 97, 125, 174, 177; I q. 108 a. 7; I-II q. 105 a. 1; III q. 69 a. 3 etc.; 17 peças | Corpus Thomisticum (latim; direitos a conferir) | corpusthomisticum.org/sthNNNN.html | `jz-mod-suma.py` | `tomas-suma-pecas-que-citam-juizes.md` (Jz 3–7, 11, 14–16); pistas por nome (sem «Judic.») em `_pistas-modernos-suma.md` (Jz 6, 16) |
| Catecismo (pt-PT, vatican.va) | só pista | CIC | vatican.va/archive/cathechism_po | `jz-mod-pistas.py` | `_pistas-modernos.md`: § 332 (Jz 6,11-24 e Jz 13), § 206 (Jz 13,1) |
| Lecionário (1981) e Ofício das Leituras | Missa: Jz 2,11-19; 6,11-24a; 9,6-15; 11,29-39a; 13,2-7.24-25a (dias de semana); Ofício: Jz 2,6–3,4; 4,1-24; 6,1-6.11-24a; 6,33-40 e 7,1-8.16-22a; 8,22-23.30-32 e 9,1-15.19-20; 13,1-25; 16,4-6.16-31 | tabelas de Felix Just | catholic-resources.org | `jz-mod-pistas.py` | `liturgia.md` (Jz 2, 3, 4, 6–9, 11, 13, 16) |
| Papas e Concílio | Francisco, *Evangelii gaudium* § 187 e Leão XIV, *Dilexi te* § 8 (Jz 3,15); *Gaudete et exsultate* § 3 (Gedeão, Hb 11); só pista | vatican.va | cache `modernos/papas` | `jz-mod-pistas.py` | `_pistas-modernos.md` (Jz 3, 6) |
| Missal e Breviário antigos (Divinum Officium) | nenhuma leitura de Juízes localizada (só 1 Sm 12,11 cita «Jefté») | | cache `modernos/do` | `jz-mod-pistas.py` | `_ausentes-modernos.md` em Jz 1 |
| Escrivá | índice bíblico: nenhuma citação de Juízes; no corpus, só Amigos de Deus 286 (Débora, com Judite e Ester) | escriva.org | cache `base/escriva` | `jz-mod-escriva.py` | `_pistas-modernos-escriva.md` em Jz 4 |

### Scripts, na ordem de rodar
Todos com `systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/<script>` (cada um leva de 1 a 30 s):
1. `jz-mod-agostinho.py`, 2. `jz-mod-ambrosio.py`, 3. `jz-mod-jeronimo.py`, 4. `jz-mod-padres.py` (auxiliar `_juizes_mod_passagens.py`)
5. `jz-mod-suma.py`, 6. `jz-mod-pistas.py` (o `baixar` só se faltar `cache/juizes/modernos/{catecismo,liturgia}`), 7. `jz-mod-escriva.py`

### Ausências
- Escrivá: nenhuma citação explícita de Jz (índice sem a seção «Juízes»; só a pista de Débora). Missal/Breviário antigos: nada.
- Santos modernos sem texto localizado (Boaventura, Francisco de Sales, Newman, Afonso, Bossuet, Belarmino, Bento XVI): só uma pista «A CONFERIR» de memória (Jael e Débora em Maria; Sansão e Gedeão como figuras de Cristo) em `_pistas-modernos.md` de Jz 1. Nada entra como texto.
- Papas: não varridos audiências, Angelus e homilias (a busca do vatican.va não funciona por script).
- Beda, Isidoro, Cassiano, Leão etc. entram só no que as palavras-chave acham; Moralia de Gregório (maior fonte sobre Gedeão e Sansão) tem só até 3 trechos por obra e capítulo.

### Armadilhas
- Corte por palavra-chave APROXIMADO. Nome sem contexto é atribuído assim: Sansão a Jz 16 (pode ser 13–15), Gedeão a Jz 6 (pode ser 7–8), Débora a Jz 4 (pode ser 5), Jefté a Jz 11. «Debora» também é a ama de Rebeca (Gn 35) e «Michas» o profeta Miqueias em algumas notas: conferir.
- A regra do velo exige `\bvellus\b`; antes pegava «convellere» (falso positivo). Cuidado com qualquer nome curto sem `\b`.
- Rótulo «Agostinho, [pseudo-Agostinho]…» (curto do autor + nome da obra duvidosa): só cosmético.
- «Jud» das notas e das rubricas do Breviário é a Epístola de Judas: o regex de notas exige numeral romano depois (Jud. IV...) e pode ainda pegar Judas com «Jud. I»; conferir notas «(Jud. I, 9)».
- A numeração de versículos da LXX/Vulgata em Jz 5, 9, 11, 16 difere pontualmente da NV: o capítulo vai certo, o versículo a conferir.
- Corpus Thomisticum: texto latino com direitos da edição; antes de levar ao site, conferir.

### Capítulos fracos (sem passagem moderna ou só pista)
- Jz 12 e 18: nada (nenhum Padre, nenhuma pista; Sibboleth, Abdon, Laís).
- Jz 10, 20: um só autor (Agostinho em 10; Ambrósio em 20).
- Jz 1 e 21: só Jerônimo (1) e Ambrósio e Jerônimo (21), 1 trecho cada.
- Jz 2, 3, 8, 17, 19: poucos autores (2: Agostinho e Padres; 3: Jerônimo, Padres, Suma; 8: Agostinho e Jerônimo; 17 e 19: Agostinho, Jerônimo, Ambrósio em 19).
- Mais forte: Jz 6 (Gedeão), 11 (Jefté), 14–16 (Sansão), 4 (Débora).
