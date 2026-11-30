# Js 10: relatório do grupo gregos

**19 achados** (`achados-gregos.json`): trecho 1 = 10, trecho 2 = 5, trecho 3 = 4. Orígenes 6, Crisóstomo 4, Efrém (atribuído) 3, Cirilo 2, Teodoreto, Eusébio, Procópio, Afraates 1 cada. Nenhum autor passa de um terço.

## O que entrou
Trecho 1
- `origenes-hjos1-5-…`: Moisés não mandou parar o sol; o Josué verdadeiro, Jesus, fica ao lado de quem combate todos os dias (H1, 5; vv. 12-14). Rel. 3. Está em H1, mas comenta Js 10,12.
- `origenes-hjos11-3-…`: Jesus prolonga o dia: retém o fim do mundo até a plenitude dos gentios (vv. 12-14). Rel. 3.
- `crisostomo-hebr27-o-justo-manda-no-sol`: a grandeza do justo, mais que Moisés diante do mar; o nome de Jesus como figura. Rel. 3.
- `crisostomo-hebr27-mais-que-parar-o-sol`: Cristo prometeu algo maior que parar o sol: vir morar em nós. Rel. 3.
- `crisostomo-estatuas10-…`: os astros são servos, e por isso homens lhes mandam; não os adorem. Rel. 3.
- `crisostomo-davide-saul-…`: a voz do justo detém os elementos (v. 14). Rel. 2.
- `teodoreto-qjos-14-…`: o sol parado figura o sol escurecido na cruz. Rel. 3.
- `afraates-dem-14-36-…`: o sol parou em Gabaon porque os gabaonitas se refugiaram no Deus de Israel. Rel. 3.
- `efrem-jos-10-12-…` (atribuído): sol e lua param diante de vencedores e vencidos para ninguém adorar astros; dia dobrado, figura de Cristo. Rel. 3.
- `cirilo-is28-21-…`: Gabaon como figura do socorro: chamai Jesus como os gabaonitas; o granizo. Rel. 2.

Trecho 2
- `origenes-hjos12-2-…`: «ninguém ousou falar»: ninguém se gabou; «não eu, mas a graça» (v. 21). Rel. 3.
- `origenes-hjos12-3-…`: contra os hereges que acusam de crueldade; pisar os vícios; «sede fortes» (vv. 24-26). Rel. 3.
- `cirilo-mq7-17-…`: os cinco reis na caverna figuram os demônios encerrados por Cristo (Mq 7,17; vv. 16-27). Rel. 3.
- `procopio-jos-10-26-…`: «até a tarde» = até o fim do mundo. Rel. 2.
- `efrem-jos-10-21-…`: nenhuma baixa em Israel, ao contrário de Hai; a obediência (v. 21). Rel. 2.

Trecho 3
- `origenes-hjos13-1-…`: a letra vê guerras; o cristão vê Cristo expulsando o mal das almas, cidade a cidade. Rel. 3.
- `origenes-hjos13-3-…`: «nada que respirasse»: que nenhum mal respire em mim. Rel. 3.
- `efrem-jos-10-28-43-…`: compêndio da conquista; gabaonitas poupados. Rel. 2.
- `eusebio-de-viii-2-20-…`: os amorreus só foram exterminados com Josué quando se completou a medida dos pecados (Gn 15,16). Rel. 1 (menção curta, mas dá a razão do extermínio).

## Como se procurou
`BASE.md` e `base/` lidos. Busca sem acento (script em `~/.cache/taioe-cont-js8-12/gregos/js10/b.py`) no corpus grego já convertido em `~/.cache/taioe-dt1/gregos/norm` (~1000 obras: Crisóstomo, Cirilo, Teodoreto, Basílio, Nissa, Atanásio, Eusébio, Epifânio, Máximo…): Γαβαών, «στήτω ὁ ἥλιος», «ναυη» perto de sol/lua, «πέντε βασιλεῖς», «σπήλαι», «χάλαζ», Gn 15,16. Nada baixado de novo, nenhum processo deixado. Gerador: `gerar.py` na mesma pasta.

