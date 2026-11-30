# Relatório do grupo latinos: Gênesis 7

8 achados em `achados-latinos.json`, pesquisador do grupo **latinos** (até o séc. XII), lote Gn 5–9.

## O que entrou

- (trecho 1, v. 2,3,8,9; rel. 3) **Santo Agostinho**, Carta 108, a Macróbio (Epistola 108), 7, 20: Quem abandona a Igreja por causa dos maus é como quem deixasse a arca em pleno dilúvio: mostra ser aquilo de que foge.
- (trecho 1, v. 7,16; rel. 3) **São Cipriano de Cartago**, A unidade da Igreja (De ecclesiae catholicae unitate), 6: Como ninguém se salvou do dilúvio fora da arca, ninguém se salva fora da Igreja: não tem Deus por pai quem não a tem por mãe.
- (trecho 1, v. 7,13; rel. 2) **São Gregório Magno**, Quarenta homilias sobre os Evangelhos (Homiliae in Evangelia), Homilia 38, 7: Nesta vida bons e maus ficam juntos, como na arca de Noé, onde um dos três filhos foi reprovado; quem não tolera os maus mostra que não é bom.
- (trecho 1, v. 2,3,8,9; rel. 2) **São Jerônimo**, Diálogo contra os luciferianos (Dialogus contra Luciferianos), 22: A arca de Noé, com animais de todo gênero e em perigo no dilúvio, é figura da Igreja, onde convivem justos e pecadores e que corre perigo no mundo.
- (trecho 2, v. 16; rel. 3) **São Beda, o Venerável**, Sobre o princípio do Gênesis (In principium Genesis), Gn 7,16, livro II: O Senhor guardou a arca por fora, como guarda a sua Igreja entre as ondas; no juízo, fechará a porta do reino aos que chegam tarde.
- (trecho 2, v. 23; rel. 3) **Santo Agostinho**, Comentário aos Salmos (Enarrationes in Psalmos), Sl 120 (Vulgata), 3: Nos dias de Noé não pereceu quem comia e se casava, mas quem confiava nessas coisas e as preferia a Deus.
- (trecho 2, v. 11,12; rel. 3) **São Máximo de Turim**, Sermões (Sermones): Sobre a Quaresma, VI, Sermão 20: O dilúvio foi misericórdia, porque acabou com o mal e salvou os justos, e por isso é imagem do batismo.
- (trecho 1, v. 6; rel. 2) **Ruperto de Deutz**, A Santíssima Trindade e as suas obras (De Trinitate et operibus eius): Gênesis, IV, 19: Durante os cem anos da construção da arca, que pregava a todos, a paciência de Deus esperou os incrédulos.

## Como se procurou

Partiu-se de `BASE.md` e de `base/` do capítulo e do cache `cache/genesis/latinos` e `cache/genesis/agostinho/cc` (texto da PL no Corpus Corporum, domínio público). Buscas por frase e por palavra (script próprio em `~/.cache/taioe-cont-gn5-9/latinos/`: `busca.py`, `cnt.py`, `fw.py`) sobre ~170 textos já baixados. Trechos tirados do texto por marcadores de início e fim (o `original` é cópia exata do arquivo, sem as notas de Migne e os números de página). Baixados à parte, em `cache/genesis5-9/latinos/`: Cipriano (*De unitate*, *De mortalitate*, *Epistolae* 2) e Jerônimo (*Dialogus contra Luciferianos*).

## Quem não comenta ou não entrou

- Ambrósio, *De Noe* XII–XV (animais puros, sete dias, quarenta dias, a arca como o corpo): alegoria de números e de anatomia; não entrou.
- Agostinho, *Quaest. in Hept.* I, q. 8–11 e *Locutiones*: questões de texto, sem ajuda ao leitor.
- Beda: o resto do cap. 7 é numerologia (600 anos, 17º dia, 150 dias, 15 côvados); só entrou 7,16.

## Autores novos

Nenhum: todos já estão em `ferramentas/autores.json`.

## Conferência

- Erros de grafia que a fonte traz e que ficaram no `original`: «dilnvium» (Ambrósio, *De mysteriis* 10, Gn 8) e «ebducere» (Cipriano, *De mortalitate* 23, Gn 5); as variantes «[Al. ...]» da edição foram cortadas com `[...]`.
- Os trechos `original` foram copiados do texto da PL do Corpus Corporum (marcadores de início e fim), sem as notas de Migne; as cópias cortadas levam `[...]`. Não foi feita conferência com imagem da PL.
- A primeira frase de cada `original` foi procurada em `conteudo/`: nenhuma já publicada.

## Para outros capítulos do Gênesis (`proximos.md`)

- Agostinho, *Ep.* 164 (a Evódio), 15–16: os que não creram «nos dias de Noé» são os que hoje não creem enquanto a Igreja se constrói; a construção da arca «foi de certo modo uma pregação» (1Pd 3,19-20). Reserva para Gn 6,14 ou 7.
- Agostinho, *Serm.* 264 (de tempore; PL 38, 1216): a arca na água é a Igreja, com puros e impuros, até o fim do batismo da história; *Contra Faustum* XII, 17–19 (batismo fora da arca); *En. in Ps.* 129 (128), 2.
- Jerônimo, *Adv. Iovin.* I, 16 (7 puros e 2 impuros: o número ímpar para o sacrifício de Noé depois do dilúvio).
- Cesário de Arles, *Serm.* (cache `latinos/cc_7852.txt`, pos. 29513; número não conferido): «assim como no dilúvio só se salvou quem estava na arca…»
