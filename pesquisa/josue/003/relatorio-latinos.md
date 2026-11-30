# Josué 3, grupo latinos: relatório

16 achados em `achados-latinos.json` (Js 3 tem um trecho só; versículos cobertos: 3, 4, 6, 7, 13 a 17). Textos do Corpus Corporum
(PL), copiados dos caches de `PRINC/pesquisa/cache/josue/` e de `~/.cache/taioe-cont-js3-7/latinos/` (baixados por `download.php`).
Nenhum excerto repete os de `001.json` e `002.json` (conferido com `grep -rF` da primeira frase em `WT/conteudo/`).
Nenhum autor passa de um terço: Agostinho 4 (QH, En. Sl 113 duas vezes, *De civ. Dei*), Ruperto 2, os demais 1.

## O que entrou

- agostinho-qh-vi-3 (rel. 2): a arca vai dois mil côvados à frente para ser vista; a coluna de nuvem já se retirara (vv. 3-4).
- agostinho-enps113-s1-1 (rel. 3): o Jordão não recuou, parou no alto; o fato real é também sinal do futuro (vv. 13-17).
- agostinho-enps113-s1-7 (rel. 3): o Jordão «volta atrás» quando o batizado se converte a Deus (v. 16).
- agostinho-civdei-x-17 (rel. 2): a arca guarda a Lei do Deus único; o Jordão seco é testemunho dessa Lei (vv. 13-17).
- isidoro-iosue-iii (rel. 2): sacerdotes e levitas que levam a arca e iluminam o povo = o ministério da Igreja no batismo (vv. 3, 6, 17). Resumo de Orígenes H4.
- damiao-collectanea-js (rel. 2): águas de cima firmes e de baixo no mar Morto = os batizados que perseveram e os que se perdem; exortação própria (vv. 13, 16).
- ruperto-josue-xiii (a) (rel. 2): «como estive com Moisés»: o mesmo poder que dividiu o mar divide o Jordão (vv. 7, 13, 17).
- ruperto-josue-xiii (b) (rel. 2): as águas de baixo esgotadas = as cerimônias da Lei antiga; as de cima = a fé do Evangelho (vv. 13, 16). Cortado antes da etimologia Adom/Sartã (alegoria de nomes).
- pseudoagostinho-app35-4 (rel. 2): o povo velho morre no deserto, o novo passa o Jordão para receber o reino (v. 17).
- hilario-tractps65-10-11 (rel. 3): «que me adianta o Jordão que secou antes de eu nascer?»: o mesmo rio, consagrado no batismo do Senhor, abre-nos o caminho (vv. 13, 17).
- cromacio-mt3-3 (rel. 3): Josué guiou no Jordão com o Senhor à frente; Cristo nos guia pelas mesmas águas (vv. 3, 17).
- crisologo-s160 (rel. 2): o Jordão fugiu da arca, mas não da Trindade: a Lei ensina pelo temor, a graça pelo amor (vv. 13, 16).
- bernardo-laude-ix-16 (rel. 2): o Jordão serviu a Deus muitas vezes, já abrindo passagem seca a Josué (vv. 16-17).
- ricardo-exterminatione-ii-1 (rel. 2): o rio que corre para baixo = as afeições; só a arca presente (a contemplação) o faz recuar (v. 13). Uso moral.
- maximo-turim-s10 (rel. 2): o Jordão que secou para Josué quis juntar as ondas para tocar o Senhor batizado (vv. 16-17). Atribuição incerta (também entre os sermões de Agostinho).
- comestor-historia-escolastica-js-3 (rel. 2): por que o rio estava intransponível (degelo e chuva tardia) e a ordem da travessia (vv. 14-17).

Lacunas: não achei latino que comente de fato os vv. 1-2, 5 («santificai-vos»), 8-12 (v. 10, o Deus vivo). Só Orígenes (grupo gregos) e Rábano (cópia dele).

## Como se procurou

- `base/` do capítulo (Agostinho QH, Isidoro, pseudo-Beda, Rábano, Ruperto, Cesário/S35, Jerônimo, Ambrósio, Hilário OCR) e as pistas.
- Busca de frases no Corpus Corporum (`fulltext_search.php`, índice de frases) com ~90 combinações (Jordanis/Iordanis, arca, sacerdotes, steterunt, retrorsum, siccus,
  transitus, sanctificamini, «Deus vivens», «hodie incipiam exaltare te», etc.); resultados em `latinos/achados_busca.json` (~770 frases). Lidos no texto inteiro os candidatos.
- Grep nos caches já baixados (Agostinho, Ambrósio, Jerônimo, Hugo de S. Vítor) por «arca» perto de «Jordan».
- A busca só acha as palavras na forma exata dentro da mesma frase: o que cita Js 3 com outras palavras pode ter escapado.

## Quem não comenta (ou só de passagem)

