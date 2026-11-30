# Josué 24: relatório do grupo latinos

12 achados (`achados-latinos.json`): trecho 1 com 9, trecho 2 com 3. Agostinho tem 4 (um terço); os outros 8 autores, um cada. O `conteudo/josue/024.json` tem só 2 trechos (1 = vv. 1–28, 2 = vv. 29–33), e não 3 como diz o pedido: numerei pelo arquivo.

## O que entrou (trecho 1, vv. 1–28)
- Agostinho, *QH* VI, 28 (v. 19, rel. 3): «não podereis servir ao Senhor»: confiar na misericórdia, não em si; a Lei para que a graça superabundasse.
- Agostinho, *QH* VI, 29 (v. 23, rel. 3): os deuses estrangeiros «que estão em vós» são os pensamentos falsos sobre Deus.
- Agostinho, *QH* VI, 30 (vv. 26–27, rel. 3): a pedra que «ouviu» é Cristo, pedra angular e rocha do deserto. Cortei a frase sobre as facas de pedra sepultadas com Josué (acréscimo da LXX 24,31a, fora do nosso texto).
- Agostinho, *De civ. Dei* XVI, 12 (v. 2, rel. 2): a casa de Tare como resto fiel, como a de Noé no dilúvio; também ela serviu a deuses estranhos.
- Cipriano, *Testimonia* II, 16 (vv. 26–27, rel. 2): a pedra de Josué entre os testemunhos de que Cristo é chamado Pedra (é lista de textos; a epígrafe é o comentário).
- Ruperto, *Comentário a Mateus* (Mt 27,9, PL 168, 1569) (v. 15, rel. 2): Deus sempre pediu serviço voluntário: Dt 30 («escolhe a vida») e Js 24,15. O texto do CC traz «coelura» por «coelum»; mantive a grafia da fonte.
- Odo de Cluny, *Collationes* III, 16 (v. 15, rel. 1): o pregador desprezado diz com Josué «eu e a minha casa seguimos o Senhor»; exemplo vale mais que palavra. Citação de memória (diz «sequimur», não «serviemus»).
- Comestor, *Hist. escolástica* (Josué, XVI) (vv. 26–27, rel. 1): os antigos erguiam monumentos duráveis para lembrar a aliança.
- Hugo de São Vítor, *Adnotatiunculae in Judicum* (Jz 2,6, PL 175, 87–88) (vv. 28, 31, rel. 2): pista da base, lida: explica por que Jz 2,6 repete «Josué despediu o povo»: para mostrar o que veio depois da morte de Josué e dos anciãos.

## O que entrou (trecho 2, vv. 29–33)
- Godofredo de Claraval, sermão sobre São Bernardo (v. 31, rel. 2): «serviram ao Senhor todos os dias de Josué e dos anciãos» aplicado à fidelidade dos filhos de um pai espiritual (PL 185; o volume é o do Corpus Corporum, não conferi a edição em papel).
- Isidoro, *De ortu et obitu Patrum* 27 (vv. 29–30, rel. 1): vida resumida de Josué, 27 anos de governo, morte aos 110, sepulcro em Tamnat-Sare onde se mostrava o monumento. (Diz «tribo de Dan», erro de Isidoro; não está no excerto.)
- Adomnán, *De locis sanctis* II, 21 (v. 32, rel. 2): Siquém, os ossos de José e a igreja em cruz sobre o poço de Jacó, vistos por Arculfo.

## Como se procurou
Mesmo método do Js 23 (Corpus Corporum, busca de frase, texto baixado por `get.py`, `ext.py` extrai o original e `build.py` monta o JSON). Frases do capítulo todo: «optio vobis datur», «eligite hodie», «ego autem et domus mea», «non poteritis servire», «Deus sanctus», «fortis aemulator», «auferte deos alienos», «lapis iste erit», «ossa Joseph», «Thamnathsare», «terram in qua non laborastis», «crabrones», «Thare», «cunctis diebus Josue», «centum novellis ovibus» e variantes. Também as obras já em cache (`PRINC/pesquisa/cache/josue/latinos`) e `grep` de «Josue XXIV» nas notas de Migne.

## Quem não comenta (ou só copia)
- Rábano, cap. XV–XVII: copia Agostinho (q. 25–30) e Orígenes (H26, «Ex Adamantio»); o que é dele é alegoria solta (ossos de José = morte do Redentor, Siquém = «ombro», cem ovelhas = a Igreja) e não entrou.
- Anselmo de Laon, *Liber Josue* (Glosa): só remete a Agostinho q. 24–30.
- Jerônimo, Ep. 108, 13: já publicado em Js 19 (`jeronimo-ep108-13-josue-escolheu-o-monte-aspero`, que traz o sepulcro de Josué); a parte de Siquém (poço de Jacó e sepulcros dos patriarcas) ficou de fora por ser repetição de Adomnán e fraca para o v. 32.
- Jerônimo, *De situ* (Siquém «onde sepultaram os ossos de José»): só onomástica, já na base.
- Agostinho, *QH* I, 29 (Gn 14,13, «transfluvialis»: Abraão, o «hebreu», é o que veio do outro lado do rio, como Josué lembra em 24,2.15): vocabulário; fora. *QH* VI, 25 (v. 3, «toda a terra»), 26 (Jericó «lutou»), 27 (vespas/vespões) e 30, fim (por que Josué não censurou o povo por poupar os cananeus): ficam como pistas; q. 27 é hipotética («medos» ou «espíritos»), a de Jericó é só vocabulário.
- Pedro Venerável, *Adv. Petrobrusianos* VI e Geoffroy: Pedro só cita Jz 2,7 para provar o cânon; fora.
- Ernaldo de Bonneval/Drogo (ossos de José como «memória do Salvador»), Comestor sobre a idade de Josué (44+40+26 anos, tradição hebraica): alegoria solta e muito hipotético; fora.
- Hildeberto, Hugo (*Posteriores excerptiones*), Cassiano, Gregório, Beda, Cesário, Máximo, Hilário, Bernardo, Damião, Cassiodoro: sem passagem sobre Js 24 (conferidas por busca de frase e pelos textos em cache).
- Pistas não seguidas: *De civ. Dei* XVIII (Js em geral); Bernardo e Pedro Damião podem ter alusões a «eu e a minha casa» sem a referência, não achei.

## Autores novos
- **Godofredo de Claraval** (`godofredo-de-claraval`, Geoffroy de Auxerre): c. 1115–depois de 1188, monge cisterciense, secretário de São Bernardo e depois abade de Claraval; não é santo; não oriental. Sobre: «monge cisterciense, secretário de São Bernardo e depois abade de Claraval (não é santo)». Obra: sermão (PL 185).
- Já em `autores.json`: Hugo de São Vítor, Adomnán, Odo de Cluny, Ruperto, Cipriano, Comestor, Isidoro, Agostinho, Hervé (este em Js 23). Confirmar que os `autor_id` batem com os usados nos outros capítulos (`hugo-sao-vitor`, `adomnan`, `odo-de-cluny`, `pedro-comestor`, `herve-de-bourg-dieu`).

## Cuidados
- Nada precisou de OCR: todos os textos vêm do Corpus Corporum (PL de Migne revisto, sem OCR).
- Tirei dos `original`: números de coluna, notas de Migne, números de página perdidos no meio do texto e variantes entre colchetes.
- Conferido com `grep -rlF` em `WT/conteudo/` (início e fim de cada `original`): nenhuma repetição.
