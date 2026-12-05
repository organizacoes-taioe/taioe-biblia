# Relatório do grupo latinos: Êxodo 10

Pesquisador: latinos (até o séc. XII). Entregue: 8 achados em `achados-latinos.json`.

## O que entrou

- `agostinho-quaest-hept-2-36-patiente-fui-por-isso-diz-gravei` — Santo Agostinho, Questões sobre o Heptateuco, II, 36 (PL 34, 607); vv. 1,2; relevância 3. Deus não precisa da malícia de ninguém: «endureci o seu coração» quer dizer «fui paciente com ele», e essa paciência tornava o ânimo mau mais obstinado.
- `gregorio-moralia-7-53-ate-quando-recusaras-te-humilhar` — São Gregório Magno, Morais sobre Jó, VII, 53 (PL 75, 796); vv. 3,25,26; relevância 3. Os justos, oprimidos por fora, dominam por dentro tudo o que se ergue na glória carnal; por isso Moisés, vindo do deserto, repreende com autoridade o rei do Egito: «Até quando não queres submeter-te a mim?».
- `bruno-segni-ex-10-os-gafanhotos-e-o-vento-da-soberba` — São Bruno de Segni, Exposição ao Pentateuco: Êxodo, cap. X (sobre Êx 10, 12–15) (PL 164, 251); vv. 12,13,14,15; relevância 2. Os gafanhotos figuram a multidão dos vícios e dos espíritos malignos, que o vento do oriente leva; esse vento é a soberba, princípio de todo pecado, e toda desobediência é soberba.
- `ambrosio-hexaemeron-5-82-o-gafanhoto-ministro-da-justica` — Santo Ambrósio, Os Seis Dias da Criação, V, 23, 82–83 (PL 14, 239); vv. 12,13,14,15; relevância 2. O gafanhoto, que ocupa uma região em formação cerrada, não devasta enquanto não recebe o sinal de Deus; como no Êxodo, é ministro do castigo; e Deus deu à ave seleucida o remédio contra ele.
- `pseudo-agostinho-serm-20-app-o-gafanhoto-sem-rei` — Sermão antigo atribuído a Santo Agostinho, Sermão 20 do Apêndice, «Sobre as dez pragas do Egito», Sermão 20, 2 (PL 39, 1782); vv. 12,13,14,15; relevância 2. O gafanhoto, que sem rei marcha em ordem, envergonha os homens, que, feitos racionais, nem se governam com ordem nem suportam com paciência o governo do rei, Deus.
- `ruperto-trin-ex-1-38-o-peccavi-sem-fe-nao-vale` — Ruperto de Deutz, Sobre a Trindade e as suas obras: o Êxodo, I, 38 (PL 167, 605–606); vv. 12,13,14,15,16,17; relevância 3. Os gafanhotos são tropas de Deus, pequenos e fracos, mas bastantes para vencer o exército do faraó; o faraó diz «pequei» como quem se rende e, passado o aperto, endurece: não basta dizer «pequei» sem fé.
- `ruperto-trin-ex-1-39-as-trevas-e-o-olho-da-cobica` — Ruperto de Deutz, Sobre a Trindade e as suas obras: o Êxodo, I, 39 (PL 167, 606–607); vv. 21,22,23; relevância 3. O olho da cobiça escurece o homem todo: quem se deixa dominar por ela não reconhece nenhum próximo, e por isso se diz dos egípcios, nas trevas, que ninguém viu o seu irmão.
- `bruno-segni-ex-10-nao-vereis-mais-o-meu-rosto` — São Bruno de Segni, Exposição ao Pentateuco: Êxodo, cap. X (sobre Êx 10, 28–29) (PL 164, 252); vv. 28,29; relevância 2. Moisés tornou a ver o faraó; por isso a frase se entende assim: na Escritura «ver» muitas vezes é ter misericórdia, e Moisés diz que não terá mais misericórdia dele nem rogará mais a Deus por ele.

Autores: São Bruno de Segni 2; Ruperto de Deutz 2; Santo Agostinho 1; São Gregório Magno 1; Santo Ambrósio 1; Sermão antigo atribuído a Santo Agostinho 1

Autores novos: nenhum (todos já constam em `ferramentas/autores.json`; os sermões do Apêndice entram como «Sermão antigo atribuído a Santo Agostinho», provavelmente de Cesário de Arles, como no Êx 1).

