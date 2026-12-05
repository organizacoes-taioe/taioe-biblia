# Êxodo 9: relatório do grupo gregos

10 achados em `achados-gregos.json`.

## O que entrou
- `nissa-vida-moises-2-83-a-cinza-do-forno-e-a-geena` (São Gregório de Nissa, Vida de Moisés II, 83–84; trecho 2, vv. 8,9,10): Gregório lê a cinza do forno como figura do castigo da geena, que atinge só os que vivem como egípcios; o verdadeiro filho de Abraão, pela sua escolha, é guardado ileso.
- `origenes-philocalia-21-10-paulo-e-o-coracao-impenitente` (Orígenes, Philocalia 21, 10; trecho 2, vv. 12): Orígenes aplica ao faraó as palavras de Paulo sobre o coração impenitente: a bondade e a paciência de Deus, em vez de converter, revelaram a dureza que já estava nele.
- `nissa-vida-moises-2-86-cada-um-artifice-das-suas-pragas` (São Gregório de Nissa, Vida de Moisés II, 86; trecho 3, vv. 14): Gregório lê as pragas «contra o teu coração» como obra da escolha de cada um: Deus apenas lhes dá o que merecem; cada qual prepara, pela escolha própria, o que lhe dói.
- `crisostomo-hom-rom-16-o-farao-vaso-de-ira-por-si-mesmo` (São João Crisóstomo, Hom. in Rom. 16; trecho 3, vv. 16): Crisóstomo explica que o faraó é «vaso de ira» por ter acendido, com a sua dureza, a ira de Deus: apesar de muita paciência, não melhorou, e preparou-se a si mesmo para a perdição.
- `basilio-quod-deus-non-est-auctor-malorum-o-farao-endurecido` (São Basílio Magno, Quod Deus non est auctor malorum; trecho 3, vv. 16): Basílio explica que Deus endureceu o faraó ao adiar o castigo e ao ter paciência: a maldade dele cresceu até o limite e assim a justiça divina se mostrou, para proveito dos outros.
- `teodoreto-quaest-ex-12-o-farao-como-o-doente-incuravel` (Teodoreto de Ciro, Quaest. in Ex. XII (final); trecho 3, vv. 16): Teodoreto compara Deus aos médicos que operam os incuráveis diante de estudantes: o faraó, de ânimo feroz, foi conservado e castigado para ensinar a todos que Deus governa a criação com justiça.
- `teodoreto-quaest-ex-21-granizo-e-os-rebanhos-recolhidos` (Teodoreto de Ciro, Quaest. in Ex. XXI; trecho 3, vv. 19,20,21): Teodoreto vê no aviso para recolher os rebanhos a misericórdia que tempera o castigo e a prova de que o Senhor domina todos os elementos, e que alguns egípcios, por temerem a palavra, foram poupados.
- `origenes-selecta-ex-moises-estende-as-maos-fora-da-cidade` (Orígenes, Sel. in Ex., Êx 9,29; trecho 3, vv. 29,33): Orígenes nota que a natureza obedece ao mandamento do Criador e que Moisés opera prodígios também com as mãos e com a palavra, para que ninguém atribua à vara um poder mágico.
- `crisostomo-de-paenitentia-1-o-farao-esgotou-a-paciencia` (São João Crisóstomo, De paenit. 1; trecho 3, vv. 34,35): Crisóstomo vê no faraó o homem que, depois de muita paciência e sem proveito, leva Deus ao extremo: já não lhe dá prazo para o arrependimento.
- `origenes-philocalia-21-13-o-coracao-de-pedra-nao-foi-criado` (Orígenes, Philocalia 21, 13; trecho 3, vv. 34,35): Orígenes compara a alma endurecida à rocha com pouca terra da parábola do semeador: nenhum coração de pedra foi criado por Deus; ele se torna assim pela negligência e pela maldade.

## Como se procurou
- Partiu-se do `BASE.md` e do `base/` do capítulo e, na web (khazarzar, PG digital da Univ. do Egeu), baixaram-se e converteram-se por `pdftotext`: Orígenes (*Filocalia*, *De principiis*, *Selecta* e *Fragmenta in Exodum*), Basílio (*Quod Deus non est auctor malorum*, *Hexaêmero*), Nazianzeno (*Or.* 2 e 45), Atanásio (*Ep. ad Serapionem*), Damasceno (*Exposição da fé*), Cirilo (*De adoratione*, *Glaphyra*), Nissa (*Vida de Moisés*), Teodoreto (*Quaest. in Octateuchum*) e **todo o Crisóstomo da PG 47–64** (399 PDFs). O texto grego dos achados foi cortado por script do texto convertido (junção automática de palavras partidas na quebra de linha, depois conferida a olho e por lista de pares suspeitos); não foi conferido contra a imagem da PG.
- Busca por palavra sem acentos (Φαραώ, σκληρ-, βάτραχ-, σκνιπ-, κυνομυι-, δάκτυλος Θεοῦ, ψηλαφητ-, ἀκρίδ-, etc.) em todo o corpus baixado; os resultados foram lidos e escolhidos um a um. Os textos baixados ficaram em `~/.cache/taioe-cont-ex6-10/gregos/` (fora do git).
- Hinografia bizantina (cânones de Moisés, Cânon de André de Creta), Máximo Confessor, Clímaco, Romano o Melodista, Afraates, Jacó de Sarug, Atanásio fora do *Serapião* e os Apotegmas: não procurados nesta rodada.

## Quem não comenta / limites
- Do endurecimento em Êx 9,12 e 9,16 (Rm 9,17): Orígenes (*Filocalia* 21), Teodoreto XII, Basílio, Crisóstomo (*In Rom.* 16). Deixei fora Crisóstomo, *In Rom.* 16, PG 60, 561 («Deus teve misericórdia também do faraó»): pista.
- «Pequei… o Senhor é justo» (9,27): nenhum grego do `base/` ou do que baixei comenta o versículo; Crisóstomo, *De paenitentia* 1, serve ao 9,34 (a paciência esgotada) e Efrém ao 10,16.
- Crisóstomo, *Exp. in Ps.* 138, PG 55, 415: «a fornalha e a chama… granizo e fogo juntos»: pista para 9,24 (só menção).
- Quanto a direitos: Nissa, Teodoreto, Damasceno e Basílio (*Hexaêmero*) seguem edições modernas (citação curta, até 3 a 5 frases); o resto é PG (domínio público).

## Conferência e direitos
- Orígenes (*Filocalia*, ed. Robinson; *Selecta*, PG 12): escritor eclesiástico, sem o título de santo. Basílio, *Quod Deus non est auctor malorum*: atribuído a Basílio na PG 31, de autoria discutida. Todos os autores já constam em `ferramentas/autores.json`; **nenhum autor novo**.
- Gregos (khazarzar): onde o PDF traz as colunas da PG, o campo `edicao` dá a coluna; onde não traz (Nissa, Teodoreto, Basílio *Hexaêmero*, Damasceno), dá a edição moderna e a seção.
