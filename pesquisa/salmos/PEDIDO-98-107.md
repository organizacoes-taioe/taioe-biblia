# Pesquisa: Salmos 98 a 107 (comentários dos Padres e dos santos)

Pedido comum aos pesquisadores dos Salmos 98 a 107 (numeração hebraica; Vulgata e LXX 97 a 106), feitos
juntos em 04/12/2026, no mesmo esquema dos Salmos 88 a 97 (`PEDIDO-88-97.md`, e por ele `PEDIDO-78-87.md`,
`PEDIDO-68-77.md`, `PEDIDO-58-67.md` e `PEDIDO-48-57.md`, que valem em tudo o que este não muda: leia
o 88-97 e o 48-57). Cada pesquisador recebe seus salmos e cobre **todos os grupos** (Padres latinos e
gregos, orientais, medievais, santos modernos, Magistério e liturgia). O texto de cada salmo está em
`conteudo/salmos/0NN.json` / `1NN.json` (a tradução ainda está sendo revista; leia o salmo inteiro antes
de pesquisar).

**Trechos**: os Salmos 98 a 104 têm um trecho só (`"trecho": "1"`). Os **Sl 105, 106 e 107** têm trechos
com subtítulo (campo `trechos` do JSON, com o versículo `de` em que cada um começa): o Sl 105 tem 5, o
106 tem 6, o 107 tem 6. Cada achado leva o `trecho` do versículo que comenta.

**Numeração**: o título conta como versículo 1 quando existe (Nova Vulgata = hebraico). A Vulgata e a
LXX, que os Padres leem, têm o número do salmo um a menos (Sl 100 hebr. = Sl 99 Vulgata, *Iubilate Deo*;
Sl 103 hebr. = 102, *Benedic, anima mea… et omnia*; Sl 104 hebr. = 103, *Benedic… Domine Deus meus
magnificatus es*; Sl 107 hebr. = 106). Atenção ao título: os Sl 98, 100, 101, 102 e 103 têm título no
hebraico; o 99, 104, 105, 106 e 107 não (a Vulgata e a LXX dão alguns). Os achados levam o salmo e os
versículos da Nova Vulgata (hebraicos): «Sl 104,30». `pesquisa/fontes/salmos.md` § 1.

**O que já está feito (ler antes)**: `pesquisa/salmos/<NNN>/BASE.md` e `base/` de cada salmo. Modelo de
entrega: `pesquisa/salmos/089/achados-geral.json` e `relatorio-geral.md`.

**Agostinho é o óbvio** e já está em `base/`: no máximo um quarto dos achados de cada salmo. O tempo vai
para o que não é óbvio: Cassiodoro; Hilário (*Tractatus*: cobre algum destes? conferir); citações em
sermões, cartas e tratados (Ambrósio, Jerônimo, *Tractatus in Psalmos*, Gregório Magno, Bernardo, Leão,
Cesário, Pedro Crisólogo, Máximo de Turim); os gregos (Atanásio, Teodoreto, Crisóstomo, Eusébio, Cirilo
de Alexandria, Basílio — o *Hexaemeron* para o Sl 104 —, Gregório de Nissa); os orientais (Efrém,
Afraates, Padres do deserto, hinografia bizantina: o Sl 104 abre as Vésperas bizantinas, o Sl 103 é a
1ª antífona típica da Divina Liturgia); medievais (Beda, Bruno, Pedro Lombardo, Tomás de Aquino);
**santos modernos e sermões** (Francisco de Sales, Teresa, João da Cruz, Afonso, Newman, Teresinha,
Josemaria Escrivá pelo índice `pesquisa/fontes/escriva.md`): pedir explicitamente, porque quem só lê o
`base/` traz quase só Padres; as catequeses de João Paulo II e Bento XVI sobre os salmos de Laudes e
Vésperas (2001–2006: o 100, o 101 e o 104 estão no ciclo; conferir os outros; com direito autoral:
citação curta); *Laudato si'* (Sl 104); o Catecismo; o Missal (a Sequência e o Aleluia de Pentecostes,
Sl 104,30) e a Liturgia das Horas.

