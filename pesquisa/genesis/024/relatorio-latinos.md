# Relatório do grupo latinos: Gênesis 24

Entregues **12** achados em `achados-latinos.json` (mesma pasta).

## O que entrou

- `agostinho-quaest-hept-1-62-a-mao-sob-a-coxa` — Santo Agostinho, I, q. 62 (trecho 1, vv. 2,3,9): O rito estranho do juramento comove os desatentos, mas encerra uma grande profecia: o Senhor Deus do céu e da terra viria na carne nascida daquela coxa.
- `agostinho-quaest-hept-1-63-pedir-um-sinal` — Santo Agostinho, I, q. 63 (trecho 2, vv. 12,13,14): O sinal pedido pelo servo difere dos agouros proibidos: pedir uma coisa admirável que seja ela mesma o sinal é diferente de interpretar, por superstição, fatos comuns.
- `agostinho-quaest-hept-1-64-o-servo-conta-com-outras-palavras` — Santo Agostinho, I, q. 64 (trecho 3, vv. 37,38): O servo repete a ordem de Abraão com palavras que não são todas as mesmas, mas com o mesmo sentido: o que conta é a vontade que as palavras exprimem.
- `ambrosio-abr-1-84-casar-na-fe` — Santo Ambrósio, I, 9, 84–85 (trecho 1, vv. 3,4): Abraão faz o servo jurar que não tomará mulher cananeia; e a esposa não se procura no ouro nem nas posses, mas na graça de um bom caráter.
- `ambrosio-abr-1-89-os-brincos-de-rebeca` — Santo Ambrósio, I, 9, 89 (trecho 2, vv. 22,47): Os brincos de Rebeca são o ouvido atento e as pulseiras, as boas obras: adornos que não pesam e que agradam a Deus e à família.
- `ambrosio-ps118-4-14-isaac-sai-ao-campo` — Santo Ambrósio, Sermão 4, 14 (trecho 5, vv. 63): Isaac sai ao campo e passeia com inocência de coração, ocupando a mente em diversos pensamentos e deleitando-se nos mistérios que via preparar-se.
- `ambrosio-abr-1-93-o-veu-de-rebeca` — Santo Ambrósio, I, 9, 93 (trecho 5, vv. 64,65): Rebeca, ao saber que aquele homem era o seu noivo, desce do camelo e se cobre: o pudor deve preceder as núpcias.
- `jeronimo-qhebr-24-63-isaac-fala-no-campo` — São Jerônimo, Gn 24,62-63 (trecho 5, vv. 62,63): No hebraico, Isaac saiu para «falar no campo», com o dia já declinando: como o Senhor que orava sozinho no monte, saiu para rezar, na hora nona ou antes do pôr do sol.
- `jeronimo-qhebr-24-43-a-virgem-escondida` — São Jerônimo, Gn 24,43 (trecho 2, vv. 16,43): A palavra hebraica que designa a moça ao poço quer dizer «escondida», isto é, virgem guardada com cuidado: mais louvor do que «virgem», pois pode-se ser virgem no corpo e não no espírito.
- `cesario-ap-aug-8-3-vis-ire-vado` — São Cesário de Arles, Sermão 8 do Apêndice de Agostinho (de Cesário de Arles), 3 (trecho 4, vv. 57,58): Rebeca é interrogada sobre a sua vontade e responde «Irei»; assim também é interrogada a vontade da Igreja: «Crês em Cristo?» «Creio». Sem o «quero» não há união.
- `cesario-ap-aug-9-3-rebeca-todos-os-dias-ao-poco` — São Cesário de Arles, Sermão 9 do Apêndice de Agostinho (de Cesário de Arles), 3 (trecho 2, vv. 15,16,17,18,19,20): Rebeca foi achada porque ia todos os dias ao poço; e tirava água tanto, que bastava para os de casa, para o servo e até para os camelos: assim se vai todos os dias às Escrituras.
- `ruperto-in-gen-6-45-o-pudor-de-rebeca` — Ruperto de Deutz, VI, 45 (trecho 4, vv. 50,58,64,65): Rebeca disse «Irei» com presteza, mas não por ardor juvenil: quem a preparou foi Deus, e ela cobriu-se ao ver Isaac porque preferia a cidade futura à presente.

## Como se procurou

