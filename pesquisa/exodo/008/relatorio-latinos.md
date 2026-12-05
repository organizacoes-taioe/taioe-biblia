# Relatório do grupo latinos: Êxodo 8

Pesquisador: latinos (até o séc. XII). Entregue: 9 achados em `achados-latinos.json`.

## O que entrou

- `pseudo-agostinho-serm-20-app-as-ras-e-os-poetas` — Sermão antigo atribuído a Santo Agostinho, Sermão 20 do Apêndice, «Sobre as dez pragas do Egito», Sermão 20, 2 (PL 39, 1781); vv. 1,2,3,4,5,6,7; relevância 2. As rãs figuram os poetas, que com modulação vazia e inflada espalharam fábulas de engano: animal inútil, que só dá voz com gritos importunos.
- `agostinho-quaest-hept-2-24-a-paciencia-de-deus-e-o-alivio` — Santo Agostinho, Questões sobre o Heptateuco, II, 24 (PL 34, 603–604); vv. 11; relevância 3. Passado o castigo, o faraó endurece não só pelo que os magos faziam, mas também pela paciência de Deus, que o poupava: a mesma paciência serve a uns para a penitência, a outros, de mau coração, para resistir.
- `bruno-segni-ex-8-os-mosquitos-e-as-preocupacoes` — São Bruno de Segni, Exposição ao Pentateuco: Êxodo, cap. VIII (sobre Êx 8, 12–14) (PL 164, 247); vv. 12,13,14; relevância 2. Os mosquitos, que picam homens e animais, figuram o cuidado ansioso com os bens passageiros, que atormenta sábios e insensatos; contra ele o Senhor ensina: «Não vos preocupeis».
- `ruperto-trin-ex-1-33-por-que-os-magos-nao-fizeram-mosquitos` — Ruperto de Deutz, Sobre a Trindade e as suas obras: o Êxodo, I, 33 (PL 167, 600); vv. 14,15; relevância 3. Os magos disseram «dedo de Deus» como vencidos, para consolo da própria vergonha; só puderam simular o que se apreende só pela vista (sangue, rãs), não o mosquito, que se prova pela picada.
- `agostinho-quaest-hept-2-25-o-dedo-de-deus-e-o-espirito` — Santo Agostinho, Questões sobre o Heptateuco, II, 25 (PL 34, 604); vv. 15; relevância 3. Os magos reconhecem que são vencidos não por artes mais fortes, mas pelo dedo de Deus, que o Evangelho mostra ser o Espírito Santo (Lc 11,20 com Mt 12,28); e o faraó, apesar disso, continua endurecido.
- `bruno-segni-ex-8-as-moscas-e-a-luxuria` — São Bruno de Segni, Exposição ao Pentateuco: Êxodo, cap. VIII (sobre Êx 8, 17–20) (PL 164, 248); vv. 17,18,19,20; relevância 2. As moscas figuram o espírito de fornicação, vício vergonhoso que atormenta adúlteros e libertinos; não havia moscas em Gessen, porque os santos repelem o assalto da luxúria com jejuns, vigílias e oração.
- `filipe-harvengt-inst-cler-1-5-sacrificar-no-egito` — Filipe de Harvengt, Sobre a instituição dos clérigos, I, 5 (PL 203, 674); vv. 21,22,23,24; relevância 3. O faraó cede um pouco e propõe um meio-termo: sacrificai, mas no Egito. Moisés recusa, porque o povo de Deus não pode compor com o faraó, nem agrada a Deus o sacrifício de quem decide ficar nas trevas do pecado.
- `agostinho-quaest-hept-2-28-as-abominacoes-dos-egipcios` — Santo Agostinho, Questões sobre o Heptateuco, II, 28 (PL 34, 605); vv. 22; relevância 3. Moisés diz que sacrificarão o que os egípcios abominam, e por isso não podem fazê-lo no Egito: o culto dos justos é abominação para os iníquos, como a sua vida.
- `bruno-segni-ex-8-considera-farao-o-que-podes` — São Bruno de Segni, Exposição ao Pentateuco: Êxodo, cap. VIII (sobre Êx 8, 24–27) (PL 164, 248); vv. 24,25,26,27; relevância 2. O faraó, que não aguenta nem as moscas, pede a Moisés que ore por ele; Bruno o interpela: se já não suportas a vara, que será do fogo do céu? Não endureças mais o coração, para que os servos de Deus não deixem de orar por ti.

Autores: Santo Agostinho 3; São Bruno de Segni 3; Sermão antigo atribuído a Santo Agostinho 1; Ruperto de Deutz 1; Filipe de Harvengt 1

