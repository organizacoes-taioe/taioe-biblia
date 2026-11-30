# Js 15: relatório do grupo gregos (2026-11-30)

**9 achados** em `achados-gregos.json`. Nenhum autor novo (ids: origenes, teodoreto). Direitos: Orígenes «domínio público»; Teodoreto «citação curta» (texto da ed. de 1979, igual ao da PG 80; o excerto vai até 3 frases).

## O que entrou (uma linha cada)
- **Trecho 1**
  - Orígenes, Homilia XVIII, 3 (vv. 1, 3; relevância 2): Para entrar na herança de Judá, a tribo de onde nasceu o Senhor, é preciso atravessar o deserto das tentações e pisar os escorpiões.
- **Trecho 2**
  - Orígenes, Homilia XX, 5 (vv. 13, 14; relevância 2): Há uma humildade louvável, a de Cristo, e outra culpável, nascida do pecado: Caleb toma a cidade desta e mata os filhos de Enac.
  - Orígenes, Homilia XX, 5 (vv. 15; relevância 3): Cariat-Séfer, «cidade das letras», passa a Dabir, «palavra»: o Antigo Testamento, lido só como letra, torna-se palavra viva nas Igrejas de Cristo.
  - Orígenes, Homilia XX (fragmento grego) (vv. 16, 17; relevância 2): Otoniel, «resposta de Deus» e irmão mais novo de Caleb, toma a cidade das letras: é o cristão que, ao ler a Escritura, deixa a letra e acolhe o sentido.
  - Orígenes, Homilia XX (fragmento grego) (vv. 18, 19; relevância 3): Acsa pede a bênção do pai e recebe as fontes de baixo e de cima: já nesta vida o tempo livre para Deus, e na outra a bem-aventurança.
- **Trecho 3**
  - Orígenes, Homilia XX, 2 (vv. 21; relevância 3): Diante de listas de nomes e lugares que não entendemos, Orígenes consola: ouvir a Escritura faz bem, como o remédio que só depois mostra o efeito.
  - Orígenes, Homilia XXI, 1 (vv. 63; relevância 3): Os jebuseus que Judá não expulsou são os maus que há na Igreja: não se pode purificá-la por completo, mas os pecadores públicos devem ser expulsos.
  - Orígenes, Homilia XXI, 2 (vv. 63; relevância 3): Mesmo quem progride muito tem no coração, em Jerusalém, pensamentos jebuseus: não se expulsam todos de uma vez, mas é preciso tentar todos os dias.
  - Teodoreto de Ciro, Questões sobre Josué, XVI (vv. 63; relevância 2): Os jebuseus e cananeus que ficaram junto de Israel figuram os judeus e gregos que continuam a contradizer a palavra da salvação, habitando as mesmas cidades que os fiéis.

## Atenção na seleção
- Orígenes aparece em 8 de 9 achados (H19, H20 em latim e em grego, H21 ×2). Sobreposição: o achado do consolo (H20 §2) serve a todo o capítulo; Anac (H20 §5) e Dabir (H20 §5) são dois pontos próximos do mesmo parágrafo, se for preciso cortar um, sai Anac (relevância 2).
- Axa: o grego (fragmento de H20, p. 426–427) diz mais curto e claro que o latim (que ficou fora por OCR falho); as «fontes de cima e de baixo» como a vida presente (o ficar livre para Deus) e a futura. Gregório Magno (*Diálogos*, via Paterius) é dos latinos.
- Otoniel e Axa vêm do fragmento grego de H20, não do latim.

## Quem não comenta
- Procópio de Gaza (catena): é Orígenes copiado (H16, H17, H18, H20, H22); não vai ao site como autor à parte.
- Efrém (atribuído, Assemani): há texto, mas o OCR do latim vem misturado com o siríaco e as notas; não se conferiu na imagem e não entrou (ver pistas).
- Afraates: os blocos «reconhecidos» pela máquina são falsos positivos (listas de anos dos juízes, Dem. 23; Amalec e Hamã, Dem. 3).
- Clemente Romano, Justino, Irineu, Eusébio, Atanásio, Basílio, os Gregórios, Crisóstomo, Cirilo, Isidoro de Pelúsio, Padres do deserto, Romano, Jacó de Sarug, hinografia bizantina: nada sobre estes capítulos (busca por palavra no corpus).
- Teodoreto: só XVI e XVII (XVII fala de Js 14,6-15 e de Simeão em Js 19).

## Para outros capítulos
- Js 14: o início de H20 §3 (Caleb recebe a cidade por ordem de Deus) está em Js 14.
- Js 16: H21 §2, fim (Efraim e o cananeu) está em Js 16,10.
- Js 18: H23 (as sortes, as sete tribos).
- Efrém atribuído (OCR em `cache/josue/efrem_djvu.txt`, Assemani I, p. ~305): «a cada tribo, cidades grandes, pequenas e aldeias: figura dos graus dos eleitos; a herança eterna será repartida segundo as obras e o trabalho» (Js 15,21–63). Não entrou: OCR misturado, sem imagem conferida.

## Como se procurou
- Partiu-se de `BASE.md` e de `base/` do capítulo (Orígenes pelo OCR da GCS 30, grego de Teodoreto e dos fragmentos de Orígenes, Efrém atribuído, Procópio, Afraates).
- Segunda testemunha do latim de Orígenes: OCR da PG 12 (Delarue/Lommatzsch; `PRINC/pesquisa/cache/josue/gregos/pg12.txt`, de archive.org `migne-patrologiae-cursus-completus-series-graeca-t.-12-1857`). A numeração das homilias é a da GCS (H16 = Js 13,1; H17 = Levi; H18 = Js 14; H19 = limites de Judá; H20 = Caleb, Hebron, Axa; H21 = jebuseus; H22 = Efraim); a da PG é uma unidade acima.
- O latim de Orígenes foi transcrito da GCS (Baehrens 1921, domínio público) e comparado palavra a palavra com os dois OCR por script (`gregos/ver2.py`); o grego (Teodoreto e fragmentos de Orígenes) foi comparado letra a letra, sem acento, com o texto-fonte (as quebras de linha foram unidas).
- Conferido na imagem da GCS (archive.org, página P = imagem n(P+36)): pp. 405, 410, 423 e 434–438. Os demais trechos de Orígenes foram conferidos só por OCR×OCR; as páginas citadas vêm dos cabeçalhos do OCR e podem errar em 1.
- Busca no corpus grego já convertido (911 obras do khazarzar, `cache/genesis/gregos`) por Χαλεβ, Χεβρων, Ἰεβουσαῖοι, Γοθονιηλ etc.: só Números 13–14 e citações de passagem (Crisóstomo *In Mt*, *In Hebr.*, *De remissione*; Gregório Nazianzeno *De vita sua*; Cirilo *Epist. pasch.*, *De ador.*), nada que comente Josué.
- `rep.py` (8 palavras seguidas, como o `conferir`) não acusa repetição com `conteudo/`. Dois cortes foram refeitos por causa do que já está publicado: Orígenes H18 §§2–3 (início, em Nm 13) e Teodoreto XVI (primeira metade, em Js 12).
