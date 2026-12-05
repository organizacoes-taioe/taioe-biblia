# Êx 6: relatório do grupo modernos

Meta do pedido: 5 a 8 achados. Entregues: **3**.

## O que entrou (3)

- `tomas-st-ii-ii-q174-a6-o-nome-adonai-e-moises` (São Tomás de Aquino, trecho 1, vv. 2, 3, rel. 3): Aos patriarcas Deus se mostrou como o Onipotente; a Moisés revela mais plenamente a simplicidade da sua essência, e o nome santo é guardado com veneração.
- `tomas-st-ii-ii-q1-a7-nome-adonai-fe-explicita` (São Tomás de Aquino, trecho 1, vv. 3, rel. 2): Que Deus se dê a conhecer a Moisés melhor do que aos patriarcas mostra que a fé é a mesma, mas se explicita com o tempo.
- `lourenco-circuncisao-quatro-circuncisoes-os-labios` (São Lourenço de Bríndisi, trecho 1, vv. 12, 30, rel. 3): Moisés confessa-se «incircunciso nos lábios»; Lourenço vê aí uma circuncisão que falta a muitos hoje: a da língua, que nasce da circuncisão do coração.

Notas:
- `tomas-st-ii-ii-q174-a6-o-nome-adonai-e-moises`: Tomás cita a Vulgata («nomen meum Adonai non indicavi eis»); o nosso texto, pelo hebraico, diz «pelo meu nome, Senhor, não me dei a conhecer a eles». A lição vale igualmente: o nome é dado a conhecer agora, na libertação.

## Quem não comenta, o que ficou fora e pistas

- Orígenes, Efrém, Cirilo, Teodoreto, Ruperto e os outros do `base/` ficam para os grupos de gregos e latinos.
- Lápide (OCR do `base/`, com notas marginais misturadas ao texto): vv. 2–3, o «sentido plano e genuíno» de «El Shaddai / Jeová» (Lápide, cap. 6, ver. 3, «Dico ergo, planus et genuinus hujus loci sensus est hic») e vv. 26–27, o elogio de Moisés e Aarão («Iste est ergo Aaron et Moyses… unus Moyses… et nos quid facimus? numerus sumus»): bons, mas o OCR não permite citar sem conferir a imagem (archive.org `commentariainscr01lapi`, pp. ~480–485). Pista para quem puder conferir.
- Belarmino, *De gratia* e *De matrimonio* (t. V): trata de Êx 6,20 (Amram casado com Jocabed, tia dele) só como argumento jurídico; não serve ao leitor.
- Êx 6,9 (o povo que não ouve por desânimo): nada achado em Lourenço, Antônio, Belarmino, Granada, Sales, Bossuet.
- Catecismo, Papas, Escrivá, Newman: nada citável de Êx 6. Liturgia: só pista (Ofício das Leituras: 6,2-13 na segunda-feira da 1ª semana da Quaresma; 6,29–7,25 na terça-feira).

## Como se procurou

**Como se procurou.** Primeiro o `BASE.md` e o `base/` de cada capítulo (só trazem pistas de modernos: Lápide e liturgia; Escrivá não cita Êx 6–10). Depois, por script, os textos inteiros em cache de Tomás (Corpus Thomisticum: Suma, comentário aos Romanos), Lourenço de Bríndisi (vols. III–VIII, X), Belarmino (12 tomos), Granada (13 tomos), Sales (7 tomos), Bossuet (*Œuvres oratoires* I–VII, *Élévations*), Antônio de Pádua (82 sermões), Bento XVI e Francisco (vatican.va, em cache) e o Catecismo (todo), por palavra (Pharao, Faraón, Pharaon, induravit, ranae, cinifes, digitus Dei, tenebrae palpabiles, Gessen, «Exod. VII–X»); e a web (WebSearch para Papas, Newman, Afonso; vatican.va). Scripts em `~/.cache/taioe-cont-ex6-10/modernos/` (`spec.py`, `trad.py`, `build.py`, `final.py`).

## OCR e conferência

**OCR e conferência.** Texto digital limpo (sem OCR): Corpus Thomisticum e vatican.va. **OCR do archive.org, não conferido na imagem:** Lourenço, Belarmino, Granada, Bossuet, Antônio de Pádua (texto do Corpus Corporum/DCO, digital, mas só no cache). Nos de OCR, as marcas de nota (`?5`, `**`) foram tiradas e as palavras estropiadas corrigidas à mão (campo `edicao` diz); cortes marcados com `[...]`. Papas: citação curta (`direitos: citação curta`).

## Autores novos

**Autores novos:** nenhum; todos os `autor_id` existem em `ferramentas/autores.json` (tomas-de-aquino, lourenco-de-brindisi, luis-de-granada, belarmino, bossuet, antonio-de-padua, bento-xvi, francisco).
