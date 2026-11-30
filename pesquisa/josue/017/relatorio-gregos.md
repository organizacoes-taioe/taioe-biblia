# Js 17: relatório do grupo gregos (2026-11-30)

**4 achados** em `achados-gregos.json`. Nenhum autor novo (ids: origenes). Direitos: Orígenes «domínio público»; Teodoreto «citação curta» (texto da ed. de 1979, igual ao da PG 80; o excerto vai até 3 frases).

## O que entrou (uma linha cada)
- **Trecho 2**
  - Orígenes, Homilia XXII, 4 (vv. 14, 15; relevância 2): Os filhos de José pedem mais terra e Josué manda-os trabalhar: quem foi abençoado com muito deve limpar a floresta e cortar o que não dá bom fruto.
  - Orígenes, Homilia XXII, 4 (vv. 15; relevância 1): Não se manda exterminar os movimentos naturais da alma, mas expurgar as sujeiras que a negligência lhes acrescentou.
  - Orígenes, Homilia XXII, 5 (vv. 16, 17, 18; relevância 3): Os filhos de Efraim dizem que o monte não basta; Josué manda desbravar a floresta, o que, para nós, é cortar de dentro as árvores infrutíferas.
  - Orígenes, Homilia XXII, 6 (vv. 18; relevância 2): Se o cananeu não for submetido e depois exterminado, o faraó voltará: o israelita que Deus tirou do Egito não deve servir de novo.

## Atenção na seleção
- Os 4 achados são de Orígenes H22 (§§4–6): faltam 1 a 4 para os 5 a 8 pedidos, porque o grupo gregos não tem outro autor que comente Js 17. O §4 (rafaim, relevância 1) pode sair.
- O H22 §6 repete o motivo do faraó do §3 (Js 16): o excerto de Js 17 vem do §6 e não se sobrepõe ao de Js 16.

## Quem não comenta
- Procópio de Gaza (catena): é Orígenes copiado (H16, H17, H18, H20, H22); não vai ao site como autor à parte.
- Efrém (atribuído, Assemani): há texto, mas o OCR do latim vem misturado com o siríaco e as notas; não se conferiu na imagem e não entrou (ver pistas).
- Afraates: os blocos «reconhecidos» pela máquina são falsos positivos (listas de anos dos juízes, Dem. 23; Amalec e Hamã, Dem. 3).
- Clemente Romano, Justino, Irineu, Eusébio, Atanásio, Basílio, os Gregórios, Crisóstomo, Cirilo, Isidoro de Pelúsio, Padres do deserto, Romano, Jacó de Sarug, hinografia bizantina: nada sobre estes capítulos (busca por palavra no corpus).
- Teodoreto: nada sobre Js 17 (`_ausentes-js-teodoreto`).
- As filhas de Salfaad (Js 17,3-6): nenhum grego do grupo as comenta em Josué (no corpus só a *Synopsis* espúria de Crisóstomo e de Atanásio, que as lista).

## Para outros capítulos
- Js 16,10 e 17,13: H22 §§1–3 (os três momentos do cananeu tributário) vão em Js 16.
- Afraates Dem. 3 (blocos reconhecidos pela máquina): não é Js 17.

## Como se procurou
- Partiu-se de `BASE.md` e de `base/` do capítulo (Orígenes pelo OCR da GCS 30, grego de Teodoreto e dos fragmentos de Orígenes, Efrém atribuído, Procópio, Afraates).
- Segunda testemunha do latim de Orígenes: OCR da PG 12 (Delarue/Lommatzsch; `PRINC/pesquisa/cache/josue/gregos/pg12.txt`, de archive.org `migne-patrologiae-cursus-completus-series-graeca-t.-12-1857`). A numeração das homilias é a da GCS (H16 = Js 13,1; H17 = Levi; H18 = Js 14; H19 = limites de Judá; H20 = Caleb, Hebron, Axa; H21 = jebuseus; H22 = Efraim); a da PG é uma unidade acima.
- O latim de Orígenes foi transcrito da GCS (Baehrens 1921, domínio público) e comparado palavra a palavra com os dois OCR por script (`gregos/ver2.py`); o grego (Teodoreto e fragmentos de Orígenes) foi comparado letra a letra, sem acento, com o texto-fonte (as quebras de linha foram unidas).
- Conferido na imagem da GCS (archive.org, página P = imagem n(P+36)): pp. 405, 410, 423 e 434–438. Os demais trechos de Orígenes foram conferidos só por OCR×OCR; as páginas citadas vêm dos cabeçalhos do OCR e podem errar em 1.
- Busca no corpus grego já convertido (911 obras do khazarzar, `cache/genesis/gregos`) por Χαλεβ, Χεβρων, Ἰεβουσαῖοι, Γοθονιηλ etc.: só Números 13–14 e citações de passagem (Crisóstomo *In Mt*, *In Hebr.*, *De remissione*; Gregório Nazianzeno *De vita sua*; Cirilo *Epist. pasch.*, *De ador.*), nada que comente Josué.
- `rep.py` (8 palavras seguidas, como o `conferir`) não acusa repetição com `conteudo/`. Dois cortes foram refeitos por causa do que já está publicado: Orígenes H18 §§2–3 (início, em Nm 13) e Teodoreto XVI (primeira metade, em Js 12).
