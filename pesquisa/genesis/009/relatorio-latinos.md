# Relatório do grupo latinos: Gênesis 9

13 achados em `achados-latinos.json`, pesquisador do grupo **latinos** (até o séc. XII), lote Gn 5–9.

## O que entrou

- (trecho 1, v. 1,2; rel. 2) **São Beda, o Venerável**, Sobre o princípio do Gênesis (In principium Genesis), Gn 9,1-3, livro II: O temor dado sobre os animais não vale entre os homens, que são iguais; só se pode impor temor a quem vive como bicho e não teme a Deus.
- (trecho 1, v. 4; rel. 3) **Santo Agostinho**, Contra Fausto, o maniqueu (Contra Faustum Manichaeum), XXXII, 13: A proibição do sangue dada a Noé foi preceito figurativo e provisório; a Igreja dos gentios já não a guarda, porque só o que sai do coração contamina.
- (trecho 1, v. 5; rel. 3) **Santo Ambrósio**, Noé e a arca (De Noe et arca), 94–96: O homem que mata o irmão é pior que as feras, que não violam o laço da natureza; Deus exige o sangue da mão do irmão.
- (trecho 1, v. 6; rel. 3) **São Beda, o Venerável**, Sobre o princípio do Gênesis (In principium Genesis), Gn 9,5-6, livro II: Matar um inocente é pior porque destrói a obra de Deus e corrompe a sua imagem; o homem deve temer corromper em si essa imagem pelo pecado.
- (trecho 2, v. 12,13,14,15; rel. 3) **São Gregório Magno**, Homilias sobre Ezequiel (Homiliae in Ezechielem), I, 8, 29: O arco tem a cor da água e a do fogo: testemunha o dilúvio passado e o fogo do juízo, e sinaliza o batismo e o Espírito.
- (trecho 2, v. 13,14; rel. 3) **Santo Ambrósio**, Noé e a arca (De Noe et arca), 104: Deus põe nas nuvens o arco, que adverte, e não a flecha, que fere: o sinal é de terror, não de ferida.
- (trecho 2, v. 8,9,11,12,13; rel. 2) **Ruperto de Deutz**, A Santíssima Trindade e as suas obras (De Trinitate et operibus eius): Gênesis, IV, 34: O arco é o sinal da aliança, não a própria aliança; a aliança que dissolve a inimizade entre Deus e os homens é a encarnação e a paixão de Cristo.
- (trecho 3, v. 20,21; rel. 2) **São Cipriano de Cartago**, Carta 63, a Cecílio, sobre o sacramento do cálice do Senhor (Epistola 63), 3: Noé, que bebeu vinho e não água e ficou nu, é figura da paixão do Senhor, e mostra que o cálice leva vinho.
- (trecho 3, v. 22,23; rel. 3) **São Gregório Magno**, Comentário moral ao livro de Jó (Moralia in Iob), XXV, 16: Sem e Jafé cobriram o pai de costas: reprovam o mal, mas o escondem dos outros e continuam a venerar o pai.
- (trecho 3, v. 22; rel. 3) **Santo Ambrósio**, Noé e a arca (De Noe et arca), 115: Cam ri da queda do pai porque o mau se alegra com as faltas alheias; tais erros devem ser tidos por veniais, não por motivo de zombaria.
- (trecho 3, v. 27; rel. 2) **São Jerônimo**, Questões hebraicas sobre o Gênesis (Quaestiones hebraicae in Genesim), Gn 9,27: Jafé, cujo nome quer dizer «largueza», são os povos que entram na casa de Sem, isto é, nas Escrituras.
- (trecho 3, v. 27; rel. 2) **São Paulino de Nola**, Cartas (Epistolae): a Severo, 23, 32: A bênção de Noé a Jafé, que habitará nas tendas de Sem, mostra que a Igreja das nações é justificada na casa da Lei e dos Profetas.
- (trecho 3, v. 26,27; rel. 3) **Santo Agostinho**, Contra Fausto, o maniqueu (Contra Faustum Manichaeum), XII, 24: A bênção de Noé se cumpre quando os gentios, Jafé, entram na Igreja que os Apóstolos construíram, as casas de Sem.

## Como se procurou

Partiu-se de `BASE.md` e de `base/` do capítulo e do cache `cache/genesis/latinos` e `cache/genesis/agostinho/cc` (texto da PL no Corpus Corporum, domínio público). Buscas por frase e por palavra (script próprio em `~/.cache/taioe-cont-gn5-9/latinos/`: `busca.py`, `cnt.py`, `fw.py`) sobre ~170 textos já baixados. Trechos tirados do texto por marcadores de início e fim (o `original` é cópia exata do arquivo, sem as notas de Migne e os números de página). Baixados à parte, em `cache/genesis5-9/latinos/`: Cipriano (*De unitate*, *De mortalitate*, *Epistolae* 2) e Jerônimo (*Dialogus contra Luciferianos*).

## Quem não comenta ou não entrou

- Ambrósio, *De Noe* XXIV–XXV (a potestade sobre os animais; legumes e carnes): não ilumina o versículo.
- Agostinho, *Civ.* XVI, 2 (Cam = hereges e maus cristãos; Sem e Jafé = os chamados dentre judeus e gregos; Gn 9,23 como a Paixão): alegoria longa; só se guardou o princípio de que nem tudo na narrativa quer dizer alguma coisa (XVI, 2, 3).
- Isidoro, Rábano, Alcuíno (Gn 9): repetem Jerônimo, Agostinho e Beda.
- Gregório, *Regra pastoral* III, 4: não baixada; entrou o paralelo dos *Moralia* XXV, 16.

## Autores novos

Nenhum: todos já estão em `ferramentas/autores.json`.

## Conferência

- Erros de grafia que a fonte traz e que ficaram no `original`: «dilnvium» (Ambrósio, *De mysteriis* 10, Gn 8) e «ebducere» (Cipriano, *De mortalitate* 23, Gn 5); as variantes «[Al. ...]» da edição foram cortadas com `[...]`.
- Os trechos `original` foram copiados do texto da PL do Corpus Corporum (marcadores de início e fim), sem as notas de Migne; as cópias cortadas levam `[...]`. Não foi feita conferência com imagem da PL.
- A primeira frase de cada `original` foi procurada em `conteudo/`: nenhuma já publicada.

## Para outros capítulos do Gênesis (`proximos.md`)

- Máximo de Turim, *Serm.* 30 e 34 (Páscoa): Noé que planta a vinha e se embriaga é Cristo na Paixão; Jerônimo, *Adv. Lucif.* 22 (idem, e «o filho maior zombou do pai nu, o menor o cobriu»).
- Ruperto IV, 36 (o arco em grego é *íris*, «paz»: azul = batismo, fogo = Espírito; é sinal da recordação eterna do Pai).
- Agostinho, *Civ.* XVI, 2, 1: «honramos o que se fez por nós na Paixão e nos afastamos do crime dos judeus».
- Hildegarda, *De operibus Dei* (arco); Hilário, *Tract. in Ps.* (Cam e Noé em lista) ficaram de fora.