- Partiu-se de `BASE.md` e dos textos de `base/` do capítulo (Agostinho, Ambrósio, Jerônimo, Beda, Ruperto, Rábano, Alcuíno, Isidoro, Hugo) e dos `_ausentes-latinos.md`.
- Varredura dos textos já guardados em `PRINC/pesquisa/cache/genesis/latinos/` (Corpus Corporum: Zenão, Crisólogo, Leão, Máximo, Gregório, Hilário, Bernardo, Ambrósio inteiro, Jerônimo, Cipriano, Tertuliano, etc.) pelas notas de Migne («Gen. XXI…XXIV») e por palavras-chave (script `~/.cache/taioe-cont-gn20-24/latinos/lat.py`).
- Baixados, um de cada vez, para `PRINC/pesquisa/cache/genesis20-24/latinos/`: *Sermones de Scripturis* (Agostinho, texto 7334; o *Sermo* 2), *Sermones suppositii de Scripturis* (texto 7338: sermões 6 a 9 do Apêndice, Cesário), Guibert de Nogent *Moralia in Genesin* (10576, descartado: só leitura tropológica), Ruperto *De meditatione mortis* (10900), Bruno de Segni *Expositio in Pentateuchum* (21403, só alegoria), Hildegarda *Solutiones* (11564).
- Busca de frase no Corpus Corporum («advena sum et peregrinus», «spelunca duplici», «A Domino egressus est sermo» etc.).
- O `original` de cada achado foi extraído por script do texto guardado (`build.py`, trechos marcados por início e fim; cortes marcados com `[...]`; números de nota de Migne, glosas de Graciano e marcadores de coluna retirados; só se mudou a maiúscula inicial). **Não se conferiu contra a imagem da PL**: é o texto do Corpus Corporum.
- Antes de entregar: varredura de mesóclise e de pronomes contraídos na tradução; `grep -rF` do começo e do meio de cada `original` em `WT/conteudo/` (nenhum já publicado).

## Não comentam (ou não ajudam)

- Beda: não vai a Gn 24. Alcuíno, Isidoro, Hugo, Rábano: compilação (Rábano só repete Beda e Ambrósio).
- Ambrósio, *De Isaac et anima*: só aplica Gn 24,16.65 ao Cântico dos Cânticos (a alma), sem comentar o capítulo.
- Hilário, *Tract. Ps.* (24,63) e Gregório, *Mor.* (Gn 24,61.64: os camelos como gentios): só alusões alegóricas. Bernardo, sermão da oitava da Assunção (Gn 24,15-20: Maria que dá de beber aos camelos): metáfora mariana, sem comentar o versículo.
- Jerônimo, *Adv. Iovin.* I (Gn 24,43: «alma»): só repete a *Quaest. hebr.*
- **Não consultados**: Crisóstomo (gregos); Zenão e Crisólogo (não têm sermão sobre Rebeca no cache); Agostinho, *Serm.* sobre Rebeca; Quodvultdeus.

## Sobre outros capítulos (para o `proximos.md`)

- Ambrósio, *De Abraham* I, 9, §§ 81–83 (o servo mais velho e a «coxa» = a geração de Cristo, Gl 3,16), 87–88 (Rebeca e a samaritana, Jo 4), 90–92 (os vasos de ouro e prata; Rebeca consultada só sobre a data da partida), 94 (o servo = um apóstolo); *De virginibus* III, 3, 10 (o véu de Rebeca; «Rebecca velamen accepit ne prius videretur quam jungeretur»).
- Gn 25: Ambrósio, *De Isaac et anima* (25,22-23, os gêmeos) e *De Iacob* I; Jerônimo, *Quaest. hebr.* Gn 25,... (em `cc_7160`).

## Autores novos

- **São Cesário de Arles** (c. 470–542), bispo de Arles, pregador; «sobre»: «bispo de Arles (c. 470–542), autor de sermões ao povo»; **não oriental**. Entra por sermões que na PL 39 correm no Apêndice de Agostinho (Sermões 6, 8 e 9 do Apêndice; a numeração de Morin, CCSL 103, 84–87, **não foi conferida**). `autor_id`: `cesario-de-arles`.
- Os demais já estão em `ferramentas/autores.json` (Agostinho, Ambrósio, Jerônimo, Beda, Zenão de Verona, Gregório Magno, Bernardo, Ruperto de Deutz e «Sermão antigo atribuído a Santo Agostinho (Apêndice)», este para o Sermão 7). Os `autor_id` seguem o padrão de `019/achados-latinos.json`.

## Problemas e cuidados

- Sermões do Apêndice de Agostinho (Cesário): atribuição a conferir antes de publicar; o Sermão 7 ficou como «sermão antigo atribuído».
- Texto de Zenão: a numeração «Tratado 12» é a da PL 11 (a ed. Löfstedt, CCSL 22, numera de outro modo: conferir antes de citar).
- Moralia (PL 76) vem do Corpus Corporum com quebras de linha irregulares; Hom. Ez., Zenão e Bernardo idem: sem conferência na imagem.
