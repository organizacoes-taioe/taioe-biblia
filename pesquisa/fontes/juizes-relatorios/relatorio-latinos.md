# Juízes: relatório do grupo `latinos` (pré-pesquisa de 2026-12-08)

Scripts `pesquisa/ferramentas/base/jz-lat-*.py`; módulo comum `_juizes_comum.py`; auxiliar `_juizes_lat.py` (cópia de `_levitico_lat.py`: corte de comentário corrido por 4-gramas da Nova Vulgata de Juízes, palavras-chave e faixas por capítulo; só Rábano e Comestor o usam).
Cada script grava `juizes/<ccc>/base/<autor>-<obra>.md`, `_ausentes-<grupo>.md` e `_pistas-<grupo>.md`. Download único em `pesquisa/cache/juizes/` (os `cc_*.txt` já baixados para Josué foram copiados do cache de Josué).
A pré-pesquisa só baixa e corta: não traduz nem escolhe.

## 1. Numeração
Nova Vulgata = hebraico = Vulgata nos 21 capítulos; Orígenes (Rufino) cita a Vetus Latina/LXX (entre «>…<»). Agostinho (*Quaestiones*, *Locutiones*), Rábano, Lápide e Ruperto seguem a Vulgata.

## 2. As obras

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

## 3. O que NÃO é deste grupo (ficou com o grupo `modernos`)
Ambrósio (*De Spiritu Sancto* I, prólogo e §§1–11: o velo de Gedeão; *De viduis*: Débora; *De officiis*: Jefté), Jerônimo (passagens) e Agostinho em outras obras: `jz-mod-ambrosio.py`, `jz-mod-jeronimo.py`, `jz-mod-agostinho.py` (arquivos `ambrosio-passagens-sobre-juizes.md` etc.). Um script meu de Ambrósio foi rodado por engano, **sobrescreveu e apagou os arquivos `ambrosio-passagens-sobre-juizes.md` do grupo modernos** (Jz 4–7, 11, 13–16, 19 sobrescritos; 5, 20, 21 apagados); rodei `jz-mod-ambrosio.py` de novo, que os refez (12 arquivos), e apaguei o meu script. Conferir ao final com `ls juizes/*/base/ambrosio-passagens-sobre-juizes.md | wc -l` (12).
Pontos de Ambrósio que o modernos precisa ter: *De Spiritu Sancto* I, prólogo e §§1–11 (Jz 6, 7); III (Jz 7,16 e Sansão, Jz 13–16); *De viduis* (Jz 4); *De officiis* (Jefté, Jz 11; Gabaá, Jz 19).

## 4. Ausências e pistas
- **Beda autêntico**: nenhum comentário a Juízes (só o pseudo-Beda, cópia de Isidoro). **Pedro Crisólogo** (Sermones, texto 7597): 1 menção (Jefté). **Máximo de Turim** (7652–7654): 1 menção a Gedeão e 2 a Sansão: nada que valha corte. **Cassiodoro, Glossa ordinária** (Walafrid): não há comentário a Juízes no Corpus Corporum.
- **Cesário/Agostinho (7338)**: Sansão, Débora, Jefté, Jael, Abimelec e Dalila não aparecem em nenhum outro sermão da Appendix (busca no texto inteiro).
- **Orígenes**: Jz 1 e 8–21 sem homilia (`_pistas-origenes.md`). A coleção latina de Rufino não vai além do Gedeão de Jz 7; há escólios gregos (grupo gregos).
- **Hugo**: sem nota sobre Jz 7, 8, 10, 21. **Isidoro/pseudo-Beda**: nada sobre Jz 1, 12, 17–21 (o Isidoro não trata do Apêndice, Jz 17–21).
- **Rábano**: Jz 12, 14, 17, 18 ausentes; Jz 19, 21 só pelo resumo do caput XXI.
- **Jz 17–21**: só Lápide, Ruperto (XXVI–XXVII, cobrem tudo junto), Comestor e Rábano (resumo), mais Jerônimo (Onomástico) e Hugo (17–20). **Jz 12**: só Lápide, Comestor, Jerônimo, Hugo, Agostinho não (nada). **Jz 21**: só Lápide, Comestor, Ruperto.

