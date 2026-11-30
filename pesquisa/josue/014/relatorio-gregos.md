# Js 14: relatório do grupo gregos (2026-11-30)

**8 achados** em `achados-gregos.json`. Nenhum autor novo (ids: origenes, teodoreto). Direitos: Orígenes «domínio público»; Teodoreto «citação curta» (texto da ed. de 1979, igual ao da PG 80; o excerto vai até 3 frases).

## O que entrou (uma linha cada)
- **Trecho 1**
  - Orígenes, Homilia XVII, 1 (vv. 1, 2; relevância 2): A terra repartida por Moisés e a repartida por Jesus (Josué): a herança verdadeira é a que Cristo reparte, e os chefes das tribos são os apóstolos.
- **Trecho 2**
  - Orígenes, Homilia XVII, 2 (vv. 6; relevância 2): Caleb é filho da «conversão» e só Jesus conhece de verdade a palavra que o Senhor disse a Moisés: ninguém entendeu a Lei como ele a ensinou.
  - Orígenes, Homilia XVII, 2 (vv. 6, 10, 11; relevância 2): O santo conserva o vigor tanto no Antigo como no Novo Testamento: o coração atento tem força nos mistérios de ambos.
  - Orígenes, Homilia XVII, 3 (vv. 12; relevância 2): Caleb não pede nada fácil: pede o monte das cidades fortificadas, figura de quem enfrenta e refuta os raciocínios falsos do mundo.
  - Orígenes, Homilia XVII, 3 (vv. 13, 14, 15; relevância 2): Quem estuda a Lei de Deus pode receber de Jesus o «Hebron» de Caleb, a herança nas memórias dos patriarcas.
  - Orígenes, Homilia XVIII, 1 (vv. 15; relevância 3): Quem quer herdar de Jesus deve primeiro acabar com as guerras: que também a terra da sua carne descanse da guerra.
  - Orígenes, Homilia XX, 3 (vv. 9, 13, 14; relevância 2): Caleb, o único salvo com Josué entre os seiscentos mil, recebe antes de todos uma cidade inteira, não por sorteio, mas por ordem do Senhor.
  - Teodoreto de Ciro, Questões sobre Josué, XVII (vv. 12, 13; relevância 2): Caleb pediu Hebron por piedade, porque ali repousam os patriarcas; as suas palavras mostram que a conquista da terra durou sete anos.

## Atenção na seleção
- Orígenes aparece em 7 de 8 achados: o único outro grego que comenta Js 14 é Teodoreto XVII. Se for preciso cortar, sai H18 §3 (Hebron, relevância 2) ou H20 §3, que repete a ideia de que a herança de Caleb veio de uma ordem de Deus.
- H18 §2 e §3 (início) já estão em Nm 13 (`origenes-hjos-18-2`, `-18-3`): os excertos daqui começam depois do que foi publicado.
- Falta 1 achado para os 9 pedidos; o candidato era Efrém (atribuído), mas o OCR não permitiu conferir.

## Quem não comenta
- Procópio de Gaza (catena): é Orígenes copiado (H16, H17, H18, H20, H22); não vai ao site como autor à parte.
- Efrém (atribuído, Assemani): há texto, mas o OCR do latim vem misturado com o siríaco e as notas; não se conferiu na imagem e não entrou (ver pistas).
- Afraates: os blocos «reconhecidos» pela máquina são falsos positivos (listas de anos dos juízes, Dem. 23; Amalec e Hamã, Dem. 3).
- Clemente Romano, Justino, Irineu, Eusébio, Atanásio, Basílio, os Gregórios, Crisóstomo, Cirilo, Isidoro de Pelúsio, Padres do deserto, Romano, Jacó de Sarug, hinografia bizantina: nada sobre estes capítulos (busca por palavra no corpus).
- Teodoreto: só XVI (em Js 12/13) e XVII.
- Afraates Dem. 2 e 11 (Dem. 11 §7: Josué e Caleb entram na terra; Dem. 2 §8: 430 anos e os 45 anos de Caleb): são cálculos de datas, sem comentário a Js 14; siríaco sem tradução, não entrou.

## Para outros capítulos
- Js 15: H20 §§5–6 (Anac, Dabir, Otoniel, Acsa) e o fragmento grego de H20 estão em Js 15.
- Js 18 (fora do lote): Orígenes H23 (sorte; At 1,26) trata da sorte; Js 14,2 ficou sem comentário sobre a sorte.
- Ambrósio, *De officiis* I (Caleb, honesto e útil): pista da `BASE`, é dos latinos.

## Como se procurou
- Partiu-se de `BASE.md` e de `base/` do capítulo (Orígenes pelo OCR da GCS 30, grego de Teodoreto e dos fragmentos de Orígenes, Efrém atribuído, Procópio, Afraates).
- Segunda testemunha do latim de Orígenes: OCR da PG 12 (Delarue/Lommatzsch; `PRINC/pesquisa/cache/josue/gregos/pg12.txt`, de archive.org `migne-patrologiae-cursus-completus-series-graeca-t.-12-1857`). A numeração das homilias é a da GCS (H16 = Js 13,1; H17 = Levi; H18 = Js 14; H19 = limites de Judá; H20 = Caleb, Hebron, Axa; H21 = jebuseus; H22 = Efraim); a da PG é uma unidade acima.
- O latim de Orígenes foi transcrito da GCS (Baehrens 1921, domínio público) e comparado palavra a palavra com os dois OCR por script (`gregos/ver2.py`); o grego (Teodoreto e fragmentos de Orígenes) foi comparado letra a letra, sem acento, com o texto-fonte (as quebras de linha foram unidas).
- Conferido na imagem da GCS (archive.org, página P = imagem n(P+36)): pp. 405, 410, 423 e 434–438. Os demais trechos de Orígenes foram conferidos só por OCR×OCR; as páginas citadas vêm dos cabeçalhos do OCR e podem errar em 1.
- Busca no corpus grego já convertido (911 obras do khazarzar, `cache/genesis/gregos`) por Χαλεβ, Χεβρων, Ἰεβουσαῖοι, Γοθονιηλ etc.: só Números 13–14 e citações de passagem (Crisóstomo *In Mt*, *In Hebr.*, *De remissione*; Gregório Nazianzeno *De vita sua*; Cirilo *Epist. pasch.*, *De ador.*), nada que comente Josué.
- `rep.py` (8 palavras seguidas, como o `conferir`) não acusa repetição com `conteudo/`. Dois cortes foram refeitos por causa do que já está publicado: Orígenes H18 §§2–3 (início, em Nm 13) e Teodoreto XVI (primeira metade, em Js 12).
