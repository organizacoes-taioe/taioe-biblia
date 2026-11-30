# Relatório do grupo latinos: Gênesis 5

8 achados em `achados-latinos.json`, pesquisador do grupo **latinos** (até o séc. XII), lote Gn 5–9.

## O que entrou

- (trecho 1, v. 1,2,3; rel. 2) **Santo Agostinho**, A cidade de Deus (De civitate Dei), XV, 21: No livro das gerações, Moisés volta ao começo de Adão para pôr lado a lado a cidade de Caim e a de Set, que esperou invocar o nome do Senhor.
- (trecho 1, v. 24; rel. 2) **Santo Agostinho**, Sermão 299 (nos natais dos apóstolos Pedro e Paulo, V), 10–11: Henoc e Elias não morreram por graça de Deus, e isso não prova que a morte seja natural: a morte vem do pecado, e a trasladação deles é um dom.
- (trecho 1, v. 22,23,24; rel. 3) **São Beda, o Venerável**, Sobre o princípio do Gênesis (In principium Genesis), Gn 5,22-24, livro II: Andar com Deus é seguir em tudo a sua vontade e praticar o bem; quem assim andou nesta vida passou a andar com ele na outra.
- (trecho 1, v. 28,29; rel. 2) **São Beda, o Venerável**, Sobre o princípio do Gênesis (In principium Genesis), Gn 5,28-29, livro II: Ao chamar o filho de «consolação», Lamec previu o dilúvio e o recomeço dos justos; também hoje o juízo que se aproxima consola os bons.
- (trecho 1, v. 24; rel. 2) **São Gregório Magno**, Comentário moral ao livro de Jó (Moralia in Iob), VIII, 54: O Henoc de Caim se dedica no começo e depois seca; o Henoc de Set, o sétimo, tem a sua dedicação guardada para o fim.
- (trecho 1, v. 24; rel. 2) **Santo Ambrósio**, Exposição do Evangelho segundo Lucas (Expositio Evangelii secundum Lucam), VIII, 26: Henoc escapou da morte, mas não a destruiu; só Cristo, imolado, a destrói.
- (trecho 1, v. 1,2,3; rel. 1) **Hugo de São Vítor**, Anotações elucidativas ao Pentateuco (Adnotationes elucidatoriae in Pentateuchon), Gn 5,1-3: Moisés recapitula para mostrar que o gênero humano se propaga por Set; Adão gera à sua imagem: o corpo gera o corpo, e não a alma, a alma.
- (trecho 1, v. 24; rel. 2) **São Cipriano de Cartago**, A mortalidade (De mortalitate), 23: Henoc agradou a Deus e por isso foi retirado cedo do contágio do mundo; o mesmo vale para os justos que partem cedo.

## Como se procurou

Partiu-se de `BASE.md` e de `base/` do capítulo e do cache `cache/genesis/latinos` e `cache/genesis/agostinho/cc` (texto da PL no Corpus Corporum, domínio público). Buscas por frase e por palavra (script próprio em `~/.cache/taioe-cont-gn5-9/latinos/`: `busca.py`, `cnt.py`, `fw.py`) sobre ~170 textos já baixados. Trechos tirados do texto por marcadores de início e fim (o `original` é cópia exata do arquivo, sem as notas de Migne e os números de página). Baixados à parte, em `cache/genesis5-9/latinos/`: Cipriano (*De unitate*, *De mortalitate*, *Epistolae* 2) e Jerônimo (*Dialogus contra Luciferianos*).

## Quem não comenta ou não entrou

- Ruperto, *In Gen.* IV, não tem lema do cap. 5 em `base/` (conferido na base); a passagem sobre Henoc (IV, 10) está no `cc_10873.txt` mas não foi lida a fundo: o Henoc de Caim e o de Set já estão em Gregório.
- Agostinho, *Locutiones* e *Quaestiones in Hept.* I: nada sobre Gn 5 (a q. 2 do *Quaest.* começa em 4,17).
- Isidoro (*Quaest. in Gen.*), Rábano e Alcuíno: só alegoria de números e nomes; não entraram.

## Autores novos

Nenhum: todos já estão em `ferramentas/autores.json`.

## Conferência

- Erros de grafia que a fonte traz e que ficaram no `original`: «dilnvium» (Ambrósio, *De mysteriis* 10, Gn 8) e «ebducere» (Cipriano, *De mortalitate* 23, Gn 5); as variantes «[Al. ...]» da edição foram cortadas com `[...]`.
- Os trechos `original` foram copiados do texto da PL do Corpus Corporum (marcadores de início e fim), sem as notas de Migne; as cópias cortadas levam `[...]`. Não foi feita conferência com imagem da PL.
- A primeira frase de cada `original` foi procurada em `conteudo/`: nenhuma já publicada.

## Para outros capítulos do Gênesis (`proximos.md`)

- Agostinho, *Civ.* XV, 19 (a translação de Henoc prefigura a nossa «dedicação»; o Henoc de Set é o sétimo) e *En. in Ps.* 128 (129), 2: «Houve um tempo em que a Igreja estava só em Henoc» (no cache em `agostinho/cc/cc_21385.txt`).
- Jerônimo, *Adv. Iovin.* I, 17 (Henoc foi transladado por ter invocado o nome do Senhor, não pelo casamento); *Ep.* 36 (a sétima geração).
- Ambrósio, *Exp. Lc.* III (Lc 3,37): Henoc arrebatado na sétima geração «para que a malícia não lhe mudasse o coração» (Sb 4,11).
- Zenão, *Tract.* I, 1 (*De fide*): «Por esta, irmãos, mereceu Henoc ser transladado com o corpo, contra a lei da natureza»; Cipriano, *De mortalitate* 23 usado.
