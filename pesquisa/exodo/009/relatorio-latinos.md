# Relatório do grupo latinos: Êxodo 9

Pesquisador: latinos (até o séc. XII). Entregue: 9 achados em `achados-latinos.json`.

## O que entrou

- `bruno-segni-ex-9-a-peste-dos-rebanhos-e-os-bens` — São Bruno de Segni, Exposição ao Pentateuco: Êxodo, cap. IX (sobre Êx 9, 1–7) (PL 164, 248–249); vv. 1,2,3,4,5,6,7; relevância 3. A perda dos bens exteriores é prova ou castigo; quem é açoitado nas coisas de fora deve dar graças, converter-se e confessar o pecado, para não se endurecer como o faraó e não ser atingido na própria alma.
- `gregorio-moralia-11-13-obdurar-e-nao-amolecer` — São Gregório Magno, Morais sobre Jó, XI, 13 (PL 75, 959); vv. 12; relevância 3. Deus «endurece» por justiça quando não amolece, pela graça, o coração réprobo; do mesmo modo, «encerra» o homem deixando-o nas trevas das suas obras.
- `agostinho-quaest-hept-2-32-conservado-para-os-vasos` — Santo Agostinho, Questões sobre o Heptateuco, II, 32 (PL 34, 606); vv. 16; relevância 3. O faraó foi poupado por paciência: Deus sabe servir-se bem dos maus, sem os criar para a malícia, e os suporta até quando convém, para admoestar e exercitar os bons.
- `ambrosiaster-rom-9-17-conservado-para-ser-exemplo` — Ambrosiaster, Comentário à Carta aos Romanos, sobre Rm 9, 17 (PL 17, 137–138); vv. 16; relevância 3. Ambrosiaster explica que «conservei» e «suscitei» têm o mesmo sentido: o faraó, réu de morte, foi mantido com vida por pouco tempo, para que, no seu castigo, as gentes reconhecessem o único Deus.
- `ruperto-voluntate-dei-26-duritia-tua-quasi-virga` — Ruperto de Deutz, Sobre a vontade de Deus, cap. 26 (PL 170, 453); vv. 16; relevância 3. Deus não fez o faraó mau: encontrando-o mau, levantou-o rei para usar a sua dureza como vara contra o seu povo, e para que, quebrada essa dureza, toda a terra conhecesse o poder de Deus.
- `pseudo-agostinho-serm-20-app-vozes-granizo-e-fogo` — Sermão antigo atribuído a Santo Agostinho, Sermão 20 do Apêndice, «Sobre as dez pragas do Egito», Sermão 20, 2 (PL 39, 1781–1782); vv. 23,24; relevância 2. Deus não fere em silêncio: manda vozes e doutrina do céu para que o castigado reconheça a culpa; o granizo devasta o que ainda nasce de vício, e o fogo consome espinhos e abrolhos.
- `bruno-segni-ex-9-feliz-serias-farao-se-terminasses` — São Bruno de Segni, Exposição ao Pentateuco: Êxodo, cap. IX (sobre Êx 9, 27–28) (PL 164, 250); vv. 27,28; relevância 2. A confissão do faraó, tomada à letra, seria perfeita; Bruno lamenta que ele não a tenha levado adiante: feliz serias, faraó, se fizesses como dizes e não endurecesses mais o coração.
- `agostinho-quaest-hept-2-35-temer-o-castigo-nao-e-temer-a-deus` — Santo Agostinho, Questões sobre o Heptateuco, II, 35 (PL 34, 607); vv. 27,28,29,30; relevância 3. Moisés diz que o faraó ainda não teme ao Senhor: temer o castigo é fácil, mas não é temer a Deus com o temor de piedade, como o de Jacó.
- `ruperto-victoria-4-20-o-peccavi-do-farao-que-nao-pode-mais` — Ruperto de Deutz, Sobre a vitória do Verbo de Deus, IV, 20 (PL 169, 1285–1286); vv. 27,28,34,35; relevância 2. O faraó, que falava com dureza («Não conheço o Senhor»), ferido, diz duas vezes «pequei» falsamente, e só quando já não pode enganar manda partir; no mar, fala por fim com brandura.

Autores: São Bruno de Segni 2; Santo Agostinho 2; Ruperto de Deutz 2; São Gregório Magno 1; Ambrosiaster 1; Sermão antigo atribuído a Santo Agostinho 1