## Conferências
- **Orígenes (latim de Rufino)**: os seis excertos conferidos **na imagem** da GCS 30 (archive.org, imagem = página + 36: pp. 293, 363, 364, 366, 369, 370, 371, 373). `sed`/`quam` de 371 e `appropriavit` de 363 seguem o texto impresso.
- **Crisóstomo, Cirilo, Eusébio, Teodoreto**: grego do texto digital (khazarzar), com quebras de linha e rodapés removidos; não cotejado com a imagem da PG. Teodoreto: edição de 1979, `citação curta`.
- **Efrém (atribuído)** e **Procópio**: OCR do archive.org, não conferidos na imagem. Efrém: normalizei o «s longo» e reconstituí poucas palavras estropiadas (`dediscerent`, `victis`, `auso`); cortei com [...] trechos ilegíveis. Procópio: grego do OCR com acentos restaurados à mão, cotejado com o latim de Clauser; deixei de fora a parte entre colchetes (acréscimo de editor).
- **Afraates**: siríaco do Digital Syriac Corpus; tradução minha, não cotejada com Parisot. A variante «/ܕܐܝܣܪܝܠ܂/» do corpus ficou no original.
- Crisóstomo, *Estátuas*: é a homilia 10 (conferido pelo NPNF, newadvent 190110), § 10; PG 49, 117-118.

## Quem não comenta ou foi deixado de fora
- Teodoreto XII (pés no pescoço): **já publicado em Js 8** (`conteudo/josue/008.json`); fora.
- Teodoreto, *In Is.* 28,21 (granizo): redundante com Cirilo; só pista.
- Cirilo, *Collectio dictorum VT* (PG 77, 1248) e Cirilo, *In Lucam* (PG 72, 701): alegoria nome por nome / menção de passagem.
- Basílio, *Contra Eunômio* (PG 29, 560): argumenta sobre o «tempo» durante o dia de Gabaon; polêmico, não ajuda no versículo.
- Crisóstomo, *De precatione* (PG 64, 465; Josué por oração): coluna de PG 64, provável espúrio; fora. *De ieiunantibus* (Josué e a temperança): de autenticidade duvidosa.
- Epifânio, *Panarion* (Josué por oração, sábado): de passagem. Pseudo-Eustácio, *In Hexaemeron* (PG 18): espúrio.
- Procópio, escólio a Maceda (5 reis = demônios pelos 5 sentidos): é Orígenes/Cirilo; OCR ruim; fora. Orígenes H11, 4-5 (cinco reis = cinco sentidos) deixei de fora por ser alegoria numerada.
- Dionísio bar Salibi, Filoxeno: proibidos no site. Jacó de Sarug: sem memra sobre Josué achado.

## Autores novos
Nenhum.

## Para outros capítulos
- Js 11,1: Efrém (atribuído), Assemani p. 302: os reis cananeus estavam cegos, pois tinham visto o sol e a lua parados, que eles chamavam «grandes deuses» (ligação com Js 10,12).
- Máximo Confessor, *Quaestiones et dubia* (texto grego «Τί σημαίνει ὁ Ἀδωνιβέζεκ ὑπὸ τοῦ Ναυῆ Ἰησοῦ κρεμνώμενος ἐπὶ διδύμου ξύλου», dois paus = atividade de alma e corpo): pista para Js 10,26 ou Js 12; não incluída (obra e numeração a conferir).
- Orígenes H1, 5 já usado aqui; H1, 6-7 sobre Js 11,23 segue em Js 1.
- Crisóstomo, *In Acta* (hom. 77?): o juramento aos gabaonitas e o que Josué sofreu (Js 9); Crisóstomo, *Ad Stagirium*: 2Sm 21 (Js 9).
