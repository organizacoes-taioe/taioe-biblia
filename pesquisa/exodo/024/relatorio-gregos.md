# Relatório do grupo gregos: Êxodo 24

Achados: **8** (cota do pedido: 12 a 16). Arquivo: `pesquisa/exodo/024/achados-gregos.json`.

**Abaixo da cota**: o corpus grego disponível (Crisóstomo, Basílio, Gregórios, Cirilo, Clemente, Atanásio, Damasceno etc.) quase não cita Êx 24; o que aparecia era alegoria sem ajuda ao versículo.

Crisóstomo e Cirilo têm 3 de 8 achados (passam de 1/3 por pouco): o corpus grego sobre Êx 24 é quase só deles. Podar à vontade.

## O que entrou
- `crisostomo-hebreus-16-sangue-da-alianca-e-de-cristo`: São João Crisóstomo, Homilias sobre a Carta aos Hebreus (In epistulam ad Hebraeos), homilia 16, Homilia 16 sobre Hb 9,18-20, a propósito de Êx 24,6-8 (trecho 1; relevância 3): Crisóstomo explica a aspersão do livro e do povo com o sangue: era figura do sangue de Cristo, que, em vez de lavar só por fora, penetra na alma e a purifica.
- `crisostomo-mt-82-o-sangue-da-nova-alianca`: São João Crisóstomo, Homilias sobre o Evangelho de Mateus (In Matthaeum), homilia 82, Homilia 82 sobre Mt 26,28, a propósito de Êx 24,8 (trecho 1; relevância 3): Crisóstomo ensina que, ao dizer «sangue da nova aliança», Cristo evoca a aliança do Sinai, inaugurada com sangue de animais, e anuncia a sua morte.
- `eusebio-demonstracao-5-18-viram-o-deus-de-israel`: Eusébio de Cesareia, Demonstração evangélica (Demonstratio evangelica), livro V, Livro V, 18, 2–3, a propósito de Êx 24,9-11 (trecho 2; relevância 3): Eusébio explica como Moisés e os anciãos «viram o Deus de Israel» sem contradizer «ninguém jamais viu a Deus»: o que se via era o Verbo de Deus, aparecido aos patriarcas.
- `nissa-vida-de-moises-1-58-quarenta-dias-na-treva`: São Gregório de Nissa, Vida de Moisés (De vita Moysis), livro I, 58, Vida de Moisés I, 58, a propósito de Êx 24,18 (trecho 3; relevância 2): Gregório de Nissa vê nos quarenta dias e noites de Moisés na treva uma participação na vida eterna, fora da própria natureza: ele não precisou de alimento.
- `cirilo-glaphyra-ex-24-o-livro-e-o-sangue-santificam`: São Cirilo de Alexandria, Comentários elegantes sobre o Êxodo (Glaphyra in Exodum), livro III, Glaphyra no Êxodo, livro III, sobre Êx 24,6-8 (trecho 1; relevância 2): Cirilo observa que até o livro da Lei foi aspergido com sangue: a Lei, por si só, lava pouco os pecados, e quem os apaga é a graça dos mistérios de Cristo.
- `cirilo-adoracao-11-o-pavimento-de-safira-e-o-ceu`: São Cirilo de Alexandria, Sobre a adoração e o culto em espírito e verdade (De adoratione et cultu in spiritu et veritate), livro XI, Livro XI, a propósito de Êx 24,10 (trecho 2; relevância 3): Cirilo explica o pavimento de safira «como o firmamento do céu»: aos israelitas, habituados no Egito a adorar o céu, Deus se mostra de pé sobre ele, como seu criador.
- `crisostomo-1cor-27-o-calice-da-nova-alianca`: São João Crisóstomo, Homilias sobre a Primeira Carta aos Coríntios (In epistulam i ad Corinthios), homilia 27, Homilia 27 sobre 1Cor 11,25, a propósito de Êx 24,8 (trecho 1; relevância 3): Crisóstomo explica que Cristo, ao dizer «este cálice é a nova aliança», evoca o cálice da antiga aliança, com o sangue dos animais, para que ninguém estranhe que agora ofereça o seu próprio sangue.
- `cirilo-glaphyra-ex-24-sobem-moises-e-aarao-com-cristo`: São Cirilo de Alexandria, Comentários elegantes sobre o Êxodo (Glaphyra in Exodum), livro III, Glaphyra no Êxodo, livro III, sobre Êx 24,1-2 (trecho 1; relevância 2): Cirilo lê o convite a Moisés, Aarão e os anciãos para subirem ao monte, enquanto só Moisés se aproxima, como figura de Cristo, que se fez próximo de nós, distante, para que nos aproximemos do Pai.

