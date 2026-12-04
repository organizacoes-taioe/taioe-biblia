# Pesquisa: Salmos 78 a 87 (comentários dos Padres e dos santos)

Pedido comum aos pesquisadores dos Salmos 78 a 87 (numeração hebraica; Vulgata e LXX 77 a 86), feitos
juntos em 04/12/2026, no mesmo esquema dos Salmos 68 a 77 (`PEDIDO-68-77.md`, `PEDIDO-58-67.md` e
`PEDIDO-48-57.md`, que valem em tudo o que este não muda: leia os três). Cada pesquisador recebe seus
salmos e cobre **todos os grupos** (Padres latinos e gregos, orientais, medievais, santos modernos,
Magistério e liturgia). O texto de cada salmo está em `conteudo/salmos/0NN.json` (a tradução ainda está
sendo revista; leia o salmo inteiro antes de pesquisar).

**Trechos**: os Salmos 79 a 87 têm um trecho só (`"trecho": "1"`). O **Sl 78** tem oito trechos com
subtítulo (campo `trechos` do JSON): 1 (vv. 1–8), 2 (9–16), 3 (17–31), 4 (32–39), 5 (40–51), 6 (52–55),
7 (56–64), 8 (65–72); cada achado leva o `trecho` do versículo que comenta.

**Numeração**: o título conta como versículo 1 quando existe (Nova Vulgata = hebraico). A Vulgata e a
LXX, que os Padres leem, têm o número do salmo um a menos (Sl 78 hebr. = Sl 77 Vulgata, *Attendite,
popule meus*; Sl 84 hebr. = Sl 83, *Quam dilecta*; Sl 87 hebr. = Sl 86, *Fundamenta eius*). Os achados
levam o salmo e os versículos da Nova Vulgata (hebraicos): «Sl 84,11». `pesquisa/fontes/salmos.md` § 1.

**O que já está feito (ler antes)**: `pesquisa/salmos/0NN/BASE.md` e `base/` de cada salmo. Modelo de
entrega: `pesquisa/salmos/073/achados-geral.json` e `relatorio-geral.md`.

**Agostinho é o óbvio** e já está em `base/`: no máximo um quarto dos achados de cada salmo. O tempo vai
para o que não é óbvio: Cassiodoro; Hilário (*Tractatus*, se cobrir algum destes); citações em sermões,
cartas e tratados (Ambrósio, Jerônimo, *Tractatus in Psalmos*, Gregório Magno, Bernardo, Leão, Cesário,
Pedro Crisólogo, Máximo de Turim); os gregos (Atanásio, Teodoreto, Crisóstomo, Eusébio, Cirilo de
Alexandria, Basílio, Gregório de Nissa); os orientais (Efrém, Afraates, Padres do deserto, hinografia
bizantina); medievais (Beda, Bruno, Pedro Lombardo, Tomás de Aquino); santos modernos (Francisco de Sales,
Teresa, João da Cruz, Afonso, Newman, Teresinha, Josemaria Escrivá pelo índice `pesquisa/fontes/escriva.md`);
as catequeses de João Paulo II e Bento XVI sobre os salmos de Laudes e Vésperas (2001–2006: Sl 80, 84, 85,
86 e 87 estão no ciclo; com direito autoral: citação curta); o Catecismo; o Missal e a Liturgia das Horas.

