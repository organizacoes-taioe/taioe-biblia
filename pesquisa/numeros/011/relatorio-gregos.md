# Números 11: relatório da pesquisa nos Padres gregos

Pesquisa de 2026-11-30. Resultado: **18 achados** em `achados-gregos.json` (trecho 1: 2; trecho 2: 3; trecho 3: 2; trecho 4: 4; trecho 5: 5; trecho 6: 2;
relevância 3: 11, relevância 2: 7). Autores: Teodoreto 6, Cirilo de Alexandria 5, Crisóstomo 3, Cirilo de Jerusalém 2, Nissa 1, Atanásio 1.
Nenhum autor novo: todos já estão em `ferramentas/autores.json` (ids: `teodoreto`, `cirilo`, `crisostomo`, `cirilo-jerusalem`, `nissa`, `atanasio`).
Direitos: Teodoreto (texto digital que segue a ed. de 1979), Nissa (ed. Musurillo, 1964) e Cirilo, *In Lucam* (ed. Reuss, 1984) marcados «citação curta» e com 2 a 4 frases; o resto, domínio público (PG, ed. Pusey).

## O que entrou (uma linha cada)

- **Trecho 1 (vv. 1–3)**
  - Cirilo, *De adoratione* V (PG 68, 384): o povo sai do monte guiado pela arca e pela nuvem, com Moisés a interceder, e murmura contra o pão do céu; por isso o fogo (2).
  - Teodoreto, *Quaest. in Num.* 18 (castigo): o castigo logo no começo da Lei corrige os demais, mas vem com bondade; Moisés pede e o Senhor perdoa (2).
- **Trecho 2 (vv. 4–9)**
  - Cirilo, *De adoratione* V (PG 68, 389–392): o que afligia o Redentor era Israel tomar a escravidão por nada, por carnes e verduras; a nós, os prazeres persuadem a achar suportável a servidão do pecado (3).
  - Crisóstomo, *De paenitentia* 8 (PG 49, 338): comiam o maná e procuravam as cebolas do Egito: o poder do hábito; não desanimar nas recaídas (2).
  - Cirilo, *In Joannem* IV (Jo 6,60): os que, com o maná, achavam a alma «ressecada», são o espelho dos que rejeitam o pão verdadeiro: «duro é este discurso» (3).
- **Trecho 3 (vv. 10–15)**
  - Crisóstomo, *Ad Stagirium* II (PG 47, 476–477): Moisés, vencido pelo desânimo, como os pais que se impacientam com os filhos; o mesmo que se oferecera a ser riscado do livro (3).
  - Teodoreto, *Quaest. in Num.* 18 (povo-criança): a imagem do lactente mostra a imperfeição do povo; Deus ensina a Moisés que governa por graça divina (3).
- **Trecho 4 (vv. 16–23)**
  - Teodoreto, *Quaest. in Num.* 18 (lâmpada): o espírito repartido não diminui, como a mecha que acende outras; batismo e ordenação (3).
  - Teodoreto, *Quaest. in Num.* 19: por que o profeta duvidou: era também homem; a mão do Senhor não encurtou (2).
  - Cirilo de Jerusalém, *Catequese* 16, 25: o Espírito não se dividiu; repartiu-se a graça segundo os vasos (3).
  - Cirilo, *Glaphyra* (sobre o maná): Deus dá a codorniz sem aprovar o desejo, para provar que nada lhe é impossível (3).
- **Trecho 5 (vv. 24–30)**
  - Teodoreto, *Quaest. in Num.* 20: os setenta profetizaram uma só vez porque foram postos para governar; o profetizar foi o sinal (2).
  - Cirilo de Jerusalém, *Catequese* 16, 26: Eldad e Medad; a graça é celeste; o «oxalá» de Moisés anuncia o Pentecostes (3).
  - Teodoreto, *Quaest. in Num.* 21: Eldad e Medad e Cornélio: Deus conhece os aprovados que os homens não veem (2).
  - Cirilo, *In Lucam* 9,49: Moisés e Josué, «não proibais»: já então era Cristo, no Espírito (3).
  - Crisóstomo, *In 1 Tim.* 3: a inveja do bem que outro faz na Igreja; o médico e o outro médico; Moisés diante de Eldad e Medad (3).
- **Trecho 6 (vv. 31–35)**
  - Nissa, *Vida de Moisés* I, 63–64: preferiam a escravidão do Egito ao pão do céu; a fartura sem medida acaba em doença e morte (3).
  - Atanásio, *Exposições sobre os Salmos*, Sl 77: o alimento virou cólera; Deus teve compaixão de quem é carne (2).

