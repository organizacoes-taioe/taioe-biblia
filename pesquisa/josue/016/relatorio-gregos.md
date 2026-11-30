# Js 16: relatório do grupo gregos (2026-11-30)

**3 achados** em `achados-gregos.json`. Nenhum autor novo (ids: origenes). Direitos: Orígenes «domínio público»; Teodoreto «citação curta» (texto da ed. de 1979, igual ao da PG 80; o excerto vai até 3 frases).

## O que entrou (uma linha cada)
- **Trecho 2**
  - Orígenes, Homilia XXII, 2 (vv. 10; relevância 3): Os cananeus que ficam como tributários figuram a carne em três estágios: junto da alma sem obedecer, depois serva e obediente, por fim mortificada.
  - Orígenes, Homilia XXII, 3 (vv. 10; relevância 2): Se a alma deixa o cananeu viver em paz com ela, o faraó pode vir e dar a alma em dote à sua filha, a lei do pecado.
  - Orígenes, Homilia XXI, 2 (vv. 10; relevância 2): Mesmo quem frutifica e cresce na fé tem sempre o cananeu habitando com ele: as tentações não cessam, e o inquieto à nossa volta é um cananeu.

## Atenção na seleção
- Os 3 achados são de Orígenes: não há outro grego que comente Js 16. H22 §2 e §3 e H21 §2 (fim) se completam (os estágios da carne; o faraó e o dote; o cananeu que sempre habita com quem cresce); se for preciso cortar, sai H22 §3 (Gazer, faraó e o dote, relevância 2).

## Quem não comenta
- Procópio de Gaza (catena): é Orígenes copiado (H16, H17, H18, H20, H22); não vai ao site como autor à parte.
- Efrém (atribuído, Assemani): há texto, mas o OCR do latim vem misturado com o siríaco e as notas; não se conferiu na imagem e não entrou (ver pistas).
- Afraates: os blocos «reconhecidos» pela máquina são falsos positivos (listas de anos dos juízes, Dem. 23; Amalec e Hamã, Dem. 3).
- Clemente Romano, Justino, Irineu, Eusébio, Atanásio, Basílio, os Gregórios, Crisóstomo, Cirilo, Isidoro de Pelúsio, Padres do deserto, Romano, Jacó de Sarug, hinografia bizantina: nada sobre estes capítulos (busca por palavra no corpus).
- Teodoreto: nada sobre Js 16 (`_ausentes-js-teodoreto`).
- Efrém: `_ausentes-js-efrem`.

## Para outros capítulos
- Js 15,63: H21 §§1–2 (jebuseus).
- Js 17: H22 §§4–6.
- Efrém atribuído (OCR em `cache/josue/efrem_djvu.txt`, Assemani I, p. 304): a «ignávia» dos filhos de Judá, que não ousaram atacar os jebuseus, e dos efraimitas, que se contentaram em fazer tributários os de Gazer; não entrou (OCR misturado).

## Como se procurou
- Partiu-se de `BASE.md` e de `base/` do capítulo (Orígenes pelo OCR da GCS 30, grego de Teodoreto e dos fragmentos de Orígenes, Efrém atribuído, Procópio, Afraates).
- Segunda testemunha do latim de Orígenes: OCR da PG 12 (Delarue/Lommatzsch; `PRINC/pesquisa/cache/josue/gregos/pg12.txt`, de archive.org `migne-patrologiae-cursus-completus-series-graeca-t.-12-1857`). A numeração das homilias é a da GCS (H16 = Js 13,1; H17 = Levi; H18 = Js 14; H19 = limites de Judá; H20 = Caleb, Hebron, Axa; H21 = jebuseus; H22 = Efraim); a da PG é uma unidade acima.
- O latim de Orígenes foi transcrito da GCS (Baehrens 1921, domínio público) e comparado palavra a palavra com os dois OCR por script (`gregos/ver2.py`); o grego (Teodoreto e fragmentos de Orígenes) foi comparado letra a letra, sem acento, com o texto-fonte (as quebras de linha foram unidas).
- Conferido na imagem da GCS (archive.org, página P = imagem n(P+36)): pp. 405, 410, 423 e 434–438. Os demais trechos de Orígenes foram conferidos só por OCR×OCR; as páginas citadas vêm dos cabeçalhos do OCR e podem errar em 1.
- Busca no corpus grego já convertido (911 obras do khazarzar, `cache/genesis/gregos`) por Χαλεβ, Χεβρων, Ἰεβουσαῖοι, Γοθονιηλ etc.: só Números 13–14 e citações de passagem (Crisóstomo *In Mt*, *In Hebr.*, *De remissione*; Gregório Nazianzeno *De vita sua*; Cirilo *Epist. pasch.*, *De ador.*), nada que comente Josué.
- `rep.py` (8 palavras seguidas, como o `conferir`) não acusa repetição com `conteudo/`. Dois cortes foram refeitos por causa do que já está publicado: Orígenes H18 §§2–3 (início, em Nm 13) e Teodoreto XVI (primeira metade, em Js 12).