Leituras conhecidas, para orientar (não para forçar): **Sl 78** («abrirei a minha boca em parábolas», que
Mt 13,35 aplica a Jesus; o ensino que passa de pais a filhos; a nuvem e o fogo; a água da rocha, que Paulo
lê de Cristo, 1Cor 10,4; o maná, «o trigo do céu», «o pão dos fortes», que a liturgia e o Jo 6 leem da
Eucaristia — o *panem angelorum* da Vulgata é palavra ausente do nosso texto: só se o Padre falar também do
pão do céu; «lembrou-se de que eram carne, um sopro que passa»; «quando os matava, buscavam-no», a
conversão fingida; Silo abandonada; «o Senhor despertou como quem dormia»; Davi tirado de trás das
ovelhas, o pastor). **Sl 79** (Jerusalém em ruínas, os mártires sem sepultura, que a liturgia dos Santos
Inocentes e dos mártires canta; «não lembres as culpas dos antepassados»; «por amor do teu nome»; «onde
está o seu Deus?»; «o gemido dos cativos»). **Sl 80** (o Pastor de Israel sentado sobre os querubins, o
Advento; «faze brilhar o teu rosto»; a videira trazida do Egito, Is 5 e Jo 15; o javali que a devasta; «o
filho do homem que fortaleceste para ti»). **Sl 81** (a festa e a trombeta; «livrei os seus ombros do
peso»; «abre bem a tua boca, e eu a encherei»; «entreguei-os à dureza do seu coração»; «a flor do trigo e
o mel da rocha», a antífona de Corpus Christi). **Sl 82** (Deus que julga os juízes; «fazei justiça ao fraco
e ao órfão»; «eu disse: sois deuses», que Jesus cita em Jo 10,34, e que os Padres leem da divinização;
«morrereis como homens»). **Sl 83** («ó Deus, não fiques em silêncio»; a coalizão dos povos; Gedeão, Sísara
e Débora; «como palha diante do vento»; «cobre-lhes o rosto de vergonha, para que busquem o teu nome», a
imprecação que pede a conversão). **Sl 84** («como são amáveis as tuas moradas»; o pardal e a andorinha nos
altares; «o vale árido» que se torna fonte, a peregrinação; «caminham de força em força»; «um dia nos teus
átrios vale mais do que mil»; «à soleira da casa do meu Deus»; «o Senhor é sol e escudo»). **Sl 85** (o
Advento; «mostra-nos, Senhor, a tua misericórdia»; «vou ouvir o que diz o Senhor»; «a misericórdia e a
verdade se encontraram, a justiça e a paz se beijaram», as quatro filhas de Deus de Bernardo; «a verdade
brotará da terra», a Encarnação e o nascimento de Maria). **Sl 86** («sou pobre e necessitado»; «a ti
elevo a minha alma»; «todas as nações virão»; «une o meu coração», a pureza de coração e a unidade
interior; «o filho da tua serva», que os Padres leem de Cristo e de Maria). **Sl 87** (Sião, mãe dos povos;
«coisas gloriosas se dizem de ti, cidade de Deus», de onde Agostinho tira a *Cidade de Deus* e a liturgia
aplica a Maria; «este nasceu ali», o novo nascimento e a Igreja; «todas as minhas fontes estão em ti»).

**Meta** («poucos e diferentes»): por salmo, **de 20 a 30 achados bons e variados**; o **Sl 78**, de 45 a
60, espalhados pelos oito trechos (ao menos 4 por trecho); os Sl 82 e 87, curtos, de 12 a 20. Espalhados
pelos versículos, de autores diversos, cada um dizendo algo que os outros não dizem. Sem cota de orientais
ou ocidentais: o melhor. Prefira o que ilumina o versículo e a vida cristã, sozinho, fora da obra; o
excerto começa pela frase que situa o leitor (a palavra do salmo que o Padre comenta). Evitar a alegoria
solta, palavra por palavra ou número por número, e o excerto que comenta palavra da Vulgata ou da LXX
ausente do nosso texto (ler o nosso versículo antes). Excerto com sentido completo, de 2 a 8 frases. Nas
falas dos Padres ao público, «vós» (nunca «vocês»). Nas imprecações (Sl 79, 83), o que os Padres dizem de
como o cristão reza esses versos é bem-vindo.

Nomes: os do nosso texto (Asaf, Efraim, Tânis, Jacó, Israel, Cam, Silo, José, Judá, Sião, Davi, Benjamim,
Manassés, Meribá, Edom, Moab, Amon, Amalec, Gebal, a Filisteia, Tiro, Lot, Madiã, Sísara, Jabin, Quison,
En-Dor, Oreb, Zeeb, Zebá, Salmana, Coré, Raab, Babilônia, a Etiópia). A citação bíblica dentro do
comentário segue o texto que o Padre leu. **Mesóclise nunca**, nem em citação de tradução portuguesa (o
Catecismo em português europeu traz «devorar-me-á»: refazer).

**Proibido no site** e **direitos**: como no `PEDIDO-48-57.md`. O `conferir` recusa excerto repetido de
outro capítulo, mesmo com outro corte: não entregar de novo o que já está em
`pesquisa/salmos/0*/achados-*.json` (procure o autor e a obra com `command grep` antes de gravar) nem nos
achados dos outros pesquisadores deste lote.

## Formato da entrega

Igual ao do `PEDIDO-48-57.md`: `pesquisa/salmos/0NN/achados-geral.json` (gravado desde o primeiro achado
e a cada poucos achados), `relatorio-geral.md` (gravado **por último**: é o sinal de que o salmo
terminou; depois dele, não mexer mais no `achados`) e `textos/`. Ids de achado em minúsculas, sem acento,
até 60 caracteres. Pistas para outros salmos vão no fim do relatório, numa seção «Para outros salmos».
