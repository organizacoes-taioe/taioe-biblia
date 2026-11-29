# Josué 1: relatório do grupo latinos (até o séc. XII)

17 achados em `achados-latinos.json` (trecho 1: 12; trecho 2: 3; trecho 3: 2). Nenhum autor passa de 3 (18%).
Textos conferidos no Corpus Corporum (PL de Migne e CSEL), baixados em `pesquisa/cache/josue/latinos/`; scripts em `~/.cache/taioe-js001/latinos/` (`busca.py`, `dl.py`, `ext.py`, `build.py`, `repet.py`).
Excertos tirados por script (`ext.py`), sem mão: `original` é a PL sem colunas e sem as notas de Migne; um número solto de página de Migne («94») foi tirado à mão em Ambrósio.
O teste de excerto repetido (8 palavras, 50%, igual ao do `conferir`) foi rodado contra todo o `conteudo/`: zero repetidos.

## O que entrou (uma linha cada)

Trecho 1 (vv. 1–9)
- `ambrosio-deoff-i-98-josue-companheiro-vira-sucessor`: Ambrósio, *De officiis* I, 98–99: Josué, ministro de Moisés na tenda; quem foi companheiro vira sucessor (v. 1).
- `ambrosio-ps39-9-josue-recebe-o-nome-e-o-poder-figura`: Ambrósio, *Explanatio* Sl 39 (Vulg.), 9: Josué recebe poder e nome de Jesus, mas é figura (vv. 1–2). CSEL 64.
- `agostinho-sermao352-4-moises-amigo-josue-jesus`: Agostinho, Sermão 352, 4: Moisés castigado continua amigo de Deus, que o propõe a Josué como modelo; promessa «como com Moisés» (vv. 1–2.5).
- `agostinho-qh-vi-1-moises-servo-de-deus-apesar-da-pena`: Agostinho, QH VI, 1: o castigo de Moisés não o tira do número dos vasos de honra (vv. 1.2.5).
- `pseudoagostinho-sermao-app34-1-2-justica-de-dar-a-terra`: Apêndice, Sermão 34, 1–2 (Cesário?): a justiça de dar a terra; a medida dos pecados dos cananeus (vv. 2–4).
- `pseudoagostinho-sermao-app34-3-4-a-terra-e-o-coracao`: o mesmo, 3–4: a terra prometida é a alma; só Jesus, e não a Lei, a restitui (vv. 2–3).
- `jeronimo-ep129-4-5-terra-possuida-menor-que-a-prometida`: Jerônimo, Carta 129, 4–5: o que Israel possuiu de fato foi bem menos que as fronteiras prometidas (v. 4). Não cita Js 1,4 pelo versículo: descreve as mesmas fronteiras (Nm 34) e remete a Josué e Juízes. Relevância 2; o principal pode cortar.
- `ruperto-josue-vi-todo-lugar-que-o-pe-de-cristo-pisou`: Ruperto, cap. VI: todo lugar, coração e consciência que o pé de Cristo pisou é dele (v. 3).
- `haimo-hb13-5-promessa-feita-a-josue-vale-a-todo-eleito`: Haimo de Auxerre sobre Hb 13,5: a promessa a Josué vale para todo eleito (vv. 5–6). O comentário a Hebreus da PL 68 sob o nome de Primásio é o mesmo texto; usei o de Haimo (autor já cadastrado).
- `hipomnesticon-iii-24-josue-achou-graca-como-moises`: Hipomnésticon (pseudo-Agostinho): o «estarei contigo» é graça; Josué só tomou o lugar de Moisés por ter achado graça (v. 5). **Autor novo.**
- `cipriano-ep74-2-fazer-o-que-esta-escrito`: Cipriano, Carta 74, 2: Js 1,8 como ordem de fazer só o que está escrito (v. 8).
- `agobardo-contra-judicium-dei-3-sabedoria-por-leitura-assidua`: Agobardo, *Contra o juízo de Deus*: a sabedoria vem da oração e da leitura assídua; cita Js 1,7–8 (vv. 7–8).

Trecho 2 (vv. 10–11)
- `agostinho-qh-vi-2-os-tres-dias-eram-calculo-humano`: Agostinho, QH VI, 2: os «três dias» foram cálculo humano de Josué, corrigido pela providência (v. 11).
- `pseudoagostinho-sermao-app35-1-tres-dias-e-batismo`: Apêndice, Sermão 35, 1: provisões = fé na Trindade; Jordão = batismo (v. 11).
- `ruperto-josue-viii-passai-sem-peso-e-levai-provisoes`: Ruperto, cap. VIII: os chefes são os apóstolos; passar sem peso; as provisões são fé, esperança e caridade (vv. 10–11).

Trecho 3 (vv. 12–18)
- `isidoro-in-iosue-iv-as-duas-tribos-e-meia-ajudam`: Isidoro, *In Iosue* IV: as tribos que já têm a sua parte e combatem pelos irmãos (vv. 12–15). Vem de Orígenes H3, § 1 (o grupo gregos terá o original): dos dois, escolher um.
- `ruperto-josue-ix-ai-de-vos-se-nao-combaterdes`: Ruperto, cap. IX: quem já recebeu a sua parte deve combater pelos irmãos; «ai de vós se não pelejardes» (vv. 12–14).