## Como se procurou
- Partiu do `BASE.md` e do `base/` do capítulo (Teodoreto, Orígenes grego, Cirilo, Nissa, Procópio, Efrém).
- Busca sem acentos, por frases da LXX do capítulo, no corpus grego já convertido de `PRINC/pesquisa/cache/genesis/gregos/corpus4` (911 textos: Crisóstomo 445, Gregórios 140, Atanásio 115, Cirilo 70, Basílio 65, Clemente, Máximo, Ireneu etc.) e nas pastas `txt` de Gênesis, Josué, Êxodo e Números. Depois, leitura do contexto de cada ocorrência.
- Cada trecho foi extraído por script do texto digital (khazarzar, espelho da «Ψηφιακή Πατρολογία»), sem retocar letras; só juntei palavras partidas no fim da linha, tirei números de página, rodapés do Egeu e marcas de coluna. A URL de cada `fonte_url` respondeu 200.
- Não usei a web além dessas conferências: o corpus local já cobria os autores do grupo. Não lancei subagentes.

## Quem não comenta / fora e por quê
- Teodoreto não tem pergunta sobre Êx 24; Orígenes grego (Selecta, Adnotationes) não cobre o capítulo.
- Crisóstomo, *In Col.* 5 cita «faremos tudo o que o Senhor disse» (24,3.7) só de passagem, como resposta vazia do povo; Cirilo, *Hom. pasc.* (PG 77, 441): o altar «ao pé» do monte; ficam de reserva.
- Procópio e Efrém: OCR ruim; Dionísio bar Salibi: fora da comunhão, só pista; Afraates, *Dem.* 20: siríaco sem tradução.
- O corpus grego não trouxe Basílio, Gregório Nazianzeno, Atanásio nem Cirilo de Jerusalém sobre Êx 24.

## Cuidados
- As colunas da PG marcadas «(coluna não conferida)» vêm da leitura do número de coluna do PDF ou de estimativa; conferir antes de publicar.
- Teodoreto, Nissa, Basílio (*Ep.* 188), Orígenes (*Contra Celso*) e Damasceno seguem edições modernas: `direitos` = «citação curta», com 3 a 5 frases.
- Traduções feitas por mim do grego: sem mesóclise e com «vós» nas falas ao público; revisão final do principal.

## Autores novos
- Nenhum: todos os `autor_id` já existiam (crisostomo, basilio, cirilo, teodoreto, origenes, nissa, justino, eusebio, clemente-alexandria, epifanio, damasceno).

## Pistas para outros capítulos do Êxodo (`proximos.md`)
- Cirilo, *Glaphyra* III (PG 69, 512–524), em reserva: o altar e as doze pedras = a Igreja (PG 69, 520), Moisés e Josué sobem ao monte (PG 69, 524, Êx 24,12-13), os novilhos = Cristo (PG 69, 520–521).
- Gregório de Nissa, *Vida de Moisés* I, 58 e 60 (os quarenta dias sem alimento, 24,18 e 34,28): ver Êx 34.
- Eusébio, *Dem. ev.* V, 18 (viram o Deus de Israel): serve também para Êx 33,11.
