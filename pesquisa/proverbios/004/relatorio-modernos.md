# Relatório do grupo modernos: Provérbios 4

Pr 4: 12 achados (meta 12 a 14).

## O que entrou

- 11-13: Aldobrandino de Cavalcanti, Sermão 137, parte 1 (sobre Pr 4,11-12): Aldobrandino mostra o caminho da sabedoria como estreito no começo e espaçoso com o costume, ao passo que o mau tropeça no meio da carreira.
- 11-12: São Tomás de Aquino, Super Heb., cap. 4, lição 2 (sobre Hb 4,11, com Pr 4,11-12): Tomás distingue a pressa que precipita e faz tropeçar da pressa virtuosa de executar depressa o que foi bem pensado: é a que permite correr sem tropeçar.
- 16-17: Dionísio, o Cartuxo, Enarratio, Elucidatio cap. 4, sobre 4,16 (f. 24): Dionísio explica por que os ímpios «não dormem» sem fazer o mal: o mau hábito é segunda natureza e prende a alma como uma pedra de túmulo, mas a graça pode quebrá-lo.
- 18: Cornélio a Lápide, Comentário a Pr 4,18, p. 83: Lápide compara o justo à aurora: recebe a luz de Cristo, cresce aos poucos até o dia pleno, afasta as trevas dos vícios e ilumina os outros.
- 18-19: São Tomás de Aquino, Super Philip., prólogo (sobre Pr 4,18-19): Tomás descreve a vereda dos justos de Pr 4,18 por três traços, estreita, luminosa e sempre crescente até o dia da glória, e a contrapõe ao caminho largo e escuro dos ímpios.
- 18: São Tomás de Aquino, I-II, q. 114, a. 8, resp. (sobre Pr 4,18): Tomás lê o crescer da luz em Pr 4,18 como o aumento da graça e da caridade, que o justo merece, até o dia pleno da glória.
- 19: Nicolau de Gorran, In VII epist. can., parte 4, cap. 2 (sobre 1Jo 2,11, com Pr 4,19): Gorran explica por que os ímpios não sabem em que tropeçam: as trevas do erro e do pecado cegam a inteligência e o afeto, e a pessoa não conhece a verdade nem deseja o bem.
- 21: Cornélio a Lápide, Comentário a Pr 4,21, p. 85: Lápide entende os olhos de Pr 4,21 como os do corpo, da mente e da vontade, que devem ter sempre diante de si a palavra, amada como coisa preciosa no centro do coração.
- 23: Dionísio, o Cartuxo, Enarratio, Elucidatio cap. 4, sobre 4,23 (f. 24): Dionísio manda guardar o coração de todo pensamento e afeto mau, porque dele depende a vida da graça, como do coração do corpo a vida natural, pondo o temor de Deus como porteiro.
- 23: Cornélio a Lápide, Comentário a Pr 4,23, pp. 85-86: Lápide manda guardar o coração com mais cuidado do que se guardam os bens e a família, e como sentinela, em cada vigília do dia e da noite.
- 23: Guilherme Peraldo, De erud. princ., livro 7, cap. 2 (sobre Pr 4,23): Peraldo ensina a guardar o coração armando-se com a palavra de Deus, o exemplo de Cristo e a ocupação em boas obras.
- 23: São Tomás de Aquino, Super Philip., cap. 4, lição 1 (sobre Fl 4,7, com Pr 4,23): Tomás entende o «coração» a guardar como os afetos, protegidos do mal pela caridade de Cristo, ao lado da inteligência, guardada na verdade pela fé.

## Como se procurou

- Pedido e `BASE.md` do capítulo; depois varredura de todo o Corpus Thomisticum (657 páginas, citações «Prov. I a V», em todas as obras, não só a Suma): os resultados estão em `~/.cache/taioe-cont-pr1-5/modernos/rows.json` (script `scan.py`). Dali vieram Tomás e os dominicanos do mesmo corpus (Aldobrandino de Cavalcanti, Nicolau de Gorran, Guilherme Peraldo, Hugo de São Caro atribuído).
- Lápide (t. III, ed. Viviès 1854) e Dionísio Cartuxo (Colônia 1555) **lidos na imagem da página** (archive.org `bub_gb_c_zard4mK88C`, páginas n+3; `ARes21116`), porque o OCR de `base/` mistura as colunas e troca letras; o `original` foi transcrito da imagem, com as abreviaturas e as ligaduras («æ», «œ») desfeitas e a ortografia normalizada (ſ→s, u/v, j/i).
- Tomás e os outros do Corpus Thomisticum: texto digital de R. Busa, extraído por script (letra por letra); Tomás comenta a Vulgata, e só entraram trechos que valem também para o hebraico.
- Corpus Corporum: não tentado (a pré-pesquisa dizia fora do ar).

## Quem não comenta ou não serviu

- Papas, Catecismo, Escrivá: nenhum comentário de Pr 1–5 achado (só remissões, como Francisco, *Amoris laetitia* 17, a Pr 3,11-12 e *Laudato si'* a Pr 3,19; o índice do escriva.org tem só Pr 2,8, em *Cartas II*). A busca na web por Bento XVI, João Paulo II e Francisco sobre Pr 3,5, 3,11-12, 4,18 e 4,23 não achou nada além de remissões.
- Hugo de São Caro (*Postilla in Proverbia*), Caetano, Lira/Glosa e Bossuet: OCR ruim ou notas curtas demais; não entraram (Hugo entra só pelo *Super Apocalypsim*, atribuído; Caetano aparece apenas citado por Lápide em 2,5). Salônio e Beda ficam para o grupo antigo.
- Sales, Teresa, João da Cruz, Ligório, Belarmino, Bossuet (sermões), Newman, Cura d'Ars e Teresinha: não houve tempo de varrer; fica como pista.
- Os dominicanos do Corpus Thomisticum (Aldobrandino, Gorran, Peraldo) são autores novos para o `autores.json`: ver o relatório do Pr 3.

## Pistas para Pr 6–31

- A varredura do Corpus Thomisticum pode ser refeita para outros capítulos mudando a expressão regular em `scan.py` (já baixa e lê as 657 páginas em cerca de 20 minutos).
