# Relatório do grupo latinos: Gênesis 6

12 achados em `achados-latinos.json`, pesquisador do grupo **latinos** (até o séc. XII), lote Gn 5–9.

## O que entrou

- (trecho 1, v. 1,2; rel. 3) **Santo Agostinho**, A cidade de Deus (De civitate Dei), XV, 22: Os filhos de Deus caíram por amar um bem menor, a beleza, antes do bem maior, Deus: o pecado é amor fora da ordem.
- (trecho 1, v. 3; rel. 3) **São Jerônimo**, Questões hebraicas sobre o Gênesis (Quaestiones hebraicae in Genesim), Gn 6,3: Os cento e vinte anos não são a duração da vida humana, mas o prazo de penitência dado à geração do dilúvio, sinal da clemência de Deus.
- (trecho 1, v. 3; rel. 2) **Santo Ambrósio**, Noé e a arca (De Noe et arca), 7: O Espírito é dado aos homens, mas não permanece neles porque a carne resiste à disciplina; só em Cristo ele permanece.
- (trecho 2, v. 6,7; rel. 3) **Santo Agostinho**, Oitenta e três questões diversas (De diversis quaestionibus octoginta tribus), q. 52 («Pesa-me ter feito o homem»): A Escritura chama «arrependimento» o que, para Deus, é providência imutável, porque fala na linguagem que o homem entende.
- (trecho 2, v. 6,7; rel. 2) **Ruperto de Deutz**, A Santíssima Trindade e as suas obras (De Trinitate et operibus eius): Gênesis, IV, 15: Deus pronuncia o castigo como quem dá à luz com dor: a piedade sofre, mas a justiça corta o mal pela raiz.
- (trecho 3, v. 9; rel. 2) **São Jerônimo**, Questões hebraicas sobre o Gênesis (Quaestiones hebraicae in Genesim), Gn 6,9: Noé foi justo não pela justiça perfeita, mas pela medida da sua geração; e andar com Deus é seguir os seus passos.
- (trecho 3, v. 9,13; rel. 2) **Ruperto de Deutz**, A Santíssima Trindade e as suas obras (De Trinitate et operibus eius): Gênesis, IV, 16: Andar com Deus no meio da corrupção geral é a prova da virtude de Noé; o dilúvio é o golpe com que Deus corrige o mundo como a um menino.
- (trecho 3, v. 14,22; rel. 3) **São Zenão de Verona**, Tratados (Tractatus): Sobre a paciência, I, 6 (De patientia), 4: Noé construiu a arca sem pressa nem presunção e esperou a ordem de Deus para entrar e para fechar a porta.
- (trecho 3, v. 14,22; rel. 3) **São Máximo de Turim**, Sermões (Sermones): Sobre a Quaresma, VI, Sermão 20: Noé não pregou com palavras escritas, mas a arca que construía, nunca vista, advertia a todos do perigo.
- (trecho 3, v. 16; rel. 3) **Santo Agostinho**, Contra Fausto, o maniqueu (Contra Faustum Manichaeum), XII, 16: A porta aberta no lado da arca é o lado aberto de Cristo: só se entra na Igreja pelo sacramento que de lá brotou.
- (trecho 3, v. 14; rel. 2) **Santo Agostinho**, Questões sobre o Heptateuco (Quaestiones in Heptateuchum), I, 5: Os operários que ajudaram a construir a arca não entraram nela, porque não creram no que Noé cria.
- (trecho 3, v. 13,14,18; rel. 2) **São Pedro Crisólogo**, Sermões (Sermones): Sobre o mistério da Encarnação, Sermão 147: Deus não trata Noé como servo que obedece com medo: chama-o, fala-lhe como a um familiar e o associa ao trabalho de salvar o mundo.

## Como se procurou

Partiu-se de `BASE.md` e de `base/` do capítulo e do cache `cache/genesis/latinos` e `cache/genesis/agostinho/cc` (texto da PL no Corpus Corporum, domínio público). Buscas por frase e por palavra (script próprio em `~/.cache/taioe-cont-gn5-9/latinos/`: `busca.py`, `cnt.py`, `fw.py`) sobre ~170 textos já baixados. Trechos tirados do texto por marcadores de início e fim (o `original` é cópia exata do arquivo, sem as notas de Migne e os números de página). Baixados à parte, em `cache/genesis5-9/latinos/`: Cipriano (*De unitate*, *De mortalitate*, *Epistolae* 2) e Jerônimo (*Dialogus contra Luciferianos*).

## Quem não comenta ou não entrou

- Agostinho, *Civ.* XV, 23 e *Quaest. in Hept.* I, q. 3 (anjos e os «filhos de Deus»: Agostinho prefere os homens justos, mas deixa a questão aberta; ficaram de fora por serem hipotéticos e longos).
- Ambrósio, *De Noe* 13–23 (a arca como o corpo humano: alegoria medida por medida, que o Gere já recusou); 8–9 (gigantes e anjos).
- Beda e Rábano: lemas de Gn 6 só com alegoria de números ou repetição de Jerônimo/Agostinho.

## Autores novos

Nenhum: todos já estão em `ferramentas/autores.json`.

## Conferência

- Erros de grafia que a fonte traz e que ficaram no `original`: «dilnvium» (Ambrósio, *De mysteriis* 10, Gn 8) e «ebducere» (Cipriano, *De mortalitate* 23, Gn 5); as variantes «[Al. ...]» da edição foram cortadas com `[...]`.
- Os trechos `original` foram copiados do texto da PL do Corpus Corporum (marcadores de início e fim), sem as notas de Migne; as cópias cortadas levam `[...]`. Não foi feita conferência com imagem da PL.
- A primeira frase de cada `original` foi procurada em `conteudo/`: nenhuma já publicada.

## Para outros capítulos do Gênesis (`proximos.md`)

- Agostinho, *Locutiones* I, Gn 6,6 («repensou», διενοήθη); *Quaest. in Hept.* I, q. 4–7 (o côvado geométrico de Orígenes, os animais de carne, o tamanho da arca).
- Gregório, *Moralia* XX, 32, 63: «Deus se diz arrepender-se porque muda a coisa, não o desígnio» (fica de reserva para Gn 6,6).
- Ambrósio, *De Noe* 9 (Deus não muda de ideia, nem se irrita; a Escritura fala assim para mostrar a gravidade dos pecados) e 10 (o justo não é obscurecido pela culpa dos outros).
- Cipriano, *Ep.* 74, 11 e *Ep.* 69 não foram baixadas; *De unitate* 6 foi para Gn 7.