## Atenção na seleção (sobreposições e cortes possíveis)

- **Teodoreto está em 6** (um terço exato): se for preciso cortar, saem o *Quaest.* 19 (a dúvida de Moisés é dita também por Cirilo/Glaphyra) e o *Quaest.* 20.
- **Espírito repartido (T4)**: Teodoreto (lâmpada) e Cirilo de Jerusalém (vasos) dizem a mesma lição com imagens diferentes; Teodoreto tem a vantagem da ordenação.
- **Eldad e Medad (T5)**: cinco achados; Cirilo de Jerusalém e Crisóstomo são os mais fortes; Cirilo, *In Lucam*, só vale pela ligação com Mc 9,38-40 (e é citação curta de edição recente).
- **Trecho 3 é o mais magro**: Gregório Magno, Bernardo e Crisóstomo (*Sobre o sacerdócio*) não citam Nm 11,12 (ver abaixo); só achei estes dois.

## Como se procurou

- Corpus grego já convertido (`cache/genesis/gregos/corpus4`, `txt`, `nm19-gregos`, `numeros20-gregos`, `ia`; 1077 arquivos), indexado sem acentos em `~/.cache/taioe-cont-nm11/gregos/idx` (scripts `idx.py`, `s.py`, `ext.py`, `montar.py`, `dados.py` na mesma pasta). Padrões: Eldad e Medad, «μὴ ζηλοῖς», «ἐν γαστρὶ ἔλαβον», «ἑβδομήκοντα πρεσβυτέρ», «ὀρτυγομήτρ», «κρόμμυ», «σικυ», «ἔτι τῆς βρώσεως», «κατάξηρος», «ἐπιθυμηταὶ κακῶν».
- Os originais foram extraídos do próprio texto-fonte por padrão de início e fim (nenhum copiado de memória) e conferidos só por letras (sem acento nem pontuação) contra o arquivo indexado; falha só em Cirilo, *In Joannem*, por um espírito áspero que o texto digital grafava solto (`̔Η` → `Ἡ`); conferido sem diacríticos. Palavras partidas por fim de linha foram juntadas à mão (lista em `dados.py`).
- Colunas da PG tiradas dos marcadores do próprio texto; a coluna de Nm 11 em Cirilo, *In Joannem* e *In Lucam* vem da ed. de Pusey e de Reuss (sem coluna da PG).

## Não conferido nas imagens / atenção

- Nada foi conferido em imagem de página: todos os textos vêm de texto digital já limpo (khazarzar, «Ψηφιακή Πατρολογία»). Os de edição moderna (Teodoreto, Nissa, Cirilo, *In Lucam*) estão curtos por causa dos direitos.
- Atanásio, *Expositiones in Psalmos* (PG 27): a atribuição de parte dessas exposições é discutida; vai com a ressalva (a passagem do Sl 77 está no trecho que a PG dá a Atanásio).
- Cirilo, *In Joannem*: o livro (IV) vem do cabeçalho do próprio texto; a coluna da PG não foi achada.
- Cirilo, *In Lucam*: edição de fragmentos de Reuss (1984), com direitos: cortado em 3 frases.
- Os números romanos de Teodoreto (18 a 21) são os do livro, como em `base/`.

## Quem não comenta (ou não se achou)

- Crisóstomo, *Sobre o sacerdócio*: não cita Nm 11 (nenhum padrão achado). Nazianzeno, *Or.* 2: as orações dele quase não estão no corpus local, não se conferiu. Basílio: só cita «quem dera todo o povo profetizasse» numa lista contra Eunômio (*Adv. Eunom.* III), sem comentário; *Hom. de invidia*, sem Eldad e Medad.
- Eusébio, *Comentário aos Salmos* 77: só ilustra que Deus deu carne além do pão (sem a lição do capítulo); Teodoreto, *Interpretatio in Psalmos* 77 e 105: lembram a gula e a praga (PG 80, 1492), mas em Teodoreto já entram seis achados; deixado como pista.
- Procópio e Efrém (atribuído), em `base/`: OCR ilegível ou cadeia que copia Cirilo e Teodoreto; não usados. Orígenes (escólios gregos): o do «não profetizaram mais» é uma nota de cadeia de atribuição incerta, não usada.
- Não achei, no corpus, Isidoro de Pelúsio, Doroteu de Gaza, João Clímaco, Máximo nem os Apotegmas sobre Nm 11 (sem texto digital no corpus; não fui à internet).
