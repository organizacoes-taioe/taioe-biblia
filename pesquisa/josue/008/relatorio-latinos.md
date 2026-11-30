# Js 8: relatório do grupo latinos

12 achados em `achados-latinos.json` (abaixo da meta de 15; os latinos de Js 8 são escassos). Trecho 1: 8; trecho 2: 4.
Agostinho tem 4 (um terço, o limite). Todos os `original` foram conferidos por script contra o texto do Corpus Corporum
(cópias em `~/.cache/taioe-cont-js8-12/latinos/` e no cache do PRINC); o `conferir.mjs` passa.

## O que entrou
1. `haimo-inosee-2-15-vale-de-acor-esperanca-depois-de-hai` (v. 1): Haimo sobre Os 2,15: morto Acã, abriu-se a esperança; Hai é tomada (rel. 2).
2. `ruperto-inosee-2-15-ne-timeas-depois-do-castigo-de-aca` (v. 1): Ruperto, sobre o mesmo versículo; «não temas» só depois do castigo. Depende de Haymo (rel. 1).
3. `agostinho-locutiones-vi-8-1-2-...` (vv. 1-2): «tomarás para ti» é dito a Josué, mas o despojo é do povo (rel. 2).
4. `agostinho-qhept-vi-10-emboscada-na-guerra-justa` (vv. 2, 4): a emboscada na guerra justa; Deus que manda a guerra (rel. 3).
5. `agostinho-qhept-vi-11-...` (vv. 4-8): a emboscada é engano? há mentira justa? (rel. 2). É só a pergunta, sem resposta.
6. `agostinho-locutiones-vi-8-18-gaeson-...` (v. 18): o que é o «dardo» (gaeson): lança gaulesa, ou escudo para Símaco (rel. 2).
7. `pseudo-hugo-excerptiones-js-8-cristo-finge-fraqueza` (vv. 5, 15, 18, 19, 29): Josué finge fugir; Cristo humilha o diabo pela fraqueza aparente (rel. 2). Autor novo.
8. `ambrosio-ep-41-24-...` (vv. 23, 29): o rei de Hai entregue vivo e suspenso, entre os benefícios de Deus (rel. 1; alusão curta).
9. `isidoro-quaest-in-iosue-9-...` (vv. 30-32): o altar sem ferro são as pedras vivas; a lei nova escrita nos corações (rel. 3). Mesma linha de Orígenes H9.
10. `hugo-sv-adnot-dt-27-...` (vv. 30, 32): como Josué escreveu o Deuteronômio num altar: pedras grandes, só os preceitos (rel. 2).
11. `pedro-damiao-perf-monach-5-...` (vv. 33-34): cita Js 8,33; Garizim por amor, Ebal por temor; todos em torno da arca (rel. 3).
12. `bruno-segni-exp-dt-27-...` (vv. 30-31): o altar de pedras brutas é a Igreja, feita de gente ainda não talhada pela pregação (rel. 2). Fala de Dt 27; outro trecho do mesmo Bruno já está em Dt 27 («pedras escritas com clareza»).

## Como se procurou
- BASE.md e `base/`; busca de frase no Corpus Corporum (`fulltext_search`: Hai/Gai/Ahi, Garizim/Hebal/Gebal, «ferrum non tetigit», «leva clypeum», «non contraxit manum», «vallem Achor», «fugam simulantes» etc.) e leitura do cache `cache/josue/latinos/`.
- Conferido contra `conteudo/`: nenhum excerto repetido. O Isidoro X (Garizim e Ebal por amor e por temor) foi retirado: já está em Dt 27 via Rábano (`rabano-dt-iii-25-garizim-por-amor-ebal-por-temor`). O Damião passou na conferência.

## Quem não comenta Js 8 (ou só copia)
- Isidoro VIII–X, pseudo-Beda VIII–X, Rábano I, 10 e II, 1: quase tudo é Orígenes H8–H9 (grupo gregos). Do Rábano, só a série «Allegoriae» tem algo próprio (ver pistas).
- Anselmo de Laon (Glossa, Liber Josue, cap. VIII): só remete a Orígenes e Agostinho. Pedro Comestor, *Hist. scholastica* (cap. VII): só narrativa.
- Hilário, Cesário, Paterius, Ruperto (*De Trinitate*, sem capítulo de Js 8), Gregório Magno, Cassiano, Ambrósio (*De officiis*), Jerônimo (Ep. 53, 3: Hai só na lista), Bernardo: nada próprio sobre Js 8.
- Agostinho: só *Locutiones* e *Quaest.* VI, 10–11; nenhuma outra obra comenta o capítulo.

## Autor novo
- «Autor medieval (atribuído a Hugo de São Vítor)», id `pseudo-hugo-sao-vitor`, séc. XII; sobre: «escritor monástico anônimo; a Patrologia Latina atribui a obra a Hugo de São Vítor, sem certeza»; não oriental. Obra: *Posteriores excerptiones* (Corpus Corporum), PL 175, 673–674. Cadastrar em `autores.json` antes de usar. Os outros 8 autores já estão cadastrados (Haimo de Auxerre, Ruperto, Agostinho, Ambrósio, Isidoro, Hugo de São Vítor, Pedro Damião, Bruno de Segni).
- Haimo: a PL o dá como de Halberstadt, `autores.json` como de Auxerre; usei `haimo` / «Haimo de Auxerre».

## Notas de tradução
- Os textos latinos escrevem «Hai/Gai/Ahi» e «Achor/Achar» (o homem); na tradução usei «Hai» e «Acã», e «vale de Acor» para o lugar. «Hebal» virou «Ebal».
- Ambrósio, Ep. 41 (PL; Ep. 51 dos Maurinos): «regionem Botryonis» traduzi «região dos cachos» (Escol).

## Pistas e sobras (não entraram)
- Agostinho, *Locutiones* VI, v. 12 («a mari» = o lado oeste, o do mar) e v. 22 («no meio do acampamento»), v. 27 («exceptis pecoribus»): notas de língua, rel. 1; passariam de um terço de Agostinho.
- Rábano (ou pseudo-Rábano), *Allegoriae* (PL 112, verbete «Clypeum»): «Leva clypeum… exige crucem»: uma frase só; autoria duvidosa (a edição lista também como «auctor incertus»).
- Hildeberto e Pedro Damião (*Contra clericos aulicos*): Garizim e Ebal só de passagem; Agobardo de Lião (carta XXV): alegoria de Garizim e Ebal com tom antijudaico; Paschásio Radberto, *In Mt* (bem-aventuranças como Garizim e ais como Ebal): eco, sem citar Josué.
- Jerônimo, Comm. in Dan. 9,11: cita Garizim e Ebal de passagem. *De situ* (Gai, Gebal, Garizim): só localização.
- Pseudo-Hugo, *Miscellanea* (PL 177), títulos III–IV: variantes de Orígenes; o texto do Corpus está truncado no trecho do altar.
- Js 9 (para outro capítulo): nada novo; Js 7: Haimo e Ruperto, Os 2,15 («vale de Acor»), servem também a Js 7,24-26.

## OCR e conferência
Textos do Corpus Corporum (PL), sem OCR problemático; conferidos letra a letra por script (ignorando só números de nota e colunas). A numeração de colunas da PL vem das marcas `[page …]` do Corpus; «PL 175, 673» para o pseudo-Hugo e «PL 117, 23» para Haimo foram deduzidas das marcas, sem conferir o volume numa imagem.
