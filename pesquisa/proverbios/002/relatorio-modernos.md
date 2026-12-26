# Relatório do grupo modernos: Provérbios 2

Pr 2: 10 achados (meta 10 a 12).

## O que entrou

- 1-4: Dionísio, o Cartuxo, Enarratio, Expositio cap. 2, sobre 2,1-4 (f. 11): Dionísio mostra como se procura a sabedoria de Pr 2,1-4: guardar a palavra no fundo do coração e cumpri-la em público, vir com humildade, invocá-la na oração e buscá-la sem saciedade, como o cobiçoso busca a prata.
- 4: Cornélio a Lápide, Comentário a Pr 2,4, p. 44: Lápide compara a sabedoria a um tesouro: oculto, buscado com avidez e achado com esforço, e quem a procura sem cessar acaba por encontrá-la.
- 4-5: São Tomás de Aquino, Super Io., cap. 5, lição 6 (sobre Jo 5,39, com Pr 2,4): Tomás cita Pr 2,4 para explicar «esquadrinhai as Escrituras»: a fé de Cristo está no fundo do Antigo Testamento, como tesouro que se cava, e quem procura com esforço encontra.
- 5: Cornélio a Lápide, Comentário a Pr 2,5, p. 44: Lápide explica o temor do Senhor de Pr 2,5: com Caetano, saber discernir o que é de temer, o pecado e o juízo, do que os mundanos temem em vão; ou, como temor servil, começo da sabedoria.
- 14: Aldobrandino de Cavalcanti, Sermão 67, parte 1 (sobre Jo 16,20, com Pr 2,14): Aldobrandino mostra a tolice da alegria dos mundanos, que se alegram no tempo de chorar, no vale de lágrimas e no mal que fazem, segundo Pr 2,14.
- 14: São Tomás de Aquino, II-II, q. 156, a. 3, resp. (sobre Pr 2,14): Tomás explica Pr 2,14 pelo hábito: quem peca por hábito já não se arrepende, mas se alegra do que fez, porque o pecado se tornou conatural; é muito pior que quem peca por paixão.
- 16-19: Dionísio, o Cartuxo, Enarratio, Elucidatio cap. 2, sobre 2,16-19 (f. 14): Dionísio rejeita ler a mulher estranha de Pr 2,16-17 como idolatria e a entende como a falsa doutrina que seduz com palavras brandas, e de que quase não se volta.
- 16-17: Cornélio a Lápide, Comentário a Pr 2,16-17, p. 49: Lápide lê a mulher estranha em três sentidos, o adultério, a heresia que corrompe a fé e a concupiscência, e ensina que a sabedoria se vence fugindo, e não lutando de frente.
- 16-17: São Tomás de Aquino, Collationes de decem praeceptis, a. 8 (sobre Pr 2,17): Tomás lê o «abandonou o companheiro da sua juventude» como traição conjugal e quebra da aliança de Deus: o adultério é infidelidade ao marido e profanação do sacramento.
- 20-22: Dionísio, o Cartuxo, Enarratio, Elucidatio cap. 2, sobre 2,21-22 (f. 14): Dionísio lê a terra de Pr 2,21-22 em três sentidos, a Igreja na terra e no céu, o corpo sujeito à razão e a terra de Israel, e vê no exílio dos ímpios a perda de ser membros de Cristo.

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