## 5. Scripts na ordem de rodar
Todos com `systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/<script>`; o Lápide e a Orígenes baixam OCR do archive.org (1,9 MB e 7,5 MB), os demais usam o Corpus Corporum. Ordem sugerida (independentes entre si):
1. `jz-lat-origenes.py`, 2. `jz-lat-agostinho.py`, 3. `jz-lat-isidoro.py`, 4. `jz-lat-pseudobeda.py`, 5. `jz-lat-isidoro-alegorias.py`, 6. `jz-lat-rabano.py`, 7. `jz-lat-ruperto.py`, 8. `jz-lat-hugo.py`, 9. `jz-lat-lapide.py`, 10. `jz-lat-paterio.py`, 11. `jz-lat-cesario.py`, 12. `jz-lat-jeronimo.py`, 13. `jz-lat-comestor.py`.
Cuidado ao rodar **vários scripts seguidos**: `C.finalizar()` apaga, em cada capítulo, o arquivo de mesmo nome que a rodada atual não gravou; nomes distintos entre grupos evitam o choque (o meu `jz-lat-ambrosio.py` quebrou essa regra).

## 6. Capítulos fracos (arquivos do grupo `latinos` por capítulo)
Jz 1: 8 · 2: 10 · 3: 11 · 4: 12 · 5: 12 · 6: 14 · 7: 12 · 8: 8 · 9: 9 · 10: 7 · 11: 11 · 12: **4** · 13: 11 · 14: 8 · 15: 12 · 16: 10 · 17: **5** · 18: **5** · 19: **5** · 20: 7 · 21: **3**.
Fracos: **Jz 21** (Lápide, Comestor, Ruperto), **Jz 12** (Lápide, Comestor, Hugo, Jerônimo), **Jz 17–19** (Lápide, Ruperto, Comestor, Hugo, Jerônimo; Rábano só no 19 pelo resumo) e Jz 10. Os de 1 e 2 são por conta de Rábano e Orígenes só começando em Jz 2,7.

## 7. Armadilhas
- **Orígenes (OCR da GCS)**: os numerais dos títulos estão errados («HOMILIA I» na H2, «Il» na H3, «VW» na H5, «VI» na H7, «VII» na H8, «IX» na H9); faltam os títulos de H1 (começa em «Lector quidem praesentis lectionis») e H6 («HOMI1Lla I», «De cantico»). Posições achadas pelos cabeçalhos «in Lib. Iudicum Homilia N, §». Página P = imagem n(P+36). A referência «PG 12, 951–990» é de memória (a conferir).
- **Rábano**: o comentário tem 35 «caput» (14 + 21) que não coincidem com os capítulos; Jz 5 (o cântico) ocupa ~840 linhas do caput XIII (o maior bloco depois de Jefté); Jz 11 absorve o caput XV inteiro (~700 linhas: Agostinho sobre o voto de Jefté), onde Jz 10,6-18 abre; Jz 12 não é comentado.
- **Agostinho**: as questões do livro VII vão de 1 a 56; a q. 1 usa «[JUD. cap. I.]», as demais «[Ib. N, v]»; q. 17 tem dois capítulos («II, 10 23, et III, 1, 4»).
- **Lápide**: mesmo volume (Lyon) de Josué; o OCR perdeu o «SYNOPSIS» do cap. V (linha 16036, base 1) e estropiou o do XVIII («SYNOPSTC PITIS»); as linhas dos 21 «SYNOPSIS» estão fixas no script (base 0). Página impressa estimada ±3; folha do archive.org = página + 8.
- **Isidoro/pseudo-Beda**: sem referência bíblica; o mapa capítulo → Jz é por assunto (aproximado nos caps. I, II, VI). O pseudo-Beda no Corpus Corporum é o texto 8487; o permalink é `cps_2.AuInBe.QuSuLiJ2`.
- **Ruperto**: o cap. XXVIII (Rute) não entra; XXVI e XXVII entram inteiros em cada um dos capítulos 17–21.
- **Jerônimo, Onomástico**: o Corpus Corporum tem as seções com duas grafias («DE LIBRO JUDICUM» e «DE JUDICUM LIBRO»); 36 de 68 entradas ficaram sem capítulo (nomes de 1 Samuel, ou grafia de Jerônimo distante da NV).
- **Comestor**: o CAP. IX não tem título no Corpus (Abimelec está no VIII); o «Incidentia» (XX) é história profana e fica fora.
- O `C.finalizar()` depende do nome do arquivo: nome de arquivo e nome de grupo (`_ausentes-<grupo>`) distintos por obra.