- Rábano: tudo o que não é Agostinho (QH) ou Isidoro é Orígenes H4 (marcas «Ex Adamantio»); não usado.
- pseudo-Beda: cópia de Isidoro III. Isidoro III também é resumo de Orígenes H4; entrou uma vez só.
- Jerônimo: *Ep.* 53 (a Paulino, no corpus como Ep. 76) e *Adv. Iov.* I, 21 só resumem Josué (o Jordão, Galgala, Jericó); a «água das núpcias que secou» do *Adv. Iov.* é obscura (fica para Js 5).
- Ambrósio: *De mysteriis* I, 9 (o Jordão voltou atrás, de passagem), *Exp. Sl 61*, 32 (o Jordão que recua como lição de despojamento: só alude ao Sl 113), *In Lc* II, 78: sem comentário a Js 3; não usados.
- Cassiano, Tertuliano, Cipriano, Lactâncio, Gregório Magno (*Moralia*, *Hom.*): nada achado sobre Js 3 (Gregório só cita Eliseu e o Jordão de passagem).
- Beda: nenhuma obra sobre Josué; *In Lc* 8,1 trata de Js 5.
- Cesário/S35 §1: Js 1,11 (já em 001). Hilário, *Tract. myst.* II, 7: o OCR é ilegível (não se conferiu na imagem do CSEL 65); não usado.
- Pistas do Corpus: Concílio IV de Toledo (can. 6) e Pseudo-Isidoro («o povo passou o Jordão com a arca *semel*: uma só imersão do batismo»): é cânon de concílio, não Padre; fica como pista.
- Aelredo, sermão 9 (as águas de cima e de baixo = o bom e o mau povo judeu; alegoria longa): não usado. Gerhoh, Bruno Cartuxo, Hervé de Bourg-Dieu, Franco de Affligem, Tomás Cisterciense: citam o Jordão dividido de passagem.
- *De mirabilibus Sacrae Scripturae* (pseudo-Agostinho, c. 655), I, 1: comenta Js 3 com a explicação natural do milagre e o exemplo de Ciro no Ganges; texto esquisito, não usado.

## Autores novos (não estão em `ferramentas/autores.json`)

- **Pedro Comestor** (`comestor`): c. 1100–1178; mestre de Paris, depois cônego de São Vítor, autor da *Historia scholastica*. Sobre: «mestre de Paris e cônego de São Vítor (c. 1100–1178), autor da *História escolástica*». Não oriental. Não é santo (nem Padre); rel. 2, pode ser cortado.
- Os demais existem: Agostinho, Isidoro, Pedro Damião, Ruperto, «Sermão antigo atribuído a Santo Agostinho», Hilário, Cromácio, Pedro Crisólogo, Bernardo, Ricardo de São Vítor, Máximo de Turim. Os `autor_id` dos achados são slugs (`agostinho`, `isidoro`, `damiao`, `ruperto`, `pseudoagostinho`, `hilario`, `cromacio`, `crisologo`, `bernardo`, `ricardo`, `maximo`, `comestor`) como no modelo de Números; o `autor` leva o nome exato de `autores.json`, menos o Comestor.

## Para outros capítulos

- Js 4 (doze pedras): Pedro Damião, *Collectanea* (cap. II: os doze «durissimos lapides» = os exemplos dos apóstolos); Pedro Crisólogo, S170 (os doze lapides do Jordão = os apóstolos); Gregório de Tours, *De mir. S. Martini* II, 2; Ruperto, *In Matth.* IV (comenta Js 4,8-9).
- Js 5 (circuncisão, maná): Beda, *In Lc* 8,1 (13,5–9: Josué dá o maná e circuncida com a pedra, figura do Senhor depois do batismo); Abelardo, *Sermões* 5 (cultris petrinis); Jerônimo, *Adv. Iov.* I, 21; Isidoro, *De fide cath.* III, 17
- Js 6 (Jericó): Agostinho, *Civ. Dei* X, 17 (os muros caíram sem aríete, depois da arca sete vezes; o trecho do Jordão entrou aqui); Bruno de Segni, *Sententiae* II, 1 (Josué secou o Jordão, derrubou Jericó e parou o sol: só pela fé); Bernardo, *Laude* IX.
- Js 7: Adriano I, *Epist.* («Surge, sanctifica populum»: Josué prostrado diante da arca).
- Js 1,11 (os três dias): Cesário/S35 §1 (já publicado).

## Problemas

- `fonte_url`: dei o permalink de obra do Corpus Corporum (`mlat.uzh.ch/browser/cps_2.…`), sem a página do versículo, como no catálogo.
- As páginas da PL (`edicao`) vêm dos marcadores de coluna do Corpus; em Damião (PL 145, 1069–1070) e Cromácio (PL 20, 329D–330B) a coluna é aproximada.
- Conferi o `original` contra o texto do Corpus (PL), não contra a imagem de Migne.
