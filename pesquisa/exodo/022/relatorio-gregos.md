# Relatório do grupo gregos: Êxodo 22

Achados: **5** (cota do pedido: 7 a 10). Arquivo: `pesquisa/exodo/022/achados-gregos.json`.

**Abaixo da cota**: o corpus grego disponível (Crisóstomo, Basílio, Gregórios, Cirilo, Clemente, Atanásio, Damasceno etc.) quase não cita Êx 22; o que aparecia era alegoria sem ajuda ao versículo.

## O que entrou
- `cirilo-adoracao-8-estrangeiro-viuva-manto-misericordioso`: São Cirilo de Alexandria, Sobre a adoração e o culto em espírito e verdade (De adoratione et cultu in spiritu et veritate), livro VIII, Livro VIII, a propósito de Êx 22,20-26 (trecho 2; relevância 3): Cirilo mostra que a Lei já ensinava o amor mútuo: Deus ouve o clamor do estrangeiro, da viúva, do órfão e do pobre que perdeu o manto, porque é misericordioso por natureza.
- `basilio-misericordia-e-juizo-o-penhor-do-pobre`: São Basílio Magno, Homilia sobre a misericórdia e o juízo (Homilia de misericordia et judicio), Homilia sobre a misericórdia e o juízo, a propósito de Êx 22,25-26 (trecho 2; relevância 2): Basílio lembra que quem retém o penhor do pobre está condenado diante de Deus, que ouve o clamor do pobre; se a Lei já exigia isso, quanto mais os que vivem em Cristo.
- `crisostomo-atos-48-nao-falaras-mal-do-chefe-do-povo`: São João Crisóstomo, Homilias sobre os Atos dos Apóstolos (In Acta apostolorum), homilia 48, Homilia 48 sobre At 23,5, a propósito de Êx 22,27 (trecho 2; relevância 3): Crisóstomo explica por que Paulo, ao saber que o homem que mandou bater nele era o sumo sacerdote, cita Êx 22,27: mesmo ultrajado, ninguém fala mal do chefe do povo.
- `cirilo-glaphyra-primogenito-e-homens-santos`: São Cirilo de Alexandria, Comentários elegantes sobre o Êxodo (Glaphyra in Exodum), sobre os primogênitos, Glaphyra no Êxodo, sobre os primogênitos (Êx 22,28-30) (trecho 2; relevância 3): Cirilo vê no primogênito que pertence a Deus a imagem dos resgatados pelo sangue de Cristo, que já não vivem para si mesmos e por isso devem levar uma vida santa.
- `teodoreto-ex-52-a-carne-despedacada-e-o-amor-aos-inimigos`: Teodoreto de Ciro, Questões sobre o Octateuco (Quaestiones in Octateuchum), Êxodo, pergunta 52, Êxodo, pergunta 52 (Êx 22,30; 23,4-5) (trecho 2; relevância 2): Teodoreto vê na proibição da carne de animal despedaçado um convite a uma vida menos selvagem, que a própria Lei prolonga ao mandar ajudar o animal do inimigo: o legislador é o mesmo nos dois Testamentos.

## Como se procurou
- Partiu do `BASE.md` e do `base/` do capítulo (Teodoreto, Orígenes grego, Cirilo, Nissa, Procópio, Efrém).
- Busca sem acentos, por frases da LXX do capítulo, no corpus grego já convertido de `PRINC/pesquisa/cache/genesis/gregos/corpus4` (911 textos: Crisóstomo 445, Gregórios 140, Atanásio 115, Cirilo 70, Basílio 65, Clemente, Máximo, Ireneu etc.) e nas pastas `txt` de Gênesis, Josué, Êxodo e Números. Depois, leitura do contexto de cada ocorrência.
- Cada trecho foi extraído por script do texto digital (khazarzar, espelho da «Ψηφιακή Πατρολογία»), sem retocar letras; só juntei palavras partidas no fim da linha, tirei números de página, rodapés do Egeu e marcas de coluna. A URL de cada `fonte_url` respondeu 200.
- Não usei a web além dessas conferências: o corpus local já cobria os autores do grupo. Não lancei subagentes.

## Quem não comenta / fora e por quê
- Basílio, *Hom. in Ps. 14* (contra os usurários) e Gregório de Nissa, *Contra usurarios*: conferidos, não citam Êx 22.
- Crisóstomo (*De eleemosyna* e outras homilias) e Gregório Nazianzeno, *Or.* 14: não achei a citação de Êx 22 nos textos gregos do corpus.
- Teodoreto, *Quaest.* LI («θεοὺς οὐ κακολογήσεις», os juízes chamados deuses): fora, porque o nosso texto diz «Deus» em 22,27.
- Cirilo, *De adoratione* VII (θηριάλωτον, 22,30) e *Collectio dictorum*: alegorias sem ajuda ao versículo; Procópio e Efrém: OCR ruim.
- Dionísio bar Salibi (nº 229): fora da comunhão, só pista.

## Cuidados
- As colunas da PG marcadas «(coluna não conferida)» vêm da leitura do número de coluna do PDF ou de estimativa; conferir antes de publicar.
- Teodoreto, Nissa, Basílio (*Ep.* 188), Orígenes (*Contra Celso*) e Damasceno seguem edições modernas: `direitos` = «citação curta», com 3 a 5 frases.
- Traduções feitas por mim do grego: sem mesóclise e com «vós» nas falas ao público; revisão final do principal.

## Autores novos
- Nenhum: todos os `autor_id` já existiam (crisostomo, basilio, cirilo, teodoreto, origenes, nissa, justino, eusebio, clemente-alexandria, epifanio, damasceno).

## Pistas para outros capítulos do Êxodo (`proximos.md`)
- Cirilo, *De adoratione* VIII (PG 68, 564–565) também traz Dt 24,14-15 e 24,19-21 (o salário do pobre, a rebusca da colheita): vale para Dt.
- Cirilo, *De adoratione* VIII, no mesmo lugar, cita Êx 22,20-26 inteiro; o achado pega só o comentário.