## Como se procurou

Parti do `BASE.md` e do `base/` de cada capítulo e baixei do Corpus Corporum (`download.php?idno=…&type=file-txt`) o que não estava no cache: Bruno de Segni (*Expositio in Pentateuchum*, 21403, a obra que mais rendeu), Orígenes/Rufino *De principiis* (21750), Agostinho *De diversis quaestionibus* (7400), *Ad Simplicianum* (7399), *De gratia et libero arbitrio* (7476), Ambrosiaster (6990), Ruperto *De voluntate Dei* e *De victoria Verbi Dei* (10903, 10885), Hugo de São Vítor, Filipe de Harvengt (11634), Gilberto de Hoyland (11316) e outros. Varri por expressão regular todo o cache (`cache/exodo*/`, Moralia, Hom. Ez., Reg. past., Bernardo etc.) pelas frases de cada versículo, e usei a busca de frase do Corpus Corporum para achar quem cita cada versículo. O `original` de cada achado foi cortado por script (`lib.py`/`mk.py` em `~/.cache/taioe-cont-ex6-10/latinos/`) do texto do Corpus Corporum (PL), sem retoque, tirando só os números de página/nota de Migne; onde sobrou número solto ou erro óbvio, está dito abaixo. Não conferido contra edição impressa. Colunas da PL tiradas dos marcadores do Corpus Corporum (podem errar uma coluna nas pontas). **Orígenes *Hom. in Ex.* 3–5 (Rufino) e Hilário *Tract. myst.* ficaram de fora**: o OCR do `base/` (GCS 29, CSEL 65) é ruim demais para citar letra a letra e não houve tempo de conferir na imagem; Orígenes entra só pelo *De principiis* (texto limpo do Corpus Corporum, PG 11 em versão de Rufino, sem coluna).

## Quem não comenta (ou não entrou)

Não entrou: Ruperto XL (síntese das dez pragas); Bruno, as trevas (cap. X: «tenebrae exteriores cordis caecitatem», com o paralelo das três horas da Paixão); Isidoro/pseudo-Beda (cópias); Agostinho, *Quaest.* II, 37 (o mesmo que II, 36) e II, 38 (Moisés, não Aarão, estende a mão ao céu: «etiam minus posse qui plus potest»); Gregório, *Hom. Ev.* e *Moralia* sobre as trevas: não achei trecho que cite o versículo. «Quem são os que vão?» (v. 8-11.24-26: crianças e rebanhos): não achei comentário latino ≤ séc. XII que explique o versículo além de Bruno («noluit Moyses sine gregibus ire») e Pedro Comestor; Orígenes, *Hom.* 4 (OCR) e Cesário, *Serm.* 98 não achados em texto limpo. «Contar aos filhos e aos netos» (v. 2): só Ruperto, *De Trin.* I, 5, 8 (que cita o texto em Gn 12) e nada do que pedia.

## Pistas para outros capítulos e para depois

Ruperto, *In Regulam S. Benedicti*, Prólogo (cc_10906, PL 170): o endurecimento do faraó como inveja que cresce com os benefícios feitos a Israel («lutum, quanto magis ardenti sole uritur, tanto magis durum efficitur») e a reconciliação com Rm 9 («ex persona objicientis», segundo Orígenes e Jerônimo). Hugo, *Adnot.*: «Non videbo ultra faciem tuam. Subaudi: nisi me accerseris prius; quia vidit postea eo accersente» (curto, v. 29). Agostinho, *Enarr. in Ps* 77 (as trevas), não relido. Jerônimo, *In Is.* 50,3 (7170, pg 0476C): «tribus diebus in Aegypto tenebras fecit palpabiles… coelum quasi sacco opertum».

## Para conferir

- Colunas da PL tiradas dos marcadores do Corpus Corporum (podem estar fora por uma coluna nas pontas).
- Numeração de parágrafos e de livros (Moralia, Hom. Ez., *De fide*, *De officiis*, *Hexaemeron*) tirada dos cabeçalhos do Corpus Corporum: conferir antes de publicar.
- Correções no `original` (números de página/nota de Migne e erros de digitação): Ambrósio, *Hex.* V, 83: «sic 111 enim» → «sic enim» e o «83.» foi retirado do começo do segundo parágrafo.
