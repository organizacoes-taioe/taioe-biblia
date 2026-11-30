# Relatório do grupo latinos: Gênesis 20

Entregues **6** achados em `achados-latinos.json` (mesma pasta).

## O que entrou

- `ambrosio-abr-1-59-o-leito-guardado-por-deus` — Santo Ambrósio, I, 7, 59 (trecho 1, vv. 3,4,5,6): Deus avisa Abimelec em sonho: o adultério é punido com a morte e é pecado contra o próprio Deus, que guarda o leito conjugal; por isso o impediu de tocar em Sara.
- `ambrosio-abr-1-60-abimelec-e-fara` — Santo Ambrósio, I, 7, 60 (trecho 1, vv. 6,14,16): Abimelec não foi castigado como o faraó: Deus, que julga o coração, o achou íntegro, e ele logo obedeceu, devolveu Sara e pagou o «dote do pudor».
- `agostinho-quaest-hept-1-49-pecar-contra-deus` — Santo Agostinho, I, q. 49 (trecho 1, vv. 6): Pecados que os homens tomam por leves, como os da carne, são pecados contra Deus; e «tu morrerás» é uma advertência que se faz para que se evite o pecado.
- `agostinho-civ-16-30-soror-mea-est` — Santo Agostinho, XVI, 30 (trecho 1, vv. 2,12): Abraão repete a atitude do Egito, e Sara lhe é devolvida intacta; ele explica ao rei o seu medo e a verdade do que disse: era irmã por parte de pai.
- `beda-hex-20-o-temor-de-deus-de-abimelec` — São Beda, o Venerável, Gn 20,4-6 (trecho 1, vv. 4,5,6,11): Abimelec parece conhecer e praticar o culto verdadeiro: Deus o corrige e ele responde com humildade; não admira, pois havia então incircuncisos que serviam a Deus fielmente.
- `ruperto-in-gen-6-16-dedi-fratri-tuo` — Ruperto de Deutz, VI, 16 (trecho 1, vv. 16): Abimelec diz a Sara, com ironia, que deu a prata ao «irmão» dela, e a lembra de que de nada serviu esconder o marido sob esse nome: Deus a tinha desmentido.

## Como se procurou

- Partiu-se de `BASE.md` e dos textos de `base/` do capítulo (Agostinho, Ambrósio, Jerônimo, Beda, Ruperto, Rábano, Alcuíno, Isidoro, Hugo) e dos `_ausentes-latinos.md`.
- Varredura dos textos já guardados em `PRINC/pesquisa/cache/genesis/latinos/` (Corpus Corporum: Zenão, Crisólogo, Leão, Máximo, Gregório, Hilário, Bernardo, Ambrósio inteiro, Jerônimo, Cipriano, Tertuliano, etc.) pelas notas de Migne («Gen. XXI…XXIV») e por palavras-chave (script `~/.cache/taioe-cont-gn20-24/latinos/lat.py`).
- Baixados, um de cada vez, para `PRINC/pesquisa/cache/genesis20-24/latinos/`: *Sermones de Scripturis* (Agostinho, texto 7334; o *Sermo* 2), *Sermones suppositii de Scripturis* (texto 7338: sermões 6 a 9 do Apêndice, Cesário), Guibert de Nogent *Moralia in Genesin* (10576, descartado: só leitura tropológica), Ruperto *De meditatione mortis* (10900), Bruno de Segni *Expositio in Pentateuchum* (21403, só alegoria), Hildegarda *Solutiones* (11564).
- Busca de frase no Corpus Corporum («advena sum et peregrinus», «spelunca duplici», «A Domino egressus est sermo» etc.).
- O `original` de cada achado foi extraído por script do texto guardado (`build.py`, trechos marcados por início e fim; cortes marcados com `[...]`; números de nota de Migne, glosas de Graciano e marcadores de coluna retirados; só se mudou a maiúscula inicial). **Não se conferiu contra a imagem da PL**: é o texto do Corpus Corporum.
- Antes de entregar: varredura de mesóclise e de pronomes contraídos na tradução; `grep -rF` do começo e do meio de cada `original` em `WT/conteudo/` (nenhum já publicado).

## Não comentam (ou não ajudam)

- Jerônimo, *Quaest. hebr.* Gn 20,12 («soror mea… filia patris»): só repete Agostinho (*Civ.* XVI, 30) e entra por ele; Hugo de São Vítor (*Adnotationes*): hesita entre quatro explicações do «filha do meu pai», sem escolher; Alcuíno, Isidoro, Rábano: só compilação de Agostinho e Beda, alegoria dos nomes.
- Beda: o resto do comentário a Gn 20 é leitura alegórica da Igreja e do Anticristo; só o trecho do temor de Deus de Abimelec entrou.
- Agostinho, *Quaest.* I, 48 (a beleza de Sara na velhice): uma linha, absorvida em *Civ.* XVI, 30.
- Agostinho, *Contra mendacium*, *Contra Faustum* XXII (a mentira de Abraão) e Crisóstomo hom. 45: **não consultados** (Agostinho contra Fausto não foi baixado; Crisóstomo é do grupo gregos).

## Sobre outros capítulos (para o `proximos.md`)

- Gn 12: Ambrósio, *De Abraham* I, 2 (a primeira «irmã»), em `base/`; a pergunta de Ambrósio I, 7, 60 (por que o faraó foi castigado e Abimelec não) liga Gn 12 e Gn 20.

## Autores novos

- **São Cesário de Arles** (c. 470–542), bispo de Arles, pregador; «sobre»: «bispo de Arles (c. 470–542), autor de sermões ao povo»; **não oriental**. Entra por sermões que na PL 39 correm no Apêndice de Agostinho (Sermões 6, 8 e 9 do Apêndice; a numeração de Morin, CCSL 103, 84–87, **não foi conferida**). `autor_id`: `cesario-de-arles`.
- Os demais já estão em `ferramentas/autores.json` (Agostinho, Ambrósio, Jerônimo, Beda, Zenão de Verona, Gregório Magno, Bernardo, Ruperto de Deutz e «Sermão antigo atribuído a Santo Agostinho (Apêndice)», este para o Sermão 7). Os `autor_id` seguem o padrão de `019/achados-latinos.json`.

## Problemas e cuidados

- Sermões do Apêndice de Agostinho (Cesário): atribuição a conferir antes de publicar; o Sermão 7 ficou como «sermão antigo atribuído».
- Texto de Zenão: a numeração «Tratado 12» é a da PL 11 (a ed. Löfstedt, CCSL 22, numera de outro modo: conferir antes de citar).
- Moralia (PL 76) vem do Corpus Corporum com quebras de linha irregulares; Hom. Ez., Zenão e Bernardo idem: sem conferência na imagem.
