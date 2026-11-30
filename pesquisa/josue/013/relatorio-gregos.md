# Js 13: relatório do grupo gregos (2026-11-30)

**6 achados** em `achados-gregos.json`. Nenhum autor novo (ids: origenes, teodoreto). Direitos: Orígenes «domínio público»; Teodoreto «citação curta» (texto da ed. de 1979, igual ao da PG 80; o excerto vai até 3 frases).

## O que entrou (uma linha cada)
- **Trecho 1**
  - Orígenes, Homilia XVI, 1 (vv. 1; relevância 2): Josué é chamado «avançado em dias» não só pela idade: ancião, na Escritura, é quem amadureceu em sabedoria e avança sempre para a perfeição.
  - Orígenes, Homilia XVI, 3 (vv. 1; relevância 3): Entre «a terra descansou» e «resta muita terra» não há contradição: Cristo já tomou a terra pela semente da palavra e a tomará toda na segunda vinda.
  - Orígenes, Homilia XVI, 4 (vv. 6; relevância 1): Os sidônios, «caçadores», são as potências que armam laços às almas; o Senhor promete expulsá-las, e então cada um descansará sob a sua videira.
- **Trecho 2**
  - Orígenes, Homilia XVII, 2 (vv. 14, 33; relevância 3): Os levitas, que não recebem terra porque o Senhor é a sua herança, figuram os poucos que, dedicados à sabedoria, iluminam o caminho dos mais simples.
  - Orígenes, Homilia XVII, 3 (vv. 14, 33; relevância 3): Levi, sem terra, mora entre os que têm terra: os leigos sustentam os sacerdotes para que estes possam dedicar-se à Palavra, e os sacerdotes dão em troca os bens do céu.
  - Teodoreto de Ciro, Questões sobre Josué, XVI (vv. 8, 15; relevância 2): Rúben, Gad e Manassés, os primogênitos, recebem a sua parte por Moisés, mas passam armados à frente dos outros, como os judeus que creram levaram a salvação às nações.

## Atenção na seleção
- Origenes aparece em 5 de 6 achados: o grupo gregos não tem outro autor que comente Js 13. Se for preciso cortar, sai o H16 §4 (sidônios, relevância 1).
- H17 §2 e §3 dizem coisas diferentes (o ensino dos mais sábios; o sustento mútuo de clérigos e leigos).

## Quem não comenta
- Procópio de Gaza (catena): é Orígenes copiado (H16, H17, H18, H20, H22); não vai ao site como autor à parte.
- Efrém (atribuído, Assemani): há texto, mas o OCR do latim vem misturado com o siríaco e as notas; não se conferiu na imagem e não entrou (ver pistas).
- Afraates: os blocos «reconhecidos» pela máquina são falsos positivos (listas de anos dos juízes, Dem. 23; Amalec e Hamã, Dem. 3).
- Clemente Romano, Justino, Irineu, Eusébio, Atanásio, Basílio, os Gregórios, Crisóstomo, Cirilo, Isidoro de Pelúsio, Padres do deserto, Romano, Jacó de Sarug, hinografia bizantina: nada sobre estes capítulos (busca por palavra no corpus).
- Teodoreto: só a pergunta XVI, que fala do que Moisés repartiu a leste do Jordão.

## Para outros capítulos
- Js 14,2–3 e 14,6: Orígenes H17 §1 (a herança terrena que cessa; Jerusalém e o templo) não entrou (polêmica contra os judeus); está em `013/base`.
- Js 15: Teodoreto XVI (jebuseus) vai em Js 15 (achado próprio).

## Como se procurou
- Partiu-se de `BASE.md` e de `base/` do capítulo (Orígenes pelo OCR da GCS 30, grego de Teodoreto e dos fragmentos de Orígenes, Efrém atribuído, Procópio, Afraates).
- Segunda testemunha do latim de Orígenes: OCR da PG 12 (Delarue/Lommatzsch; `PRINC/pesquisa/cache/josue/gregos/pg12.txt`, de archive.org `migne-patrologiae-cursus-completus-series-graeca-t.-12-1857`). A numeração das homilias é a da GCS (H16 = Js 13,1; H17 = Levi; H18 = Js 14; H19 = limites de Judá; H20 = Caleb, Hebron, Axa; H21 = jebuseus; H22 = Efraim); a da PG é uma unidade acima.
- O latim de Orígenes foi transcrito da GCS (Baehrens 1921, domínio público) e comparado palavra a palavra com os dois OCR por script (`gregos/ver2.py`); o grego (Teodoreto e fragmentos de Orígenes) foi comparado letra a letra, sem acento, com o texto-fonte (as quebras de linha foram unidas).
- Conferido na imagem da GCS (archive.org, página P = imagem n(P+36)): pp. 405, 410, 423 e 434–438. Os demais trechos de Orígenes foram conferidos só por OCR×OCR; as páginas citadas vêm dos cabeçalhos do OCR e podem errar em 1.
- Busca no corpus grego já convertido (911 obras do khazarzar, `cache/genesis/gregos`) por Χαλεβ, Χεβρων, Ἰεβουσαῖοι, Γοθονιηλ etc.: só Números 13–14 e citações de passagem (Crisóstomo *In Mt*, *In Hebr.*, *De remissione*; Gregório Nazianzeno *De vita sua*; Cirilo *Epist. pasch.*, *De ador.*), nada que comente Josué.
- `rep.py` (8 palavras seguidas, como o `conferir`) não acusa repetição com `conteudo/`. Dois cortes foram refeitos por causa do que já está publicado: Orígenes H18 §§2–3 (início, em Nm 13) e Teodoreto XVI (primeira metade, em Js 12).
