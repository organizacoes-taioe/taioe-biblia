# Js 21: relatório do grupo gregos (2026-11-30)

**5 achados** em `achados-gregos.json`. Nenhum autor novo (ids: origenes, teodoreto). Direitos: Orígenes «domínio público»; Teodoreto «citação curta».

## O que entrou (uma linha cada)
- **Trecho 1 (vv. 1–42)**
  - Orígenes, H25 §1 (relevância 2): aos levitas basta Deus por herança; recebem também, como dízimo da terra, cidades para morar e pastos.
  - Orígenes, H25 §§1–2 (relevância 2): a sorte entre os levitas também não é acaso; a primeira cabe aos filhos de Aarão, e a ordem segue uma razão, como entre as tribos.
  - Orígenes, H25 §4 (relevância 2): a distribuição dos levitas em torno do acampamento aponta para a ressurreição, quando cada um virá na sua ordem, como estrelas postas por Deus.
  - Teodoreto, pergunta XIX (relevância 2): os sacerdotes receberam cidades em Judá, Simeão e Benjamim porque acampavam junto de Judá e o templo ficaria em Benjamim.
  - Teodoreto, pergunta XIX (relevância 2): as cidades dos levitas são o «dízimo» da terra e pagam a promessa de Jacó.

## Atenção na seleção
- Orígenes 3 de 5, Teodoreto 2 de 5 (nenhum acima de dois terços; o limite de um terço não se cumpre porque só esses dois comentam).
- **Trecho 2 (vv. 43–45, «não falhou uma só palavra»): nenhum achado do grupo.** O grego de Teodoreto XIX que cita «οὐ διέπεσε λόγος εἷς» é Js 23,14, e a H25 não chega aos vv. 43–45; Agostinho QH VI, 21–22 cabe ao grupo latinos. Hb 4,8 (repouso): busca por «κατέπαυσεν Ἰησοῦς» só achou ocorrências em Cirilo de Jerusalém (Catequeses), Crisóstomo (*In Hebr.*), Cirilo (*In Ioannem*) e Atanásio (*Expositiones in Psalmos*), não lidas uma a uma (comentam Hb, Jo ou Sl, não Js 21,44).
- Procópio repete a H25 (mesmo grego dos fragmentos de Orígenes).
- Efrém (atribuído, Assemani p. 306): tem dois trechos de grande interesse («imaginem Ecclesiarum et Monasteriorum»: os levitas espalhados entre todas as tribos, em casas separadas; e a paz de Js 21,44 como figura da paz celeste), mas **a p. 306 não está digitalizada no archive.org** (a imagem n326 falta); o OCR de pdftotext tem o «s longo» e não se conferiu na imagem, por isso não entrou. Fica como pista forte: conferir no volume impresso ou em outra digitalização.

## Quem não comenta
- Afraates (Dem. 3 e 11): falsos positivos de máquina; os demais do grupo: nada sobre este capítulo.

## Para outros capítulos
- Js 22: Teodoreto XIX (a parte sobre o altar), em `022/achados-gregos.json`.
- Js 23,14 e 24: Teodoreto XIX (as palavras de Josué ao povo, «οὐ διέπεσε λόγος εἷς»; a escolha entre servir ao Senhor ou aos deuses; a escrita do pacto).

## Como se procurou
- Partiu-se de `BASE.md` e de `base/` do capítulo. O latim de Orígenes (Rufino) foi transcrito **da imagem da GCS 30** (Baehrens 1921, archive.org `origenes-werke.-bd-7-1921`, página P = imagem n(P+36)); as páginas citadas foram todas lidas na imagem (o OCR da GCS tem lacunas nessas páginas). Onde a GCS e a PG 12 diferem (ex.: «ex Zelpha», não «ex Lia», em H26 §3), seguiu-se a GCS.
- O grego (Teodoreto, Cirilo, Atanásio) foi comparado letra a letra, sem acento, com o texto-fonte (`gregos/verg.py`); as quebras de linha e os números de página soltos foram unidos.
- Busca no corpus grego já convertido (966 obras, `cache/genesis/gregos`, índice próprio em `~/.cache/taioe-cont-js18-22/gregos/idx.pkl`) por frases do capítulo em grego normalizado: ver cada capítulo.
