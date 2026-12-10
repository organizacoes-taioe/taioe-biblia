# Gregos e orientais: relatório de 1 Sm 5

3 achados em `achados-gregos.json`.

## O que entrou
- trecho 1, v. 2,3,4: Orígenes, Fragm. 3 (Fragmentos em I Reinos (Fragmenta in librum primum Regnorum, escólios de catena), ed. Klostermann): Orígenes: Dagon caiu diante da arca para ser quebrado e para que os filisteus soubessem que Deus não fora vencido: foi o pecado de Israel que causou a derrota. [`origenes-fragm-1reg-3-5,2-4-dagon-caiu-diante-da-arca`, relevância 3]
- trecho 1, v. 2,3,4,6: Teodoreto de Ciro, In I Reg., q. 10 (PG 80, 541 (texto digital): Teodoreto: os filisteus puseram a arca junto do seu ídolo e aprenderam a força de Deus ao ver Dagon caído e despedaçado e ao ser feridos. [`teodoreto-quaest-1reg-10-5,2-6-dagon-e-o-castigo`, relevância 3]
- trecho 1, v. 2,3,6: Teodoreto de Ciro, In Ps. 77, 61 e 66 (PG 80, 1500–1501): Teodoreto, lendo o Sl 78: os filisteus puseram a arca diante de Dagon, e Deus, deixando a longanimidade, os feriu com uma praga vergonhosa. [`teodoreto-ps-77,61-66-a-arca-e-dagon`, relevância 2]

## Como se procurou
- Partiu-se de `base/` do capítulo (Crisóstomo *De Anna*, Orígenes Hom. 1 e Fragmentos, Teodoreto, Procópio, Efrém, Nazianzeno) e do mapa `pesquisa/fontes/1samuel.md`.
- Além da base, baixaram-se do Wayback (`khazarzar`, PG digital da Univ. do Egeu), um PDF por vez, e buscaram-se por script, sem acentos, os nomes (Ana, Heli, Ofni, Fineias, Samuel, Dagon, Icabod) e as frases de 1 Sm 1–5: Crisóstomo (*Contra os que combatem a vida monástica*, *De precatione*, *De sacerdotio*, *De inani gloria*, *De oratione*, *Quod frequenter*, *De Davide et Saule*, *De mutatione nominum*, *Ad eos qui scandalizati sunt*, *Quales ducendae sint uxores*, *Ad Theodorum lapsum*), Nazianzeno (*Apologética*, *Funebris in patrem*, *Gorgonia*, *Epigramas*, *Carmina ad alios*), Basílio (*Asceticon magnum* e *magnu1*, *Regulae morales*, *Constitutiones asceticae*, *Lacisis*), Orígenes (*De oratione*), Cirilo de Alexandria (*De adoratione*, *Fragmenta in libros Regum*, *Comm. in Lucam*), Gregório de Nissa (*De oratione dominica*, *Vita Mosis*, *In Canticum*, *In inscriptiones Psalmorum*), Atanásio (*Ep. ad Marcellinum*), Teodoreto (*Interpretatio in Psalmos*, *in xii prophetas*). Scripts em `~/.cache/taioe-cont-1sm1-5/gregos/` (`lib.py`, `ch1.py`, `ch1b.py`, `ch2.py`, `ch345.py`).
- Texto grego: transcrição digital da PG (domínio público); marcas de coluna e o rodapé de cada página removidos; espaços de digitação no meio de palavras corrigidos à mão; `Δ` no lugar de `∆`. Os `original` conferem com a fonte salvo essas correções.
- Orígenes, *Hom. in I Reg.* 1: OCR da edição de Baehrens (GCS 33), **não conferido na imagem**; o latim dos `original` foi corrigido pelo contexto (aspas, erros de OCR). Teodoreto: no máximo 3 a 4 frases por achado, `direitos: citação curta` (o PDF segue a edição de 1979).
- Sem autor novo: todos já estão em `autores.json` (ids usados: `crisostomo`, `origenes`, `teodoreto`, `nazianzeno`, `basilio`, `cirilo-alexandria`).

## Quem não comenta (ou ficou de fora)
- Cirilo (*De adoratione*, *Fragmenta in Reg.*), Crisóstomo, Nazianzeno, Basílio, Nissa, Atanásio, Teodoreto (*xii prophetas*): nenhuma menção a Dagon, ao limiar ou aos tumores nos textos varridos.
- Procópio cap. 5: só copia Teodoreto q. 10 e traz Áquila («fagedena») e Josefo («disenteria»; Josefo fora do site).
- Efrém (Assemani): OCR incompleto; lê Dagon e a arca como o fim do culto antigo: não usado.
## Pistas
- Hinografia bizantina e Atanásio/Eusébio sobre Dagon: não achados em fonte aberta. Procurar no Cânon do Sábado Santo ou nas odes mariais («a arca santificada», Maria).
- Teodoreto, *Interpretatio in Psalmos* 77 (LXX) 66 (PG 80, 1501): entrou. Os ratos ficam em 1 Sm 6.
