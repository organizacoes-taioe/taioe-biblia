# Josué 22: relatório do grupo latinos

9 achados (`achados-latinos.json`), dentro da faixa pedida (8 a 12): trecho 1 com 1, trecho 2 com 8. Um achado por autor, menos Comestor (2 de 9). O trecho 1 (vv. 1–8, a despedida) quase não tem latinos: só Comestor.

## O que entrou
- Comestor, *Historia scholastica* (Josué XV) (vv. 2–8): Josué despede os do outro lado do Jordão: «somos irmãos e servos de um só Deus, ainda que um rio nos separe».
- Egéria, *Peregrinatio* 10, 3 (v. 10): o lugar defronte de Jericó onde se mostrava o altar das duas tribos e meia.
- Comestor (vv. 10–16): por que o altar foi tomado por sacrílego: só era lícito sacrificar no altar diante da tenda; Fineias é enviado.
- Pedro Damião, *Liber Dominus vobiscum* XI (vv. 10, 24–28, relevância 3): o altar «testemunho entre nós e vós» como sinal de pertença ao mesmo povo, comparado às palavras comuns da Igreja (o «O Senhor esteja convosco» do eremita) como sinal de unidade eclesial.
- Facundo de Hermiane, *Pro defensione trium capitulorum* VII, 6 (vv. 10–16.31, relevância 3): Js 22 como exemplo de partes igualmente zelosas que se atacam sem saber a intenção uma da outra («o que lhes escapa não é a razão do culto, mas a intenção do outro»).
- Paulino de Aquileia, *Contra Felicem* I, 47 (vv. 22.24.34): «o Deus fortíssimo, o Senhor, ele sabe» e o altar «Testemunho nosso de que o Senhor é Deus», lido como testemunho dos dois Testamentos.
- Agostinho, Ep. 93, 26 (v. 12, relevância 1): todo Israel quis guerrear as tribos que julgava separadas da unidade; Agostinho usa o precedente contra os donatistas.
- Jerônimo, Ep. 55, 1 (vv. 24.27, relevância 1): «amanhã» = o tempo futuro, com o altar das tribos como exemplo.
- Adão Escoto, Sermão 20, 5 (vv. 17.18.20): as palavras da embaixada sobre Acã («e ele era um só homem; quem dera tivesse perecido sozinho!») para advertir que o pecado escondido atrai a ira sobre todos. O mesmo sermão tem outro trecho em Js 7 (`adao-escoto-sermao-20-5-o-pecado-escondido-pesa-sobre-todos`): não se sobrepõem, mas é o mesmo autor e o mesmo sermão; se parecer demais, é este o que sai.

## Como se procurou
- Corpus Corporum (mlat.uzh.ch): busca de frase em todo o texto (frases dos versículos na Vulgata, nomes próprios em várias grafias, «civitates refugii», «sex civitates», «ultor sanguinis», «altare infinitae magnitudinis», «Ruben et Gad», «Phinees» etc.); leitura das obras já em cache (`PRINC/pesquisa/cache/josue/latinos`) e das baixadas para `~/.cache/taioe-cont-js18-22/latinos/cc/`. Scripts em `~/.cache/taioe-cont-js18-22/latinos/` (`busca.py`, `ctx.py`, `orig.py`, `dados1-3.py`, `construir.py`).
- Textos do Corpus Corporum (PL de Migne, revisto; sem OCR). Tirados do `original`: números de coluna, notas de Migne, números de nota, variantes entre colchetes e os números de página perdidos no meio do texto; grafia de Migne mantida (ex.: «Gab» em Comestor, «percorum» em Agobardo). Egéria é do CSEL 39 (Geyer).
- Conferido com `command grep -rlF` em `WT/conteudo/`: nenhuma abertura de excerto repete outro já publicado.

## Quem não comenta (ou só copia)
- Rábano, *Commentaria in Iosue* III: nos caps. IX–XIV só copia Orígenes (marcas «Ex Adamantio»), Agostinho e Isidoro; não entra como autor próprio (exceção: Js 20, ver abaixo).
- pseudo-Beda (*Quaestiones super Iesu Nave*): cópia de Isidoro; entra só Isidoro.
- Tertuliano, Cipriano, Lactâncio, Hilário, Gregório de Elvira, Máximo de Turim, Cesário, Beda, Cassiano, Bernardo, Gregório Magno (fora do que já foi publicado), Hugo de São Vítor: sem passagem sobre o capítulo (busca por frase no Corpus Corporum e `_ausentes-*.md` da base).
- Agostinho, *Quaestiones* VI, q. 23 (sobre «sacrifícios de salvação», plural de *salutaria*, v. 23): questão de vocabulário; não ajuda a entender o versículo; não entrou. *Locutiones* VI (6 entradas): só gramática.
- Rábano, cap. XIV (Js 22): Orígenes H26 §3 (o altar como figura do Antigo e do Novo Testamento): fica com o grupo gregos.
- Harvengt, *De institutione clericorum* LXX; João de Salisbury, Ep. 177 (a Tomás Becket: «o altar de contradição e escândalo» como alusão a bispos rebeldes); Hildeberto, Sermão 78 (as duas tribos e meia como figura do outro lado do batismo): alusões que dependem do assunto de cada texto; só pistas.
- Ruperto, *In Genesim*, cap. XXXIII (Gad, Gn 49,19: o retorno de Gad aos seus, com remissão a Js 22 e 1Cr 5; PL 167, 557–558): sobre Gn 49; fora.
- Sobre o v. 22 «El, Elohim»: só Paulino de Aquileia trata do «Deus fortíssimo» no texto latino.

## Autores novos
Para acrescentar a `ferramentas/autores.json` (nenhum é oriental; nenhum fora da comunhão com Roma):
- **Facundo de Hermiane** (`facundo-de-hermiane`): † c. 571, bispo de Hermiane, na África; defensor dos Três Capítulos contra Justiniano; obra: *Pro defensione trium capitulorum* (PL 67). Sobre: «bispo de Hermiane, na África (†c. 571), defensor dos Três Capítulos».
- **São Paulino de Aquileia** (`paulino-de-aquileia`): c. 730–802, patriarca de Aquileia, amigo de Carlos Magno; santo; *Contra Felicem Urgellitanum* (PL 99). Sobre: «patriarca de Aquileia (c. 730–802), santo».
- **Egéria** (`egeria`): peregrina galaico-romana do séc. IV (viagem de c. 381–384), autora da *Peregrinatio ad loca sancta* (CSEL 39). Sobre: «peregrina à Terra Santa (séc. IV), autora do diário da viagem; não é santa».
- **Godefrido de Admont** (`godefrido-de-admont`): c. 1060–1165, abade beneditino de Admont, na Estíria; *Homiliae in diversos locos Scripturae* (PL 174). Sobre: «abade beneditino de Admont (c. 1060–1165), pregador» (entrou em Js 20).
- **Filipe de Harvengt** (`filipe-de-harvengt`): ver Js 21 (entrou lá).

## Para outros capítulos
- Egéria, *Peregrinatio* 10: passagens vizinhas sobre o Jordão, o monte Nebo e Libíada (Dt 34; Js 3–4): `§§ 3–4` do CSEL; podem servir em Js 3–4 e em Dt 34 (não verifiquei se já foram usadas).
- Facundo, mesmo capítulo: usa a mesma história como padrão de «intenção ignorada»; servir de ponte para o tema da «correção fraterna» (Mt 18,15) pedido ao grupo modernos.
