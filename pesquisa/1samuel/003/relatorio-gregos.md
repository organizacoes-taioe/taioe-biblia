# Gregos e orientais: relatório de 1 Sm 3

3 achados em `achados-gregos.json`.

## O que entrou
- trecho 1, v. 1,4,10: Teodoreto de Ciro, In I Reg., q. 9 (PG 80, 540 (texto digital): Teodoreto: Deus se manifesta ao menino Samuel e não ao ancião Heli, para repreendê-lo e mostrar que a juventude adornada de virtude vale mais do que cabelos brancos. [`teodoreto-quaest-1reg-9-3,1-10-deus-aparece-ao-menino`, relevância 2]
- trecho 1, v. 17,18: Teodoreto de Ciro, In I Reg., q. 9 (PG 80, 540 (texto digital): Teodoreto: Heli não se envergonha de pedir ao jovem a mensagem de Deus e, ouvida a sentença, a aceita com as palavras «Ele é o Senhor». [`teodoreto-quaest-1reg-9-3,17-18-heli-aceita-o-castigo`, relevância 3]
- trecho 1, v. 18: São João Crisóstomo, III, 4 (c. 4) (PG 47, 353): Crisóstomo: ouvindo a sentença contra a sua casa, Heli não se revolta e responde como servo fiel: «Ele fará o que for do seu agrado». [`crisostomo-adv-oppugnatores-3-3,18-a-resposta-de-heli`, relevância 2]

## Como se procurou
- Partiu-se de `base/` do capítulo (Crisóstomo *De Anna*, Orígenes Hom. 1 e Fragmentos, Teodoreto, Procópio, Efrém, Nazianzeno) e do mapa `pesquisa/fontes/1samuel.md`.
- Além da base, baixaram-se do Wayback (`khazarzar`, PG digital da Univ. do Egeu), um PDF por vez, e buscaram-se por script, sem acentos, os nomes (Ana, Heli, Ofni, Fineias, Samuel, Dagon, Icabod) e as frases de 1 Sm 1–5: Crisóstomo (*Contra os que combatem a vida monástica*, *De precatione*, *De sacerdotio*, *De inani gloria*, *De oratione*, *Quod frequenter*, *De Davide et Saule*, *De mutatione nominum*, *Ad eos qui scandalizati sunt*, *Quales ducendae sint uxores*, *Ad Theodorum lapsum*), Nazianzeno (*Apologética*, *Funebris in patrem*, *Gorgonia*, *Epigramas*, *Carmina ad alios*), Basílio (*Asceticon magnum* e *magnu1*, *Regulae morales*, *Constitutiones asceticae*, *Lacisis*), Orígenes (*De oratione*), Cirilo de Alexandria (*De adoratione*, *Fragmenta in libros Regum*, *Comm. in Lucam*), Gregório de Nissa (*De oratione dominica*, *Vita Mosis*, *In Canticum*, *In inscriptiones Psalmorum*), Atanásio (*Ep. ad Marcellinum*), Teodoreto (*Interpretatio in Psalmos*, *in xii prophetas*). Scripts em `~/.cache/taioe-cont-1sm1-5/gregos/` (`lib.py`, `ch1.py`, `ch1b.py`, `ch2.py`, `ch345.py`).
- Texto grego: transcrição digital da PG (domínio público); marcas de coluna e o rodapé de cada página removidos; espaços de digitação no meio de palavras corrigidos à mão; `Δ` no lugar de `∆`. Os `original` conferem com a fonte salvo essas correções.
- Orígenes, *Hom. in I Reg.* 1: OCR da edição de Baehrens (GCS 33), **não conferido na imagem**; o latim dos `original` foi corrigido pelo contexto (aspas, erros de OCR). Teodoreto: no máximo 3 a 4 frases por achado, `direitos: citação curta` (o PDF segue a edição de 1979).
- Sem autor novo: todos já estão em `autores.json` (ids usados: `crisostomo`, `origenes`, `teodoreto`, `nazianzeno`, `basilio`, `cirilo-alexandria`).

## Quem não comenta (ou ficou de fora)
- **Capítulo magro nos gregos**: só Teodoreto (q. 6–9) e a leitura de Crisóstomo sobre Heli. Nada achado em Basílio, Nazianzeno, Nissa, Atanásio, Cirilo, Orígenes grego sobre «Fala, Senhor».
- Teodoreto q. 6 (as três chamadas como «economia» de Deus) leva a marca «[Διοδώρου]»: é de Diodoro de Tarso, **fora do site**.
- Teodoreto q. 8 («o candeeiro de Deus antes de ser preparado») gira na LXX; o nosso texto traz «ainda não se tinha apagado»: fora.
- Afraates, *Dem.* 15 (siríaco, 3,14) e a *Memra* anônima 22: sem tradução; só pista.
- Efrém (Assemani): OCR com linhas faltando; não usado.
## Pistas
- Nissa, *In Canticum* (GNO VI, 217): «Samuel era um olho, o que vê (o vidente)»: para 1 Sm 9.
