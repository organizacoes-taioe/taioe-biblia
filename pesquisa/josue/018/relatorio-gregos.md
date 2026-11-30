# Js 18: relatório do grupo gregos (2026-11-30)

**4 achados** em `achados-gregos.json`. Nenhum autor novo (ids: origenes). Direitos: domínio público.

## O que entrou (uma linha cada)
- **Trecho 1 (vv. 1–10)**
  - Orígenes, H23 §1 (relevância 3): a sorte, na Escritura, não é acaso; a ordem das tribos (Benjamim primeiro, as filhas das servas por último) segue o que Deus predestinou.
  - Orígenes, H23 §2 (relevância 2): os Apóstolos lançam a sorte sobre Matias depois de orar; com a oração antes, a sorte leva o juízo de Deus.
- **Trecho 2 (vv. 11–28)**
  - Orígenes, H23 §4 (relevância 2): a Jerusalém terrena coube a Benjamim porque guarda a figura da celeste (vv. 11, 28).
  - Orígenes, H23 §4 (relevância 3): não ler com fastio as listas de nomes de lugares; a sabedoria divina as pôs ali por razão certa.

## Atenção na seleção
- **Os 4 são de Orígenes (H23): passa de um terço, mas não há outro autor do grupo gregos que comente Js 18.** Procópio é catena que copia a H23 (mesmo grego dos fragmentos de Orígenes); o escólio grego da H23 é o mesmo texto de Rufino em resumo.
- H23 §3 (os anjos que receberam as nações por sorte, Dt 32,8) ficou de fora: hipotético e longo.
- O v. 3 («até quando sereis preguiçosos?»): nenhum grego do grupo o comenta (busca por ἕως πότε ἐκλύεσθε: nada); a pista «Orígenes H23–24» do pedido não se confirmou, pois a H23 trata só das sortes e a H24 de Js 19.

## Quem não comenta
- Procópio (catena de Orígenes), Teodoreto (nenhuma pergunta sobre Js 18), Cirilo (*De adoratione* não cita o capítulo), Crisóstomo, Nissa, Afraates (blocos de máquina sem relação com Js 18), Clemente Romano, Justino, Irineu, Eusébio, Atanásio, Basílio, os Gregórios, Isidoro de Pelúsio, Padres do deserto, Romano, Jacó de Sarug, hinografia bizantina: nada (busca no corpus grego).
- Efrém (atribuído), Assemani p. 305 (conferido na imagem): o parágrafo sobre as sortes dos filhos de Judá («aeternam haereditatem pro bonorum operum numero… dividendam») é de Js 15; o de Js 18,1 é uma frase só (os agrimensores enviados por Josué descreveram as terras restantes, e ele as dividiu em Silo): relevância 1, não entrou.

## Para outros capítulos
- Js 19: H24 e Teodoreto XVIII (já em `019/achados-gregos.json`). Js 21–22: H25 e H26 (idem).

## Como se procurou
- Partiu-se de `BASE.md` e de `base/` do capítulo. O latim de Orígenes (Rufino) foi transcrito **da imagem da GCS 30** (Baehrens 1921, archive.org `origenes-werke.-bd-7-1921`, página P = imagem n(P+36)); as páginas citadas foram todas lidas na imagem (o OCR da GCS tem lacunas nessas páginas). Onde a GCS e a PG 12 diferem (ex.: «ex Zelpha», não «ex Lia», em H26 §3), seguiu-se a GCS.
- O grego (Teodoreto, Cirilo, Atanásio) foi comparado letra a letra, sem acento, com o texto-fonte (`gregos/verg.py`); as quebras de linha e os números de página soltos foram unidos.
- Busca no corpus grego já convertido (966 obras, `cache/genesis/gregos`, índice próprio em `~/.cache/taioe-cont-js18-22/gregos/idx.pkl`) por frases do capítulo em grego normalizado: ver cada capítulo.
- Frases buscadas: ἐν Σηλώ, ἐκκλησιάσθη πᾶσα συναγωγή, ἕως πότε ἐκλύεσθε, σκηνὴν τοῦ μαρτυρίου: só a catena de Procópio.
