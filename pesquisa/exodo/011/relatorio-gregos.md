# Êxodo 11: relatório do grupo gregos

5 achados em `achados-gregos.json`.

## O que entrou
- `nissa-vida-moises-2-91-92-os-primogenitos-do-mal` (São Gregório de Nissa, Vida de Moisés II, 91–92; trecho 1, vv. 4,5,6): Gregório reconhece a dureza da narração, em que o inocente recém-nascido paga pela culpa do pai, e lê a morte dos primogênitos como lição: quem combate o vício deve destruir os primeiros princípios dos males.
- `teodoreto-quaest-ex-22-israel-primogenito-e-os-povos` (Teodoreto de Ciro, Quaest. in Ex. XXII; trecho 1, vv. 4,5): Teodoreto explica a morte dos primogênitos egípcios como a resposta justa a quem oprimia Israel, o primogênito de Deus, e nota que o primogênito tem irmãos: é o primeiro entre muitos.
- `nissa-vida-moises-2-115-a-riqueza-do-egito-adorna-o-templo` (São Gregório de Nissa, Vida de Moisés II, 113–115; trecho 1, vv. 2,3): Gregório rejeita ler o pedido de objetos aos egípcios como fraude e o entende como a ordem de tomar a cultura profana, a filosofia e as ciências, para adornar com a razão o templo do mistério.
- `origenes-ep-gregorio-o-ouro-do-egito-na-arca` (Orígenes, Filocalia 13, 1–2 (Carta a Gregório); trecho 1, vv. 2,3): Orígenes escreve a Gregório, seu discípulo, que o ouro e a prata tomados aos egípcios deram a matéria da arca e do propiciatório: assim a filosofia dos gregos pode servir ao culto e à Escritura.
- `crisostomo-exp-ps-135-o-golpe-nao-foi-acaso` (São João Crisóstomo, Exp. in Ps. 135 (PG 55, 392–393); trecho 1, vv. 4,5,6,7): Crisóstomo mostra que a morte dos primogênitos não foi peste nem acaso: veio em uma só noite e atingiu só os primogênitos, como Deus havia anunciado, para que os egípcios reconhecessem o seu poder.

## Como se procurou
- Texto grego dos achados cortado por script (`cut.py`) do texto convertido por `pdftotext` dos PDFs da «Ψηφιακή Πατρολογία» (Univ. do Egeu), em `khazarzar.skeptik.net/pgm/PG_Migne/`; palavras partidas na quebra de linha foram juntadas por script e conferidas por lista de formas desconhecidas. **Não conferido contra a imagem da PG.** Colunas da PG só onde o PDF as traz; as outras vão marcadas «não conferida».
- Reaproveitou-se o corpus da rodada Êx 6–10 (Nissa, Cirilo, Teodoreto, Orígenes, Nazianzeno, Damasceno, e **todo o Crisóstomo da PG 47–64**, 399 PDFs) e baixaram-se, nesta rodada: Melitão (*De pascha*), Eusébio (*De solemnitate paschali*), Cirilo de Jerusalém (*Mystagogiae*), Nissa (*In sanctum pascha*, *In diem luminum*, *In inscriptiones Psalmorum*, *De occursu domini*, *De virginitate*), Nazianzeno (Or. 1), Basílio (Hom. 13, ao batismo), Cirilo de Alexandria (*Epistulae paschales* e *Comm. in Lucam*) e Atanásio (*Ep. ad Marcellinum*).
- Busca por regex sem acentos sobre todo esse corpus (palavras do versículo na LXX: «σκυλ-», «γρυξ-», «τί βοᾷς πρός με», «ἄσωμεν τῷ Κυρίῳ», «ἵππον καὶ ἀναβάτην», «ξύλον…Μερρᾶ», «δώδεκα πηγαί» etc.), lendo e escolhendo cada trecho. Na web, **só o khazarzar**: não se consultou Corpus Corporum, vatican.va nem outros sites (a rodada pedia, mas o grupo gregos não precisou deles para o grego).
- Não procurados nem lidos: hinografia bizantina (cânones de Moisés, Cosme, Damasceno), Romano o Melodista, Máximo Confessor, Jacó de Sarug, Atanásio (*Cartas festais*, só siríaco/copto), Efrém (*Hinos sobre os ázimos* e sobre a Páscoa, só siríaco) e Afraates (siríaco: `base/aphrahat-*`). Procópio e o latim de Efrém (OCR ruim) não foram usados.

## Quem não comenta / limites
- Só 5 achados e **Nissa com 2 de 5** (40%, acima do terço): o grego sobre Êx 11 é pouco. «Nem um cão latirá» (v. 7) e a ira de Moisés (v. 8): não achei grego que os comente (busca por «γρυξ-», «κύων», «μετὰ θυμοῦ»); só uma pista: Nissa II, 108 (o cajado «repele o que ladra»), que entrou em Êx 12.
- Teodoreto XXIII (o salário no despojo) **já está publicado em Êx 3**: não entra. Procópio (OCR ruim), Efrém (latim de Assemani) e Cirilo (*De adoratione*: não cita o capítulo) não entraram.
- Orígenes, *Carta a Gregório* (Filocalia 13): texto da ed. Robinson 1893 (domínio público), com o fim da frase no corte «τῇ λατρείᾳ τοῦ θεοῦ».

## Conferência e direitos
- Os textos de Nissa (*Vida de Moisés*, *De virginitate*), de Teodoreto (*Quaest.*), de Melitão (*Peri Pascha*) e de Cirilo de Jerusalém (*Mystagogiae*) seguem edições modernas, e as catequeses de Crisóstomo (série Stavronikita) a de Wenger (SC 50): vão com `"direitos": "citação curta"` e 1 a 3 frases (a numeração das seções de Melitão e as colunas da PG não foram conferidas). O resto é PG (domínio público): Crisóstomo (outras obras), Cirilo de Alexandria, Nazianzeno, Basílio, Eusébio, Orígenes.
- Autores: todos já constam em `ferramentas/autores.json`; **nenhum autor novo**. Orígenes só como «escritor eclesiástico». Os pseudo-Crisóstomos (*In sanctum pascha*, sermões 1–5 «fort. Apolinário», o sermão catequético e outros) ficaram de fora por serem espúrios ou de Apolinário.

## Para o `proximos.md` (outros capítulos do Êxodo)
- **Êx 12,35-36 e 12,12-13**: Cirilo, *Glaphyra* II (PG 69, 436: Deus castiga o desobediente e só protege os marcados com o sangue do Cordeiro); Cirilo, *Epistulae paschales* (PG 77, 704: a retribuição dos resgatados, Êx 13); Crisóstomo, *Exp. in Ps.* 135 (PG 55, 393: «começou pelos animais», a bondade no golpe).
- **Êx 12,29-30**: Melitão, *Peri Pascha* (a noite dos primogênitos): usado em Êx 12 só em parte.