Autores novos: nenhum (todos já constam em `ferramentas/autores.json`; os sermões do Apêndice entram como «Sermão antigo atribuído a Santo Agostinho», provavelmente de Cesário de Arles, como no Êx 1).

## Como se procurou

Parti do `BASE.md` e do `base/` de cada capítulo e baixei do Corpus Corporum (`download.php?idno=…&type=file-txt`) o que não estava no cache: Bruno de Segni (*Expositio in Pentateuchum*, 21403, a obra que mais rendeu), Orígenes/Rufino *De principiis* (21750), Agostinho *De diversis quaestionibus* (7400), *Ad Simplicianum* (7399), *De gratia et libero arbitrio* (7476), Ambrosiaster (6990), Ruperto *De voluntate Dei* e *De victoria Verbi Dei* (10903, 10885), Hugo de São Vítor, Filipe de Harvengt (11634), Gilberto de Hoyland (11316) e outros. Varri por expressão regular todo o cache (`cache/exodo*/`, Moralia, Hom. Ez., Reg. past., Bernardo etc.) pelas frases de cada versículo, e usei a busca de frase do Corpus Corporum para achar quem cita cada versículo. O `original` de cada achado foi cortado por script (`lib.py`/`mk.py` em `~/.cache/taioe-cont-ex6-10/latinos/`) do texto do Corpus Corporum (PL), sem retoque, tirando só os números de página/nota de Migne; onde sobrou número solto ou erro óbvio, está dito abaixo. Não conferido contra edição impressa. Colunas da PL tiradas dos marcadores do Corpus Corporum (podem errar uma coluna nas pontas). **Orígenes *Hom. in Ex.* 3–5 (Rufino) e Hilário *Tract. myst.* ficaram de fora**: o OCR do `base/` (GCS 29, CSEL 65) é ruim demais para citar letra a letra e não houve tempo de conferir na imagem; Orígenes entra só pelo *De principiis* (texto limpo do Corpus Corporum, PG 11 em versão de Rufino, sem coluna).

## Quem não comenta (ou não entrou)

Não entrou: Cesário/pseudo-Agostinho, Sermão 21 (rãs, moscas, mosquitos por mandamento: alegoria numerada); Isidoro, Rábano, pseudo-Beda (copiam o Sermão 20 e Agostinho, *Ep.* 55); Agostinho, *Ep.* 55 (cc_7300, cap. 16, 29: o Espírito é o dedo de Deus, os magos falham no 3º sinal, a mosca = inquietude; está copiado por Isidoro), *Serm.* 8 (cc_7334, cap. 11, 14: «Digitus Dei est hic»; longo, plagas × mandamentos), *Enarr. in Ps* 77 (cc_7329, pg 1002: por que os magos não fizeram mosquitos: «occulta causa est»); Agostinho, *Quaest.* II, 26 (Gessen poupada; só o fato) e II, 27 (grego «venientes»). Orígenes, *Hom.* 5 (OCR) não usada; o trecho que há de Gregório está no *Moralia* VII, 53 (entrou no Êx 10, 3). «Amanhã» (v. 6): nada de Agostinho, *Conf.* VIII, 12 ligado a Êx 8,6 nos textos que li; fica para o grupo de modernos (Granada, Sales, Afonso).

## Pistas para outros capítulos e para depois

Hugo, *Adnot.* (nota ao v. 15 da Vulgata): «Digitus Dei est hic. In hoc gravissime peccavit, quia scienter» (curta, pode entrar como citação curta). Gilberto de Hoyland, *Serm. in Cant.* 20, 1 (11316): «Ne longius abeatis» aplicado às filhas de Sião (alusão ao v. 24; pouco). Filipe de Harvengt, *De inst. cler.* I, 6 (a alegoria do faraó e a criação). Jerônimo, *In Ez.* I (21347, PL 25, 19B): «Magi intellexerunt: Digitus Dei est» (curto).

## Para conferir

- Colunas da PL tiradas dos marcadores do Corpus Corporum (podem estar fora por uma coluna nas pontas).
- Numeração de parágrafos e de livros (Moralia, Hom. Ez., *De fide*, *De officiis*, *Hexaemeron*) tirada dos cabeçalhos do Corpus Corporum: conferir antes de publicar.
- Correções no `original` (números de página/nota de Migne e erros de digitação): Bruno, cap. VIII: «nimiis 55 angustiis» → «nimiis angustiis»; Agostinho, *Quaest.* II, 25: «Si ego in Spiriti. Dei» (erro de digitação do Corpus Corporum) → «in Spiritu Dei».
