# Js 19: relatório do grupo gregos (2026-11-30)

**3 achados** em `achados-gregos.json`. Nenhum autor novo (ids: origenes, teodoreto). Direitos: Orígenes «domínio público»; Teodoreto «citação curta» (texto da ed. de 1979, igual ao da PG 80).

## O que entrou (uma linha cada)
- **Trecho 2 (vv. 49–51)**
  - Orígenes, H24 §2 (relevância 3): Josué, que dera a herança a todos, foi o último a recebê-la, e do povo; fez-se último para ser primeiro; lição de humildade ao chefe.
  - Orígenes, H24 §3 (relevância 3): como o povo deu a Josué o lugar onde morar, nós damos lugar a Jesus em nossa alma, e ele a adorna e traz o Pai.
  - Teodoreto de Ciro, pergunta XVIII (relevância 3): Josué, figura do Senhor, não destinou sorte para si e aceitou Tamnasaar do povo; ensina a quem governa a pensar no proveito dos súditos.

## Atenção na seleção
- **Orígenes tem 2 dos 3** (acima de um terço): os outros gregos não tratam do capítulo. O §2 e o §3 da H24 são distintos (a humildade do chefe × a morada de Cristo na alma); se o principal quiser só um, ficar com o §2.
- Não entrou o H24 §1 (o amorreu em Elom e Salamin, «a mão de Efraim pesou sobre eles»): vem da LXX (19,42a), não do texto hebraico/Nova Vulgata, e o sentido é o do «cananeu tributário» já usado em Js 16–17.
- Procópio de Gaza (catena) repete Orígenes e Teodoreto: não vai como autor à parte.

## Quem não comenta
- Afraates (Dem. 6 e 14): blocos reconhecidos pela máquina são falsos positivos (Elias e Eliseu; a lei do mar), nada de Js 19.
- Efrém (atribuído): nenhuma unidade de Js 19 (a cadeia pula capítulos); a nota de Assemani p. 305 ao fim de Js 18 chega a «Josuae dedere filii Israel…» só como lema, sem comentário.
- Os demais do grupo: nada sobre este capítulo. Simeão dentro de Judá (v. 9) e Dã em Lesem (v. 47): nenhum grego do grupo os comenta (busca no corpus).

## Para outros capítulos
- Jerônimo, *Ep.* 108 (sepulcro de Josué): grupo latinos.

## Como se procurou
- Partiu-se de `BASE.md` e de `base/` do capítulo. O latim de Orígenes (Rufino) foi transcrito **da imagem da GCS 30** (Baehrens 1921, archive.org `origenes-werke.-bd-7-1921`, página P = imagem n(P+36)); as páginas citadas foram todas lidas na imagem (o OCR da GCS tem lacunas nessas páginas). Onde a GCS e a PG 12 diferem (ex.: «ex Zelpha», não «ex Lia», em H26 §3), seguiu-se a GCS.
- O grego (Teodoreto, Cirilo, Atanásio) foi comparado letra a letra, sem acento, com o texto-fonte (`gregos/verg.py`); as quebras de linha e os números de página soltos foram unidos.
- Busca no corpus grego já convertido (966 obras, `cache/genesis/gregos`, índice próprio em `~/.cache/taioe-cont-js18-22/gregos/idx.pkl`) por frases do capítulo em grego normalizado: ver cada capítulo.
