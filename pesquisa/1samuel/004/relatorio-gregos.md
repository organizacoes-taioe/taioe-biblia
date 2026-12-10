# Gregos e orientais: relatório de 1 Sm 4

6 achados em `achados-gregos.json`.

## O que entrou
- trecho 1, v. 1,2,10,11: Orígenes, Fragm. 1 (Fragmentos em I Reinos (Fragmenta in librum primum Regnorum, escólios de catena), ed. Klostermann): Orígenes: antes de contar a ruína dos filhos de Heli e a perda da arca, a Escritura mostra que eles não se corrigiram, para que ninguém julgue Deus cruel. [`origenes-fragm-1reg-1-4,1-11-deus-nao-e-cruel`, relevância 2]
- trecho 1, v. 3,4,5,11: Teodoreto de Ciro, In I Reg., q. 10 (PG 80, 541 (texto digital): Teodoreto: Deus permitiu a captura da arca para ensinar aos hebreus que quem vive contra a lei não pode confiar na arca como em um amuleto. [`teodoreto-quaest-1reg-10-4,3-11-por-que-a-arca-foi-tomada`, relevância 3]
- trecho 1, v. 3,4,11: Teodoreto de Ciro, In Ps. 77, 61–64 (PG 80, 1500): Teodoreto, lendo o Sl 78: Ofni e Fineias levaram a arca como socorro e pagaram pela própria transgressão; viver no pecado e confiar na proteção divina não combinam. [`teodoreto-ps-77,61-64-ofni-e-fineias-com-a-arca`, relevância 2]
- trecho 1, v. 10,11,17,18: São Basílio Magno, Reg. brev. 47 (PG 31, 1113–1116): Basílio: porque Heli não puniu os filhos como devia, provocou a ira de Deus, que levou ao povo destruído, à arca tomada e à sua própria morte. [`basilio-reg-brev-47-4,11-17-a-arca-e-a-morte-de-heli`, relevância 2]
- trecho 2, v. 13: Orígenes, Fragm. 2 (Fragmentos em I Reinos (Fragmenta in librum primum Regnorum, escólios de catena), ed. Klostermann): Orígenes: Heli, piedoso, temia antes de tudo pela arca e não pelos filhos. [`origenes-fragm-1reg-2-4,13-heli-tremia-pela-arca`, relevância 2]
- trecho 2, v. 17,18: São João Crisóstomo, III, 4 (c. 4) (PG 47, 353): Crisóstomo: a notícia da arca tomada derruba Heli; apesar das suas virtudes, o pecado da negligência com os filhos encobriu tudo. [`crisostomo-adv-oppugnatores-3-4,17-18-a-queda-de-heli`, relevância 2]

## Como se procurou
- Partiu-se de `base/` do capítulo (Crisóstomo *De Anna*, Orígenes Hom. 1 e Fragmentos, Teodoreto, Procópio, Efrém, Nazianzeno) e do mapa `pesquisa/fontes/1samuel.md`.
- Além da base, baixaram-se do Wayback (`khazarzar`, PG digital da Univ. do Egeu), um PDF por vez, e buscaram-se por script, sem acentos, os nomes (Ana, Heli, Ofni, Fineias, Samuel, Dagon, Icabod) e as frases de 1 Sm 1–5: Crisóstomo (*Contra os que combatem a vida monástica*, *De precatione*, *De sacerdotio*, *De inani gloria*, *De oratione*, *Quod frequenter*, *De Davide et Saule*, *De mutatione nominum*, *Ad eos qui scandalizati sunt*, *Quales ducendae sint uxores*, *Ad Theodorum lapsum*), Nazianzeno (*Apologética*, *Funebris in patrem*, *Gorgonia*, *Epigramas*, *Carmina ad alios*), Basílio (*Asceticon magnum* e *magnu1*, *Regulae morales*, *Constitutiones asceticae*, *Lacisis*), Orígenes (*De oratione*), Cirilo de Alexandria (*De adoratione*, *Fragmenta in libros Regum*, *Comm. in Lucam*), Gregório de Nissa (*De oratione dominica*, *Vita Mosis*, *In Canticum*, *In inscriptiones Psalmorum*), Atanásio (*Ep. ad Marcellinum*), Teodoreto (*Interpretatio in Psalmos*, *in xii prophetas*). Scripts em `~/.cache/taioe-cont-1sm1-5/gregos/` (`lib.py`, `ch1.py`, `ch1b.py`, `ch2.py`, `ch345.py`).
- Texto grego: transcrição digital da PG (domínio público); marcas de coluna e o rodapé de cada página removidos; espaços de digitação no meio de palavras corrigidos à mão; `Δ` no lugar de `∆`. Os `original` conferem com a fonte salvo essas correções.
- Orígenes, *Hom. in I Reg.* 1: OCR da edição de Baehrens (GCS 33), **não conferido na imagem**; o latim dos `original` foi corrigido pelo contexto (aspas, erros de OCR). Teodoreto: no máximo 3 a 4 frases por achado, `direitos: citação curta` (o PDF segue a edição de 1979).
- Sem autor novo: todos já estão em `autores.json` (ids usados: `crisostomo`, `origenes`, `teodoreto`, `nazianzeno`, `basilio`, `cirilo-alexandria`).

## Quem não comenta (ou ficou de fora)
- Procópio, cap. 4: copia Teodoreto q. 10. Efrém (Assemani): leitura alegórica (a arca tomada = Cristo entregue aos gentios) em tom anti-judaico: não usado.
- Teodoreto q. 10 continua em 1 Sm 6 (vacas, ratos, tumores de ouro): cortado antes; a parte sobre os ratos fica para 1 Sm 6.
- Nazianzeno, *Or.* 2, 93 junta Heli e Oza (2 Sm 6): Oza é de outro capítulo.
## Pistas
- Grande Cânon de André de Creta, ode 5 («Ofni e Fineias levaram fogo estranho») e ode 6 (a condenação de Heli): texto grego não achado em fonte aberta.