## Como se procurou
- Partiu-se de `BASE.md` e `base/`. Não se refez Orígenes (grupo gregos).
- Busca por frase no Corpus Corporum (`fulltext_search.php`), com as formas da Vulgata e da Vetus Latina de cada versículo: v. 1 («ministrum Moysi», «successor Moysi»), v. 2, v. 3, v. 5 («non te deseram», «non dimittam nec derelinquam»), vv. 6–9 («confortare et esto robustus», «non recedat liber/volumen», «meditaberis in eo die ac nocte», «ad dexteram vel ad sinistram»), v. 11, vv. 12–18. O índice só acha a forma exata, então citações em Vetus Latina escapam.
- Baixados e lidos inteiros em busca de «Jesu Nave»/«Josue»: Cassiano (*Collationes*), Gregório (*Moralia*, *Hom. in Ez.*), Jerônimo (*Epistolae*), Bernardo (cartas e *Cant.*), Pedro Damião (cartas), Cassiodoro (*Salmos*), Agostinho (*En. in Ps.*, *Contra Faustum*, *Sermones*), Primásio, Haimo, Lactâncio.
- Rejeitados por serem cópia: Rábano (Orígenes H1–H3, Isidoro e Agostinho QH), pseudo-Beda, pseudo-Hugo (*Posteriores excerptiones*, resume Isidoro).
- Já publicados e por isso retirados do meu lote (o `conferir` os recusaria): Agostinho, Sermão 352, 4 (primeira metade) e *Contra Faustum* XVI, 19–20, em Nm 13; Jerônimo, Carta 129, 5 («repromissa, non tradita»), em Nm 34. Mantive só as partes que não se repetem.

## Quem não comenta (ou não serve)
- Hilário, *Tract. myst.* II: o OCR do CSEL 65 é ilegível («Hanb», «Hiesu»); **não conferi na imagem**, por isso nada dele entrou. Vale refazer com o volume impresso.
- Cassiano: só Js 7 (Acã), Js 2 (Raab) e Jz 3,1; nada de Js 1. Gregório Magno: só uma alusão passageira a Js 1,2 nos *Moralia* (livros I–XVI, PL 75, 925A), sem comentário.
- Tertuliano e Lourenço: já em Dt 31/Dt 3 (não repetidos). Agostinho, *Locutiones*: só gramática.
- Jerônimo: nenhum comentário a Js 1. O *Liber Josue* de Migne é só a Vulgata com variantes.
- Ratherius, *Praeloquia* (séc. X), e Bernardo, Cartas 238 e 393, usam «confortare et esto robustus» só como exortação a um papa ou bispo: sem comentário ao versículo; deixados de fora.
- Pedro Damião, Carta 81: «Josué, que fora ministro de Moisés, ao morrer este não recusa assumir o governo» (PL 144, 356B): uma frase, humildade e dever de aceitar o cargo; fica como pista para o v. 1/2 (PL 144, col. 355–356).
- Cassiodoro, *Salmos* 105 (106), 32: «Dicendo enim servus meus, gratiam in eo mansisse suae pietatis ostendit» (Moisés ainda «meu servo» após o castigo): mesma ideia de Agostinho QH VI, 1; não entrou.

## Autores novos
- **Autor antigo (Hipomnésticon, atribuído a Santo Agostinho)**, `hipomnesticon`, séc. V; «sobre»: «autor desconhecido; tratado contra os pelagianos em seis livros, transmitido entre as obras de Santo Agostinho (PL 45)»; ocidental. A numeração «III, 24» é a do livro mais próximo no texto do Corpus Corporum; confirmar no volume (PL 45, 1634).
- Os demais já estão em `autores.json`. O Apêndice de Agostinho foi posto com o nome já usado («Sermão antigo atribuído a Santo Agostinho (Apêndice)», `pseudo-agostinho`); o Cesário dos Sermões 34 e 35 segue sem conferência em Morin (CCSL 103).

## Para outros capítulos
- Js 2 (Raab): Ambrósio, *Explanatio* Sl 12 (CSEL 64, 4.24.2: «Raab meretrix... exploratores Iesu Naue»).
- Js 5 (facas de pedra, circuncisão): Cipriano, *Testimonia adversus Judaeos* II, 8 (PL 4, texto 21445); Lactâncio, *Inst.* IV, 17 (CSEL, texto 14943, § 12–15: Moisés mudou o nome, circuncisão de coração); Ambrósio, *Expositio ps. CXVIII* 18, 17 e *In Cant.* («Solve calceamentum»: Js 5,15); Jerônimo, *Adv. Iov.* I, 21 (já na base).
- Js 7: Ratramno de Corbie, *De praedestinatione* III (Js 7,12).
- Js 11,6: Hugo de Folieto, *De claustro animae* I, 6 («quem é do exército de Jesus, filho de Nun»).
- Js 10: Ambrósio, *De officiis* I, 99 («Stet sol, et staret sol»; Josué manda no céu como Moisés no mar).
- Hilário, *Tract. myst.* II: refazer no CSEL impresso para Js 1–6.