Autores novos: nenhum (todos já constam em `ferramentas/autores.json`; os sermões do Apêndice entram como «Sermão antigo atribuído a Santo Agostinho», provavelmente de Cesário de Arles, como no Êx 1).

## Como se procurou

Parti do `BASE.md` e do `base/` de cada capítulo e baixei do Corpus Corporum (`download.php?idno=…&type=file-txt`) o que não estava no cache: Bruno de Segni (*Expositio in Pentateuchum*, 21403, a obra que mais rendeu), Orígenes/Rufino *De principiis* (21750), Agostinho *De diversis quaestionibus* (7400), *Ad Simplicianum* (7399), *De gratia et libero arbitrio* (7476), Ambrosiaster (6990), Ruperto *De voluntate Dei* e *De victoria Verbi Dei* (10903, 10885), Hugo de São Vítor, Filipe de Harvengt (11634), Gilberto de Hoyland (11316) e outros. Varri por expressão regular todo o cache (`cache/exodo*/`, Moralia, Hom. Ez., Reg. past., Bernardo etc.) pelas frases de cada versículo, e usei a busca de frase do Corpus Corporum para achar quem cita cada versículo. O `original` de cada achado foi cortado por script (`lib.py`/`mk.py` em `~/.cache/taioe-cont-ex6-10/latinos/`) do texto do Corpus Corporum (PL), sem retoque, tirando só os números de página/nota de Migne; onde sobrou número solto ou erro óbvio, está dito abaixo. Não conferido contra edição impressa. Colunas da PL tiradas dos marcadores do Corpus Corporum (podem errar uma coluna nas pontas). **Orígenes *Hom. in Ex.* 3–5 (Rufino) e Hilário *Tract. myst.* ficaram de fora**: o OCR do `base/` (GCS 29, CSEL 65) é ruim demais para citar letra a letra e não houve tempo de conferir na imagem; Orígenes entra só pelo *De principiis* (texto limpo do Corpus Corporum, PG 11 em versão de Rufino, sem coluna).

## Quem não comenta (ou não entrou)

Não entrou: Rábano/Isidoro/pseudo-Beda (os cortes são cópias de Agostinho e do Sermão 20); Ruperto XXXVI-XXXVII (úlceras, granizo: alegoria por mandamento); Bruno, as úlceras e o forno (cap. IX, «cinis de camino»: alegoria); Agostinho, *Quaest.* II, 30 (Faraó endurecido porque o gado de Israel não morreu), II, 31 (cinza para o céu), II, 33 (servos que temeram: é questão de datas) e II, 34; Pedro Damião, *Opusc.* XXXIII (10078, cap. 3): cita Êx 9,31 («serotina») só para dizer que Deus escalona as colheitas (de passagem). O pedido de «Moisés que estende as mãos fora da cidade» (v. 29.33) e dos «servos que temeram» (v. 20-21): nada de bom em latim antigo além do que já está nos achados; **Orígenes, *Hom.* 4 (OCR)** teria o primeiro, não conferido.

## Pistas para outros capítulos e para depois

Agostinho, *De gratia et lib. arb.* 45 (cc_7476, cap. 23): «Nec ideo auferatis a Pharaone liberum arbitrium… Deus induravit per justum judicium, et ipse Pharao per liberum arbitrium» (ótimo, mas já há muito sobre o endurecimento nos Êx 7–8; ficou como reserva para o Êx 9,12 se quiserem) e *Ad Simpl.* I, 2, 15 (cc_7399: «obduratio Dei est nolle misereri», reserva para 9,16). Eucério, *Instructiones* I (7551): «et indurat Dominus peccatorem deserendo». Gregório, *Moralia* XVII e XXXV, 48 (grêlo: «ira de coelo» dos *vasa irae*). Ruperto, *De victoria Verbi Dei* IV, 16 (o «Peccavi» de Saul e Davi; para modernos: Afonso/Sales).

## Para conferir

- Colunas da PL tiradas dos marcadores do Corpus Corporum (podem estar fora por uma coluna nas pontas).
- Numeração de parágrafos e de livros (Moralia, Hom. Ez., *De fide*, *De officiis*, *Hexaemeron*) tirada dos cabeçalhos do Corpus Corporum: conferir antes de publicar.
- Correções no `original` (números de página/nota de Migne e erros de digitação): Ruperto, *De vol. Dei* 26: «potentia uti, 281 sed» → «potentia uti, sed»; Ambrosiaster: «ScripturaPharaoni» (junção por nota de rodapé) → «Scriptura Pharaoni».
