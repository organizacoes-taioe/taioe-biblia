# Relatório do grupo latinos: Gênesis 21

Entregues **12** achados em `achados-latinos.json` (mesma pasta).

## O que entrou

- `ruperto-in-gen-6-17-visitou-sara` — Ruperto de Deutz, VI, 17 (trecho 1, vv. 1,2): O nascimento de Isaac honra a verdade de Deus: o filho é prêmio da fé e alegria dos pais, e «visitar» é, em Deus, dar a graça com largueza.
- `zenao-tr-12-sara-concebe-sem-esperar` — São Zenão de Verona, Tratado 12 (na numeração da PL), 1 (trecho 1, vv. 1,2,7): A promessa se funda na fé e não na idade: Sara concebe, leva sem custo o peso que não podia carregar e aprende a ser mãe quando já não o esperava.
- `ambrosio-isaac-1-1-isaac-e-riso` — Santo Ambrósio, I, 1 (trecho 1, vv. 2,3,6): A velha que deu à luz mostra que Deus pode tudo; e «Isaac» quer dizer riso, sinal de alegria: a de Cristo, que trouxe o perdão a todos.
- `agostinho-civ-16-31-o-riso-de-sara` — Santo Agostinho, XVI, 31 (trecho 1, vv. 3,6): Isaac quer dizer «riso»: riram o pai e a mãe, ela com dúvida e alegria; o nome não é de zombaria, é de festa, como Sara mostrou ao dizer que todos se alegrariam com ela.
- `ambrosio-abr-1-63-sara-amamenta` — Santo Ambrósio, I, 7, 63 (trecho 1, vv. 7): Sara se orgulha de amamentar: as mulheres são convidadas a lembrar a sua dignidade e a amamentar os próprios filhos, e as mães amam mais os que nutriram com o próprio leite.
- `ambrosio-abr-1-64-o-banquete-do-desmame` — Santo Ambrósio, I, 7, 64 (trecho 1, vv. 8): Abraão dá um grande banquete não porque o menino deixou o leite, mas porque Isaac já podia receber um alimento mais forte, os mandamentos do céu.
- `agostinho-civ-15-2-dois-filhos-de-abraao` — Santo Agostinho, XV, 2 (trecho 2, vv. 9,10,12): Os dois filhos de Abraão: um nasceu do costume da natureza, o outro foi dado pela promessa; ali se mostra o uso humano, aqui o benefício de Deus.
- `beda-hex-21-9-o-brincar-de-ismael` — São Beda, o Venerável, Gn 21,9-10 (trecho 2, vv. 9,10): Sara não quer que o filho da serva seja mestre de brincadeiras do filho da promessa; São Paulo chamou isso perseguição, e persegue também quem, com conversa fútil, afasta o irmão da pureza.
- `agostinho-quaest-hept-1-51-abraao-contristado` — Santo Agostinho, I, q. 51 (trecho 2, vv. 10,11,12): Por que Abraão se entristeceu, se Sara dizia uma profecia? Ou ela falou por revelação, ou os dois ignoravam o que se cumpria, e ela falou profeticamente movida pelo orgulho da serva.
- `ambrosio-abr-1-65-nao-faltara-a-minha-graca` — Santo Ambrósio, I, 7, 65 (trecho 2, vv. 9,10,11,12,13): Custou a Abraão despedir o filho; mas Deus lhe diz que não faltará a sua graça ao despedido, porque Deus sustenta a todos, justos e injustos.
- `jeronimo-qhebr-21-16-deus-ouviu-o-menino` — São Jerônimo, Gn 21,15-18 (trecho 2, vv. 14,15,16,17,18): No hebraico é Agar quem se senta e chora, e Deus ouve a voz do menino: a mãe chorava a morte do filho e não a própria, e Deus poupou aquele por quem se chorava.
- `jeronimo-qhebr-21-30-bersabeia` — São Jerônimo, Gn 21,30-31 (trecho 3, vv. 28,29,30,31): «Bersabeia» tem duas razões: as sete cordeiras que Abimelec recebeu e o juramento que ali se fez, pois, em hebraico, «sete» e «juramento» se dizem de modo semelhante.

## Como se procurou

