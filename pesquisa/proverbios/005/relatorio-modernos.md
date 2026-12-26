# Relatório do grupo modernos: Provérbios 5

Pr 5: 10 achados (meta 10 a 12); nenhum para 5,3-14 (trecho 1): só há comentário limpo da mulher estranha em Lápide (p. 94-95, não lido) e Hugo (?) sobre a Babilônia do Apocalipse, que não serve.

## O que entrou

- 15-19: Cornélio a Lápide, Comentário a Pr 5,15-19, p. 100: Lápide lê «bebe a água da tua cisterna» como parábola: ama a esposa e alegra-te com ela, e assim a libido é apagada, porque Deus deu ao matrimônio a sua graça.
- 18-19: Guilherme Peraldo, De erud. princ., livro 5, cap. 29 (sobre Pr 5,19): Peraldo aplica «corça amável e gazela graciosa» ao amor do marido pela esposa, que deve honrá-la como companheira, com temperança e bondade, e ao filho agradecido.
- 19-20: Dionísio, o Cartuxo, Enarratio, Elucidatio cap. 5, sobre 5,19-20 (f. 28): Dionísio diz que o deleite do amor conjugal é lícito dentro do matrimônio e que Salomão o louva para afastar do adultério.
- 21-22: Dionísio, o Cartuxo, Enarratio, Elucidatio cap. 5, sobre 5,21-22 (f. 28): Dionísio mostra em Pr 5,21-22 o motivo do temor, Deus que vê tudo, e a consequência do pecado: o cativeiro do demônio, em que o pecador perde a liberdade da graça.
- 21: Cornélio a Lápide, Comentário a Pr 5,21, p. 106: Lápide vê em Pr 5,21 a razão mais eficaz contra a fornicação: os que buscam o escuro para pecar são vistos claramente por Deus, que pesa todos os seus passos.
- 22: Aldobrandino de Cavalcanti, Sermão 10, parte 1 (sobre Mt 11,2, com Pr 5,22): Aldobrandino distingue três acorrentados: o justo, preso pelos preceitos, o ímpio, de Pr 5,22, preso pelos pecados (soberba, avareza, luxúria, má língua), e o condenado, preso pelos tormentos.
- 22: Cornélio a Lápide, Comentário a Pr 5,22, p. 106: Lápide enumera o que são as cordas do pecado: a mancha, a culpa, a servidão ao demônio, o hábito que quase obriga e o encadeamento de um pecado a outro.
- 22: Guilherme Peraldo, De erud. princ., livro 5, cap. 6 (sobre Pr 5,22): Peraldo cita Pr 5,22 para mostrar o mau costume como corrente de ferro: o pecador se prende pelo próprio ato e se entrega ao demônio, e deixar o costume é difícil porque é como uma segunda natureza.
- 22: São Tomás de Aquino, Super Iob, cap. 18 (sobre Jó 18,8-9, com Pr 5,22): Tomás explica Pr 5,22 pela imagem da rede: quem entra no pecado por vontade própria se prepara para ser apanhado, e as malhas da rede são os muitos modos de pecar.
- 22: São Tomás de Aquino, III, q. 84, a. 3, resp. (sobre Pr 5,22): Tomás tira de Pr 5,22 a razão de ser da fórmula da confissão: se os pecados são vínculos, o sacerdote os desfaz ao dizer «eu te absolvo».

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
