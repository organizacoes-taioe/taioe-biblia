# Relatório do grupo gregos: Josué 2

15 achados em `achados-gregos.json` (trecho 1: 5; trecho 2: 4; trecho 3: 6). Nenhum autor passa de um terço (Orígenes 4 e Crisóstomo 4, de 15).

## O que entrou
1. Orígenes, H3 § 4: Raab = «largura», a Igreja reunida dentre os pecadores, que leva os espiões ao alto (T1).
2. Anfilóquio, *In Zacchaeum*: Raab e Zaqueu, a prostituta e o publicano, acolhem Josué e o verdadeiro Jesus em Jericó (T1).
3. Crisóstomo, *In Matth.* hom. 3: Raab na genealogia, Cristo médico e não juiz (T1).
4. Crisóstomo, *De paenitentia* hom. 7: a «bela mentira» de Raab (T1; ver Cuidados).
5. Teodoreto, QIesu VIII: a estrangeira entre Israel e as «outras ovelhas» (T1; citação curta).
6. Orígenes, H3 § 4: «sei que o Senhor vos entregou esta terra», de meretriz a profetisa (T2).
7. Crisóstomo, *De paenitentia* hom. 7: Raab confessa o Deus que Israel trocou pelo bezerro (T2).
8. Cirilo de Jerusalém, Cat. 2, 9: Raab só disse «o vosso Deus», não ousou dizer «meu» (T2).
9. Crisóstomo, *In Rom.* hom. 2: Raab não calculou, creu; a fé como muralha (T2).
10. Clemente Romano, 1 Cor 12: o fio escarlate é o sangue do Senhor; fé e profecia (T3).
11. Justino, *Diálogo* 111, 4: o fio escarlate e o sangue de Cristo, salvação das nações (T3).
12. Orígenes, H3 § 5: o conselho dos montes e o sinal escarlate (T3).
13. Orígenes, H3 § 5: fora desta casa, isto é, fora da Igreja, ninguém se salva (T3).
14. Teodoreto, *In Cant.* 4,3: os lábios como fio escarlate (T3).
15. Efrém (atribuído), *In Josue*: a corda, a janela e a casa encostada ao muro (T3; relevância 1).

## Como se procurou
- Partiu-se de `base/`; os textos gregos vieram dos PDFs do khazarzar (Ψηφιακή Πατρολογία), cada um baixado, convertido e apagado (só os `.txt` ficam em `PRINC/pesquisa/cache/josue/gregos/`).
- Varridos por palavra-chave (Ῥαάβ, κόκκιν-, σπαρτί-): Clemente, Justino, Crisóstomo (*De paenitentia*, *In Matth.*, *In Rom.*, *In Gen.*, *In pharisaeum*), Cirilo de Jerusalém, Gregório de Nissa (*Vita Mosis*, *In Cant.*, *Or. catechetica*, *Contra fornicarios*…), Basílio (homilias, *Epistulae*), Teodoreto (*In Cant.*, *In Ps.*, *Hist. relig.*), Anfilóquio.
- O texto de cada excerto grego foi extraído por script do `.txt` da fonte (verificação automática de que cada trecho existe, sem espaços, na fonte). Só se corrigiram quebras de palavra do PDF e três erros evidentes de digitação (ver Cuidados).
- Orígenes (Rufino) e Efrém: transcritos **da imagem da página** (GCS 30, pp. 304–307, imagens n340–n343; Assemani, pp. 293–294), conferidos letra a letra; não se usou o OCR.
- Nenhum excerto repete Js 1 nem outro capítulo (primeira frase procurada em `conteudo/`).

## Cuidados
- **Crisóstomo, *De paenitentia* (a mentira)**: ele aprova a astúcia («Ó bela mentira!»). Agostinho (*Contra mendacium*) pensa diferente; se o capítulo final trouxer os dois, vale o par. Nota n02 do capítulo já cita Agostinho.
- **Anfilóquio, *In Zacchaeum***: a PG 39 o dá como de Anfilóquio; a autenticidade não foi conferida na crítica moderna. O PDF tem uma lacuna de 7 linhas (cortada com [...]) e palavras coladas, corrigidas no `original`.
- **Efrém**: cadeia siríaca em latim de Assemani, atribuição incerta (rotulado «atribuído»); relevância 1, o primeiro a sair se faltar vaga.
- **Teodoreto QIesu VIII**: edição de 1979 (possível direito): citação curta, três frases.
- Correções no `original`: «λα βόντες», «Ἐἰσῆλθον» e semelhantes (quebras do PDF); «ἑαυτῷ.», «ἀσέλγειαν.» e «ἀληθείας.» ganharam ponto final onde o corte é no meio de uma frase da fonte.
- Cirilo Cat. 2, Anfilóquio e Clemente não trazem colunas da PG no PDF consultado: citados por capítulo/parágrafo.

## Autores novos
- **Santo Anfilóquio de Icônio** (c. 340–c. 400): bispo de Icônio, na Licaônia, amigo dos capadócios; oriental: sim. Não está em `ferramentas/autores.json` (`autor_id`: `anfiloquio`); falta cadastrar. Os demais autores já estão cadastrados.

## Não comentam / não achados
- Ireneu IV, 20, 12 (Raab e os três espiões, alegoria trinitária): o OCR consultado do Stieren só traz as notas, não o texto; descartado também por ser alegoria solta. Procurar a ed. Harvey (vol. 2) se um dia fizer falta.
- Afraates, Dem. 3 e 10: Raab só de passagem, numa lista; fora. Gregório de Nissa (*In Cant.*), Anfilóquio (*In mulierem peccatricem*), Basílio (*In Ps.* 59, outra Raab): só menções.
- Procópio: é cadeia (copia Orígenes/Rufino na parte de Raab, e traz o «Deus dos montes, não dos vales» e o fio que nunca arrebenta); o OCR é ruim e não se conferiu na imagem; não entrou.
- Orígenes, *Selecta*/escólios gregos: atribuição incerta; não entraram.

## Para outros capítulos
- Crisóstomo, *De paenitentia* hom. 7 (PG 49, 329–331) volta a Raab em Js 6 (a salvação pela penitência).
- Cirilo de Jerusalém, Cat. 10, 11 (PG 33): Josué figura de Cristo; «Raab, a prostituta, que creu, o figurado salvou; o verdadeiro diz: publicanos e prostitutas vos precedem». Serve a Js 6 e a Js 1.
- Teodoreto, *Interpretatio in Psalmos* (Sl 77 LXX): cita Js 2,9 («o temor de vós caiu sobre nós»), útil para Js 5,1 e 9,9.
- Anfilóquio: a água de Jericó (sequência do mesmo sermão) para Js 6 e 2 Rs 2.
- Crisóstomo, *In Matth.* hom. 1 (PG 57, 22): lista as mulheres da genealogia de Jesus.