- Partiu-se de `BASE.md` e dos textos de `base/` do capítulo (Agostinho, Ambrósio, Jerônimo, Beda, Ruperto, Rábano, Alcuíno, Isidoro, Hugo) e dos `_ausentes-latinos.md`.
- Varredura dos textos já guardados em `PRINC/pesquisa/cache/genesis/latinos/` (Corpus Corporum: Zenão, Crisólogo, Leão, Máximo, Gregório, Hilário, Bernardo, Ambrósio inteiro, Jerônimo, Cipriano, Tertuliano, etc.) pelas notas de Migne («Gen. XXI…XXIV») e por palavras-chave (script `~/.cache/taioe-cont-gn20-24/latinos/lat.py`).
- Baixados, um de cada vez, para `PRINC/pesquisa/cache/genesis20-24/latinos/`: *Sermones de Scripturis* (Agostinho, texto 7334; o *Sermo* 2), *Sermones suppositii de Scripturis* (texto 7338: sermões 6 a 9 do Apêndice, Cesário), Guibert de Nogent *Moralia in Genesin* (10576, descartado: só leitura tropológica), Ruperto *De meditatione mortis* (10900), Bruno de Segni *Expositio in Pentateuchum* (21403, só alegoria), Hildegarda *Solutiones* (11564).
- Busca de frase no Corpus Corporum («advena sum et peregrinus», «spelunca duplici», «A Domino egressus est sermo» etc.).
- O `original` de cada achado foi extraído por script do texto guardado (`build.py`, trechos marcados por início e fim; cortes marcados com `[...]`; números de nota de Migne, glosas de Graciano e marcadores de coluna retirados; só se mudou a maiúscula inicial). **Não se conferiu contra a imagem da PL**: é o texto do Corpus Corporum.
- Antes de entregar: varredura de mesóclise e de pronomes contraídos na tradução; `grep -rF` do começo e do meio de cada `original` em `WT/conteudo/` (nenhum já publicado).

## Não comentam (ou não ajudam)

- Hilário, *De Trin.* (PL 10, perto do § 26 do livro que cita Gn 21,1-2.17; livro a conferir: Agar e o menino, lidos como o Filho «anjo do grande conselho»): cristológico, ficou de fora. Leão Magno, *Serm.* (Gn 21,2): só lista de partos milagrosos. Máximo de Turim, *Tract.* (Gn 21; Gl 4): só citação de passagem.
- Rábano e Ruperto (Agar, os pães e o odre, a árvore, o poço): alegoria da Sinagoga; só Ruperto sobre a «visita» entrou. Alcuíno, Isidoro, Hugo: compilação.
- Agostinho, *Quaest.* I, q. 50 (banquete do desmame), q. 53–54 (a idade de Ismael e o «pôs sobre o ombro»): ficam de reserva; entraram q. 51 e *Civ.* XV, 2. Jerônimo, *Quaest. hebr.* Gn 21,9 (dupla leitura hebraica de «brincando»): reserva.
- Ambrósio, *In Ps. 118* (Gn 21,8, desmame) e *De virginibus* I (Gn 21,2): só alusão.

## Sobre outros capítulos (para o `proximos.md`)

- Gn 22: ver relatório de Gn 22 (muitos achados de Gn 22 vieram junto).

## Autores novos

- **São Cesário de Arles** (c. 470–542), bispo de Arles, pregador; «sobre»: «bispo de Arles (c. 470–542), autor de sermões ao povo»; **não oriental**. Entra por sermões que na PL 39 correm no Apêndice de Agostinho (Sermões 6, 8 e 9 do Apêndice; a numeração de Morin, CCSL 103, 84–87, **não foi conferida**). `autor_id`: `cesario-de-arles`.
- Os demais já estão em `ferramentas/autores.json` (Agostinho, Ambrósio, Jerônimo, Beda, Zenão de Verona, Gregório Magno, Bernardo, Ruperto de Deutz e «Sermão antigo atribuído a Santo Agostinho (Apêndice)», este para o Sermão 7). Os `autor_id` seguem o padrão de `019/achados-latinos.json`.

## Problemas e cuidados

- Sermões do Apêndice de Agostinho (Cesário): atribuição a conferir antes de publicar; o Sermão 7 ficou como «sermão antigo atribuído».
- Texto de Zenão: a numeração «Tratado 12» é a da PL 11 (a ed. Löfstedt, CCSL 22, numera de outro modo: conferir antes de citar).
- Moralia (PL 76) vem do Corpus Corporum com quebras de linha irregulares; Hom. Ez., Zenão e Bernardo idem: sem conferência na imagem.
