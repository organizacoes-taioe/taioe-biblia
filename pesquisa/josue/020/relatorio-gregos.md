# Js 20: relatório do grupo gregos (2026-11-30)

**3 achados** em `achados-gregos.json`. Nenhum autor novo (ids: cirilo, atanasio). Direitos: domínio público (o texto digital da «Ψηφιακή Πατρολογία», Univ. do Egeu, 2006, é de uso livre com a fonte indicada). Nenhum Padre comenta Js 20 de propósito: os excertos tratam do instituto das cidades de refúgio (Nm 35; Dt 19) e valem para Js 20 sem depender do outro livro, pois cada um diz por si o que é a cidade de refúgio e a morte do sumo sacerdote.

## O que entrou (uma linha cada)
- **Trecho 1 (vv. 1–9)**
  - Cirilo de Alexandria, *Collectio dictorum Veteris Testamenti* (relevância 3): o homicida involuntário fica na cidade de refúgio até morrer o sumo sacerdote; assim ficaram no Hades as almas dos justos até a morte de Cristo. Obra de atribuição discutida (Cirilo?).
  - Cirilo, fragmento sobre Mt 27,51-54 (relevância 2): a Lei já olhava para a morte de Cristo, que devolve à pátria, a Jerusalém do alto.
  - Atanásio, *Apologia da sua fuga* § 11 (relevância 2): a Lei mandou separar cidades de refúgio para os perseguidos até a morte; o Verbo repete: «fugi para outra».

## Atenção na seleção
- Cirilo tem 2 dos 3. Os dois dizem o mesmo (morte do sumo sacerdote = morte de Cristo): se o principal quiser só um, ficar com a *Collectio* (mais completa); o fragmento de Mt tem a nota própria da volta à pátria.
- Não se repete nada de Nm 35 e Dt 4/19 publicados: o *De adoratione* VIII, 581 (Cirilo, «homicidas da própria alma») já está em Nm 35 e não entrou; os demais excertos de Nm 35 (Orígenes, Teodoreto, Gregório Magno etc.) idem.

## Quem não comenta (ou ficou fora)
- Máximo, o Confessor (?), *Ἐρωταποκρίσεις* 29 (PG 91, texto da Univ. do Egeu): as seis cidades de refúgio e por que três ficam além do Jordão, com uma alegoria (tirania, engano, ignorância → cidades da temperança, da experiência e do aprendizado; o sumo sacerdote que morre = Cristo, quando chegamos à impassibilidade). **Não entrou**: alegoria em muitas etapas, e a obra é de atribuição incerta. Pista.
- Cirilo, *In Ioannem* (sobre Jo 18,39, Barrabás): cita Nm 35,22-25 inteiro, mas para falar do costume de soltar um preso; não entrou.
- Cirilo, *In XII prophetas* (a Lei obriga o sumo sacerdote a ficar na cidade de refúgio): passagem de passagem.
- Basílio, *Ep.* 217 (cânon sobre o homicida involuntário), Crisóstomo e Atanásio (*Synopsis*, que só lista o conteúdo do livro): sem comentário a Js 20. Clemente de Alexandria, *Strom.* II, 14: trata do homicídio involuntário em geral, sem as cidades.
- Teodoreto (nenhuma pergunta sobre Js 20; as de Nm 35 já estão publicadas), Procópio (pula Js 20), Efrém (a nota de Assemani sobre as cidades de refúgio está na p. 306, que o archive.org não traz digitalizada: não conferida), Afraates, Clemente Romano, Justino, Irineu, Eusébio, os Gregórios, Isidoro de Pelúsio, Padres do deserto, Romano, Jacó de Sarug, hinografia: nada.
- Hb 6,18 («refugiar-nos»): Crisóstomo comenta a carta aos Hebreus, mas sem as cidades de refúgio; fora do capítulo.

## Para outros capítulos
- Nm 35 / Dt 19: Máximo, *Ἐρωταποκρίσεις* 29 (acima), caso o principal queira retomar.

## Como se procurou
- Partiu-se de `BASE.md` e de `base/` do capítulo. O latim de Orígenes (Rufino) foi transcrito **da imagem da GCS 30** (Baehrens 1921, archive.org `origenes-werke.-bd-7-1921`, página P = imagem n(P+36)); as páginas citadas foram todas lidas na imagem (o OCR da GCS tem lacunas nessas páginas). Onde a GCS e a PG 12 diferem (ex.: «ex Zelpha», não «ex Lia», em H26 §3), seguiu-se a GCS.
- O grego (Teodoreto, Cirilo, Atanásio) foi comparado letra a letra, sem acento, com o texto-fonte (`gregos/verg.py`); as quebras de linha e os números de página soltos foram unidos.
- Busca no corpus grego já convertido (966 obras, `cache/genesis/gregos`, índice próprio em `~/.cache/taioe-cont-js18-22/gregos/idx.pkl`) por frases do capítulo em grego normalizado: ver cada capítulo.
- Frases buscadas: φυγαδευτήρι-, ἀγχιστεύ-, πόλεις τῶν φυγάδων / καταφυγῆς, ἐξ πόλεις, τρεῖς πόλεις, ἀκουσίως φονεύ-, μέχρι τελευτήσῃ ὁ ἀρχιερεύς. Acharam-se as passagens acima; as demais ocorrências de «φυγαδευτήριον» são metáforas (hino, oração, o sangue de Cristo contra os demônios).
