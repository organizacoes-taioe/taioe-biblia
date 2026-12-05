# Êx 8: relatório do grupo modernos

Meta do pedido: 8 a 12 achados. Entregues: **9**.

## O que entrou (9)

- `lourenco-quaresmal-magos-sem-mosquitos-digitus-dei` (São Lourenço de Bríndisi, trecho 2, vv. 3, 14, 15, rel. 3): Os magos imitam as primeiras pragas, mas não conseguem produzir os mosquitos; então confessam ao faraó: «Isto é o dedo de Deus».
- `granada-simbolo-ii-26-ranas-moscas-e-mosquitos-contra-farao` (Frei Luís de Granada, trecho 2, vv. 12, 13, 14, rel. 3): Deus triunfa dos soberbos com coisas fracas: foi com rãs, moscas e mosquitos que fez guerra ao faraó.
- `belarmino-concio-5-os-magos-nem-moscas-sem-licenca-de-deus` (São Roberto Belarmino, trecho 2, vv. 14, 15, rel. 3): Os magos do faraó só fazem prodígios enquanto Deus o permite; quando ele cessa de permitir, não conseguem produzir nem as menores moscas.
- `belarmino-salmos-23-o-farao-e-o-senhor-dos-exercitos` (São Roberto Belarmino, trecho 2, vv. 12, 13, 14, 16, 17, rel. 2): Contra o faraó, Deus combateu com os menores animais e com as coisas inanimadas: todas as criaturas servem como soldados ao seu Criador.
- `lourenco-cinzas-sacrificai-aqui-na-terra-do-egito` (São Lourenço de Bríndisi, trecho 3, vv. 21, 22, 23, 24, rel. 3): O faraó quer que se sirva a Deus sem sair do Egito; Satanás deixa fazer boas obras, desde que não se saia do seu reino.
- `tomas-st-i-ii-q102-a3-abominacao-dos-egipcios` (São Tomás de Aquino, trecho 3, vv. 22, 26, rel. 3): Os animais que Israel sacrificava eram os que os egípcios veneravam ou evitavam matar: por isso Moisés diz que sacrificar no Egito seria abominação para eles.
- `belarmino-graca-e-livre-arbitrio-ii-farao-abusa-da-pausa` (São Roberto Belarmino, trecho 1, vv. 11, 15, rel. 3): O faraó abusa da paciência de Deus: no alívio, endurece o coração; e o juízo de Deus consiste em não o mover pela graça.
- `bossuet-elevacoes-ix-3-moises-mediador-reza-pelo-farao` (Jacques-Bénigne Bossuet, trecho 1, vv. 4, 8, 24, rel. 2): Moisés, «deus» do faraó, é também o mediador: pela sua oração, as pragas cessam.
- `bento-xvi-audiencia-2011-06-01-moises-reza-pelo-farao` (Bento XVI, trecho 1, vv. 4, 8, 24, rel. 2): Moisés rezou pelo faraó enquanto Deus, com as pragas, tentava converter o coração dos egípcios.

Notas:
- `belarmino-concio-5-os-magos-nem-moscas-sem-licenca-de-deus`: Belarmino diz «moscas» onde o nosso texto diz «mosquitos» (Êx 8,12-14); o sentido é o mesmo.

## Quem não comenta, o que ficou fora e pistas

- Antônio de Pádua, sermões 19 (as rãs, que ele só descreve como bichos da luxúria, sem falar da praga) e 47 (os magos de Faraó falham «no terceiro sinal»: só alegoria de ocasião): ficaram fora.
- Granada, *Libro de la oración* II (vol. II): vários lugares com «el dedo de Dios está aquí» ditos pelos magos, mas aplicados à eloquência do pregador (pistas, sem comentário do versículo). Granada, *Vida do P. Ávila* (t. XIV, p. 226): idem.
- Catecismo 700 (o «dedo de Deus»): cita Êx 31,18 e Lc 11,20, não Êx 8,15; não entrou. Bossuet VI, 309 (Digitus Dei): não localizado no OCR.
- Lourenço, vol. V, parte II, pp. 100–101 (Dom. 3ª da Quaresma, Lc 11,14-28): entrou duas vezes (Êx 7 e Êx 8), em trechos diferentes do mesmo parágrafo.
- «Amanhã» (v. 6): nada de Faraó achado em Granada, Sales, Afonso, Belarmino; Lourenço e Antônio só têm o «cras» de passagem. Gessen (vv. 18–19): só Lourenço, vol. III, p. 140 (entrou em Êx 10).

## Como se procurou

**Como se procurou.** Primeiro o `BASE.md` e o `base/` de cada capítulo (só trazem pistas de modernos: Lápide e liturgia; Escrivá não cita Êx 6–10). Depois, por script, os textos inteiros em cache de Tomás (Corpus Thomisticum: Suma, comentário aos Romanos), Lourenço de Bríndisi (vols. III–VIII, X), Belarmino (12 tomos), Granada (13 tomos), Sales (7 tomos), Bossuet (*Œuvres oratoires* I–VII, *Élévations*), Antônio de Pádua (82 sermões), Bento XVI e Francisco (vatican.va, em cache) e o Catecismo (todo), por palavra (Pharao, Faraón, Pharaon, induravit, ranae, cinifes, digitus Dei, tenebrae palpabiles, Gessen, «Exod. VII–X»); e a web (WebSearch para Papas, Newman, Afonso; vatican.va). Scripts em `~/.cache/taioe-cont-ex6-10/modernos/` (`spec.py`, `trad.py`, `build.py`, `final.py`).

## OCR e conferência

**OCR e conferência.** Texto digital limpo (sem OCR): Corpus Thomisticum e vatican.va. **OCR do archive.org, não conferido na imagem:** Lourenço, Belarmino, Granada, Bossuet, Antônio de Pádua (texto do Corpus Corporum/DCO, digital, mas só no cache). Nos de OCR, as marcas de nota (`?5`, `**`) foram tiradas e as palavras estropiadas corrigidas à mão (campo `edicao` diz); cortes marcados com `[...]`. Papas: citação curta (`direitos: citação curta`).

## Autores novos

**Autores novos:** nenhum; todos os `autor_id` existem em `ferramentas/autores.json` (tomas-de-aquino, lourenco-de-brindisi, luis-de-granada, belarmino, bossuet, antonio-de-padua, bento-xvi, francisco).
