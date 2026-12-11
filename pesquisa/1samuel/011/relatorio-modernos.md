# Relatório modernos: 1 Sm 11

7 achados em `achados-modernos.json` (meta 8 a 12).

Faltaram 1 a 5 achados: a regra é poucos e bons; quase não há santo moderno nem papa que comente 1 Sm 11.

## O que entrou

- `hugo-sao-caro-apoc-3-18-o-olho-direito-de-jabes` (trecho 1, vv. 2; Hugo de São Caro (Hugo de Saint-Cher), Comentário ao Apocalipse; relevância 3): Hugo de São Caro lê o «olho direito» de Naás como o olho do amor, o afeto, que o Diabo mais procura cegar; o colírio é a boa obra e a penitência.
- `hugo-sao-caro-apoc-12-amanha-quando-o-sol-aquecer` (trecho 1, vv. 9; Hugo de São Caro (Hugo de Saint-Cher), Comentário ao Apocalipse; relevância 2): Hugo de São Caro aplica a promessa de Saul aos de Jabes («amanhã, quando o sol aquecer, tereis a salvação») a Cristo, o sol que salva e não tem ocaso.
- `newman-oxford-9-saul-do-campo-e-a-clemencia` (trecho 1, vv. 5,6,7,13; São John Henry Newman, Sermões universitários de Oxford; relevância 2): Newman admira a firmeza de Saul ao salvar Jabes, mas avisa que tal grandeza pode andar junto com uma estranheza de espírito que depois se mostra.
- `newman-pps-iii-3-virtude-natural-desgasta` (trecho 2, vv. 12,13; São John Henry Newman, Sermões paroquiais e simples; relevância 2): Newman contrasta a paciência e a clemência do jovem Saul com a dureza do rei velho: a virtude só da natureza, sem princípio religioso, se desgasta.
- `salimbene-cronica-saul-seguia-os-bois-humildade` (trecho 1, vv. 5; Salimbene de Adam, Crônica; relevância 2): Salimbene tira da cena de Saul que volta do campo atrás dos bois a lição de que a humildade conservada no poder torna o governante mais digno de honra.
- `antonio-s22-2-pent-9-o-olho-direito-e-a-ira-de-saul` (trecho 1, vv. 2,6,7; Santo Antônio de Pádua, Sermão do domingo II depois de Pentecostes; relevância 3): Antônio lê o olho direito que Naás quer arrancar como o discernimento, que o diabo ataca para deixar o amor do mundo; e a ira de Saul, movida pelo Espírito, como a contrição que se volta contra os pecados.
- `antonio-s1-septuagesima-16-saul-na-vigilia-da-manha` (trecho 1, vv. 11; Santo Antônio de Pádua, Sermão do domingo da Septuagésima; relevância 2): Antônio vê na investida de Saul «na vigília da manhã» a contrição do penitente, que deve atacar os movimentos da carne até que o fervor da graça aqueça a mente.

## Como se procurou

Busca: `base/` do capítulo (Tomás, Lápide, Caetano, Dionísio, liturgia); Corpus Corporum (frases da Vulgata, só autores de 1230 em diante: Tomás, Salimbene, Marulo, Inocêncio III, Megenberg); varredura completa de Tomás no Corpus Thomisticum (434 páginas, referências «I Reg. XI» e «1 Reg. 11»); sermões de Antônio de Pádua (texto latino já baixado em `cache/numeros20-modernos/antonio`); varredura de 263 sermões de Newman (newmanreader.org) por nomes (Saul, Samuel, Jônatas, Agag, Naás, Jabes, Guilgal); varredura das 20 tomos da edição de Annecy de Francisco de Sales (archive.org, OCR); vatican.va e WebSearch (papas, Catecismo, Escrivá).

## Quem não comenta / não entrou

Não entraram: Marulo V, 2 (a clemência de Saul vitorioso): já publicado em 1 Sm 10 (excerto repetido, o `conferir` recusaria). Caetano e Dionísio Cartuxo: OCR do séc. XVI inutilizável. Lápide: OCR ruim (`base/lapide-…`), sem leitura segura. Hugo de São Caro, Apoc 9 (Naás = serpente = Anticristo, olho direito = a verdadeira sabedoria, olho esquerdo = a astúcia do mundo): confuso e muito hipotético, só pista. Tomás, *Super Ps 19* cita 11,9 («amanhã, quando o sol aquecer») sem comentar. Papas, Catecismo, Escrivá: 1 Sm 11 não é lido na liturgia e não achei texto que o comente.

## Pistas para outros capítulos

Antônio de Pádua, sermões 21 (domingo I depois de Pentecostes) e 22 (domingo II): Saul e a pitonisa de Endor (1 Sm 28); Sales, carta de 1604 e sermões: Saul que adora a alma de Samuel (cap. 28). Newman, *Sermons on Subjects of the Day* 11: Saul que profetiza entre os profetas (cap. 10 e 19).

## Autores novos

- **Hugo de São Caro (Hugo de Saint-Cher)**, c. 1195–1263, dominicano, cardeal, comentador de toda a Bíblia; `autor_id` `hugo-de-sao-caro`; não oriental. As frases citadas vêm de um *Super Apocalypsim* que o Corpus Thomisticum dá como «Hugo de Sancto Charo (?)» (atribuição incerta). Cadastrar em `autores.json`.
- **Salimbene de Adam**, 1221–c. 1288, frade franciscano, cronista de Parma, autor da *Cronica*; `autor_id` `salimbene-de-adam`; não oriental. Cadastrar em `autores.json`.

## Direitos e conferência

- Papas: `citação curta` (duas ou três frases), com a nota de que são resumos do *L’Osservatore Romano*. Escrivá: autorizado pelo Opus Dei, com o link do escriva.org. Megenberg e Salimbene (edições críticas modernas do Corpus Corporum): `citação curta`. Os demais, domínio público (Tomás: texto do Corpus Thomisticum).
- Francisco de Sales: o `original` vem do OCR do archive.org (edição de Annecy), **corrigido à mão** nas palavras que o OCR estropiou («Saül», «Philistins») e sem as notas marginais que o OCR enfia no meio das frases; **não conferi a página na imagem** (dito em `nota`).
- Newman: o `original` é o texto de newmanreader.org, sem os números de página «{n}» do site.
- `grep -rlF` da primeira frase de cada trecho do `original` em `WT/conteudo/` e comparação com o que a pesquisa já publicou: nenhum excerto repetido; os que repetiam saíram (ver acima). Conferido por script o que o `conferir` verifica nas traduções (mesóclise, pronome contraído, uso europeu): nada.
