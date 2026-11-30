# Relatório do grupo latinos: Gênesis 23

Entregues **6** achados em `achados-latinos.json` (mesma pasta).

## O que entrou

- `ambrosio-abr-1-80-nao-ficar-preso-aos-mortos` — Santo Ambrósio, I, 9, 80 (trecho 1, vv. 2,3,4,9): O texto mostra a morte da esposa, o pranto do marido e o dever da sepultura: não ficar preso aos mortos, mas dar-lhes o que se deve, e pagar o sepulcro para ter túmulos próprios.
- `agostinho-quaest-hept-1-61-adorar-o-povo-da-terra` — Santo Agostinho, I, q. 61 (trecho 1, vv. 7,12): Abraão pode inclinar-se diante dos filhos de Het sem faltar ao mandamento: o serviço de adoração (latria) só se deve a Deus, e a Escritura não diz «só a Deus adorarás».
- `agostinho-civ-16-32-primeira-posse-da-terra` — Santo Agostinho, XVI, 32 (trecho 1, vv. 1,17,18,19,20): Abraão compra o campo para sepultar a esposa e, segundo o relato de Estêvão, só então começa a ser possuidor naquela terra.
- `jeronimo-qhebr-23-16-efron-e-efran` — São Jerônimo, Gn 23,16 (trecho 1, vv. 16): No hebraico o nome «Efron» perde uma letra depois que ele aceita o dinheiro: a Escritura insinua que não era de virtude perfeita quem pôde vender memórias de mortos.
- `ruperto-in-gen-6-36-a-compra-que-garante-a-terra` — Ruperto de Deutz, VI, 36 (trecho 1, vv. 17,18,19,20): A compra de Macpela, diante de testemunhas, deu ao povo de Abraão um direito legítimo sobre a terra, reconhecido também pelos homens e não só por Deus.
- `ruperto-med-mortis-8-abraao-chora-sara` — Ruperto de Deutz, cap. 8 (trecho 1, vv. 2,3): Abraão é o primeiro de quem a Escritura conta que chorou os mortos e cuidou da sepultura: no cuidado, a fé na ressurreição; no pranto, a consciência da morte.

## Como se procurou

- Partiu-se de `BASE.md` e dos textos de `base/` do capítulo (Agostinho, Ambrósio, Jerônimo, Beda, Ruperto, Rábano, Alcuíno, Isidoro, Hugo) e dos `_ausentes-latinos.md`.
- Varredura dos textos já guardados em `PRINC/pesquisa/cache/genesis/latinos/` (Corpus Corporum: Zenão, Crisólogo, Leão, Máximo, Gregório, Hilário, Bernardo, Ambrósio inteiro, Jerônimo, Cipriano, Tertuliano, etc.) pelas notas de Migne («Gen. XXI…XXIV») e por palavras-chave (script `~/.cache/taioe-cont-gn20-24/latinos/lat.py`).
- Baixados, um de cada vez, para `PRINC/pesquisa/cache/genesis20-24/latinos/`: *Sermones de Scripturis* (Agostinho, texto 7334; o *Sermo* 2), *Sermones suppositii de Scripturis* (texto 7338: sermões 6 a 9 do Apêndice, Cesário), Guibert de Nogent *Moralia in Genesin* (10576, descartado: só leitura tropológica), Ruperto *De meditatione mortis* (10900), Bruno de Segni *Expositio in Pentateuchum* (21403, só alegoria), Hildegarda *Solutiones* (11564).
- Busca de frase no Corpus Corporum («advena sum et peregrinus», «spelunca duplici», «A Domino egressus est sermo» etc.).
- O `original` de cada achado foi extraído por script do texto guardado (`build.py`, trechos marcados por início e fim; cortes marcados com `[...]`; números de nota de Migne, glosas de Graciano e marcadores de coluna retirados; só se mudou a maiúscula inicial). **Não se conferiu contra a imagem da PL**: é o texto do Corpus Corporum.
- Antes de entregar: varredura de mesóclise e de pronomes contraídos na tradução; `grep -rF` do começo e do meio de cada `original` em `WT/conteudo/` (nenhum já publicado).

## Não comentam (ou não ajudam)

- Ambrósio, *De excessu Satyri*, *De bono mortis* (o luto): só citações gerais; *De Abraham* I, 9, § 80 é o único comentário de Ambrósio a Gn 23. Agostinho, *De cura pro mortuis gerenda*: **não consultado** (não foi baixado; é o texto natural para a sepultura de Sara).
- Beda: não vai a Gn 23. Hildegarda, *Solutiones* X (a caverna dupla como a lei antiga e a nova) e Bruno de Segni (idem): alegoria.
- Alcuíno, Isidoro, Hugo, Rábano: compilação.

## Sobre outros capítulos (para o `proximos.md`)

- Gn 24: ver relatório de Gn 24.
- A caverna de Macpela como túmulo de Adão e dos três patriarcas (Jerônimo, *Quaest. hebr.* Gn 23,2; Ruperto VI, 35): útil se o site trouxer comentário a Gn 49,29-32.

## Autores novos

- **São Cesário de Arles** (c. 470–542), bispo de Arles, pregador; «sobre»: «bispo de Arles (c. 470–542), autor de sermões ao povo»; **não oriental**. Entra por sermões que na PL 39 correm no Apêndice de Agostinho (Sermões 6, 8 e 9 do Apêndice; a numeração de Morin, CCSL 103, 84–87, **não foi conferida**). `autor_id`: `cesario-de-arles`.
- Os demais já estão em `ferramentas/autores.json` (Agostinho, Ambrósio, Jerônimo, Beda, Zenão de Verona, Gregório Magno, Bernardo, Ruperto de Deutz e «Sermão antigo atribuído a Santo Agostinho (Apêndice)», este para o Sermão 7). Os `autor_id` seguem o padrão de `019/achados-latinos.json`.

## Problemas e cuidados

- Sermões do Apêndice de Agostinho (Cesário): atribuição a conferir antes de publicar; o Sermão 7 ficou como «sermão antigo atribuído».
- Texto de Zenão: a numeração «Tratado 12» é a da PL 11 (a ed. Löfstedt, CCSL 22, numera de outro modo: conferir antes de citar).
- Moralia (PL 76) vem do Corpus Corporum com quebras de linha irregulares; Hom. Ez., Zenão e Bernardo idem: sem conferência na imagem.