Leituras conhecidas, para orientar (não para forçar): **Sl 98** (o cântico novo; a destra e o braço
santo que deram a vitória; «todos os confins da terra viram a salvação do nosso Deus», a Missa do dia de
Natal; os rios que batem palmas e os montes que exultam diante do Senhor que vem julgar). **Sl 99** (o
Senhor reina, sentado sobre os querubins; «ele é santo» três vezes, o Trisságio; «prostrai-vos diante do
escabelo dos seus pés» — Ambrósio e Agostinho leem a carne de Cristo adorada, só se o nosso verso disser
escabelo; Moisés, Aarão e Samuel, os que invocavam o seu nome; a coluna de nuvem; o Deus que perdoa e
castiga). **Sl 100** («servi ao Senhor com alegria»; «ele nos fez, e somos dele, o seu povo e o rebanho
do seu pasto»; «entrai pelas suas portas dando graças»; um dos invitatórios da Liturgia das Horas).
**Sl 101** (o espelho do rei: «cantarei a misericórdia e a justiça»; andar com coração íntegro dentro da
própria casa; não pôr diante dos olhos coisa vil; «de manhã farei calar todos os ímpios»; o governo e o
exame de quem manda). **Sl 102** (o quinto dos salmos penitenciais; «oração do aflito»; os dias que se
desfazem como fumaça; as aves do deserto e das ruínas, o pássaro solitário no telhado — os Padres leem
Cristo, só se o comentário servir ao nosso verso; o pão com cinza, a bebida com lágrimas; «tu
permaneces»; Hb 1,10-12, os céus que envelhecem como veste; «um povo que será criado louvará o
Senhor»). **Sl 103** («bendize, ó minha alma, o Senhor, e não esqueças nenhum dos seus benefícios»;
o perdão e a cura; «a tua juventude se renova como a da águia»; «como um pai tem compaixão dos filhos»;
«ele sabe de que somos feitos, lembra-se de que somos pó»; os dias do homem como a erva; os anjos que
cumprem a sua palavra). **Sl 104** (a criação; vestido de luz como de um manto; os céus como tenda; os
anjos como ventos e chamas, que Hb 1,7 aplica; o vinho que alegra o coração, o pão que fortalece; o
Leviatã que fizeste para brincar no mar; «envias o teu Espírito e são criados, e renovas a face da
terra», Pentecostes; o trabalho do homem até a tarde; as Vésperas). **Sl 105** (a história lembrada para
louvar; a aliança jurada a Abraão, Isaac e Jacó; os patriarcas peregrinos, «não toqueis nos meus
ungidos»; José vendido, preso com ferros e exaltado; as pragas; a nuvem, o fogo, as codornizes, o pão do
céu, a rocha que verteu água). **Sl 106** (a confissão dos pecados do povo, «pecamos como os nossos
pais»; a passagem do mar; a cobiça no deserto e o castigo; o bezerro no Horeb, «trocaram a sua glória
pela imagem de um boi», Rm 1,23; Moisés de pé na brecha, a intercessão; Fineias; os filhos sacrificados
aos ídolos; «reúne-nos de entre as nações»; a doxologia que fecha o quarto livro dos Salmos). **Sl 107**
(«dai graças ao Senhor, porque ele é bom»; os quatro resgatados — os que erravam no deserto, os presos
nas trevas, os doentes pelo pecado, os navegantes na tempestade —, cada um com o refrão; «enviou a sua
palavra e os curou», o Verbo; a tempestade acalmada e Mc 4; «ele muda os rios em deserto»; o fim
sapiencial, «quem é sábio observe estas coisas»).

**Meta** («poucos e diferentes»): os **Sl 98, 99, 100 e 101**, curtos, de 12 a 20 achados cada; os
**Sl 102, 103 e 104**, de 25 a 35; os **Sl 105, 106 e 107**, de 35 a 50, espalhados pelos trechos (ao
menos 5 por trecho). Espalhados pelos versículos, de autores diversos, cada um dizendo algo que os
outros não dizem. Sem cota de orientais ou ocidentais: o melhor. Prefira o que ilumina o versículo e a
vida cristã, sozinho, fora da obra; o excerto começa pela frase que situa o leitor (a palavra do salmo
que o Padre comenta). Evitar a alegoria solta, palavra por palavra ou número por número, e o excerto que
comenta palavra da Vulgata ou da LXX ausente do nosso texto (ler o nosso versículo antes). Excerto com
sentido completo, de 2 a 8 frases. Nas falas dos Padres ao público, «vós» (nunca «vocês»).

Nomes: os do nosso texto (Moisés, Aarão, Samuel, Abraão, Isaac, Jacó, José, Cam, Faraó, Horeb, Datã,
Abiram, Fineias, Meriba, Sião, Canaã). Autor que a base chama «Autor anônimo antigo (pseudo-Jerônimo)»:
gravar «Autor antigo (pseudo-Jerônimo)», como em `ferramentas/autores.json`. A citação bíblica dentro do
comentário segue o texto que o Padre leu. **Mesóclise nunca**, nem em citação de tradução portuguesa (o
Catecismo em português europeu traz mesóclise: refazer).

**Proibido no site** e **direitos**: como no `PEDIDO-48-57.md`. O `conferir` recusa excerto repetido de
outro capítulo, mesmo com outro corte: não entregar de novo o que já está em
`pesquisa/salmos/0*/achados-*.json` ou em `conteudo/*/*.json` (procure o autor e a obra com `command grep`
antes de gravar) nem nos achados dos outros pesquisadores deste lote. Excertos de Hb 1 sobre os Sl 102 e
104 e de Mc 4 sobre o Sl 107 só se comentarem o versículo do salmo.

## Formato da entrega

Igual ao do `PEDIDO-48-57.md`: `pesquisa/salmos/<NNN>/achados-geral.json` (gravado desde o primeiro
achado e a cada poucos achados), `relatorio-geral.md` (gravado **por último**: é o sinal de que o salmo
terminou; depois dele, não mexer mais no `achados`) e `textos/`. Ids de achado em minúsculas, sem acento,
até 60 caracteres. Pistas para outros salmos vão no fim do relatório, numa seção «Para outros salmos».
