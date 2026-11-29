# Josué 4, grupo latinos: relatório

15 achados em `achados-latinos.json`: trecho 1 (As doze pedras, vv. 1–18) com 10, trecho 2 (Guilgal, vv. 19–25) com 5.
Versículos cobertos: 3, 5–10, 12–13, 15–16, 18–24 (vv. 1–2, 4, 11, 14, 17 e 25 sem latino próprio). Nenhum autor passa de um terço
(Agostinho 3; Ruperto 2; Jerônimo 2; os demais 1). Textos do Corpus Corporum (PL, CSEL), dos caches de `PRINC/pesquisa/cache/josue/`
e de downloads por `download.php` em `~/.cache/taioe-cont-js3-7/latinos/j4/`. Primeira e última frase de cada `original` procuradas
com `grep -rF` em `WT/conteudo/` e nos `achados-*.json` de todos os capítulos do lote: nenhuma repetição.

## O que entrou

Trecho 1
- agostinho-qh-vi-4 (rel. 2): «até a eternidade» (v. 7) não é eterno de verdade; o grego diz «até o século».
- agostinho-qh-vi-5 (rel. 1): «arca da aliança do testemunho» (vv. 15–16): a antiga aliança é testemunho do que há de vir (Rm 3,21).
- agostinho-loc-vi (rel. 2): «até o dia de hoje» (v. 9) não prova livro tardio; vale para o que se pôs sem prazo. Começa em Js 6,25 (Raab), de onde a nota é citada; ver «Para outros capítulos».
- pseudoagostinho-app35-3 (rel. 2): as pedras do rio = Patriarcas; as do acampamento = Apóstolos (vv. 8–9).
- damiao-collectanea-js-ii (rel. 2): depois do batismo, propor-se os firmes exemplos dos apóstolos; quem é mole escorre como água (vv. 3, 5).
- ricardo-exterminatione-iii-3 (rel. 2): colher pedras do meio do Jordão = lembrar o que fomos na visita divina; só a graça as dá (vv. 3, 8).
- prudencio-dittochaeon-15 (rel. 2): quatro versos: o rio recua, as doze pedras são testemunhas, figura dos discípulos (vv. 7, 9).
- tertuliano-adv-marc-iv-13 (rel. 2): por que doze apóstolos? O número já estava nas doze fontes, nas doze gemas e nas doze pedras do Jordão (vv. 3, 8).
- ruperto-josue-xiv (rel. 2): as pedras do leito, mesmo cobertas pela cheia, o rio as denuncia ao se irritar contra elas (vv. 6, 7, 9).
- quodvultdeus-promissionibus-ii-27 (rel. 1): o número doze assinala os apóstolos; o rio volta ao leito, imagem do batismo (vv. 3, 18).

Trecho 2
- jeronimo-ep-108-12 (rel. 2): Paula em Guilgal vê as doze pedras como fundamento dos Apóstolos; no Jordão lembra os sacerdotes no leito seco (vv. 10, 20).
- jeronimo-onomastico-galgala (rel. 2): onde ficava Guilgal, a duas milhas de Jericó, com as pedras e a tenda; lugar ainda venerado (vv. 19–20).
- adomnan-de-locis-sanctis-ii-14-15 (rel. 1): o peregrino Arculfo viu as doze pedras na igreja de Guilgal, toscas e pesadas, uma partida e emendada com ferro (vv. 19–20).
- libri-carolini-ii-21 (rel. 2): as pedras de Guilgal falam sem voz: lembram o rio secado, não são imagens para adorar (vv. 20–24).
- ruperto-matth-ii (rel. 2): as «pedras» que João Batista aponta (Mt 3,9) = as do Jordão: os profetas sob as águas, os apóstolos à vista em Guilgal (vv. 9, 20).

## Como se procurou

- `BASE.md` e `base/` do capítulo (Agostinho QH e *Locutiones*, Cesário/S35, Isidoro, pseudo-Beda, Rábano, Ruperto, Jerônimo, Hilário) e as pistas; Js 3 (`003/achados-latinos.json`, `relatorio-latinos.md`) para não repetir.
- Corpus Corporum, busca de frases (`fulltext_search.php`, `b2.py` com paginação) com ~45 combinações: «duodecim lapides» (150 resultados lidos um a um), «lapides» com «Jordanis/Jordane/Galgala/Galgalis», «filii vestri», «quid sibi volunt», «usque in hodiernum diem», «siccis pedibus», «Galgala» com «revelatio/volutatio», «magnificavit», «quadraginta millia», «decima die» etc.
- Grep nos caches de Agostinho, Jerônimo (*De situ et nominibus*, Ep. 108) e Isidoro; leitura em contexto de cada candidato.
- A busca só acha as palavras em forma exata na mesma frase: quem cita Js 4 com outras palavras pode ter escapado. A busca não achou nada latino sobre vv. 1–2, 11, 14, 17 e 25.

## Quem não comenta (ou só de passagem)

- Rábano (cap. IV e V) = Orígenes H4–H5 («Ex Adamantio») e Isidoro: nada próprio; não usado. pseudo-Beda IV–V: cópia de Isidoro.
- Isidoro cap. IV (as duas meias tribos, vv. 12–13) já está em `conteudo/josue/001.json`; Isidoro cap. V (pedras = apóstolos) é uma frase só, resumo de Orígenes: não usado (Damião e pseudo-Agostinho dizem o mesmo com mais).
- Hilário, *Tract. myst.* II, § 6: OCR do CSEL 65 ilegível; **não conferido na imagem**, não usado. Hilário, *Tr. in Ps* 118 (Aleph, 7) e Cassiodoro, *Exp. Ps* 118, só citam «Duodecim lapides efferte… in testimonium» numa lista de testemunhos: de passagem.
- Pedro Crisólogo S170, Gregório de Tours (*De mir. S. Martini* II, 2), Agostinho *De civ. Dei* XXI, 6 (nota «Josue IV, 18», o Jordão que parou contra o verso de Virgílio), Jerônimo *In Is.* 50,2 e *In Am.* (Am 5,5: doze pedras no lugar da segunda circuncisão), Beda *In Mt* (lista de «doze»): só alusão em lista.
- Beda, *De locis sanctis* IX: resume Adomnán numa frase; ficou Adomnán (original).
- Pascásio Radberto, *In Mt* II (Mt 3,9: as pedras do Jordão = gentios por suscitar, com uma leitura sobre os judeus de que não gostei): não usado. Anselmo de Laon e Tomás Cisterciense: alegoria curta.
- Comestor, *Hist. schol.* (cap. III): o trecho da ordem da travessia já foi usado em Js 3 (`comestor-historia-escolastica-js-3`); repeti-lo seria excerto repetido.
- Honório (*Gemma animae* LXXII), Beleth (*Rationale* XCIV) e Sicardo (*Mitrale* VI, 10): o Domingo de Ramos é o dia em que Israel passou o Jordão (Js 4,19, décimo dia do primeiro mês); frase solta, sem comentário; só pista.
- Cesário/S35 §§1–2 e 4: Js 1 e Js 3.
- Adriano I (*Epist.*, Niceia II, Ação IV) e *Libri Carolini* II, 21: debate sobre as imagens; só o trecho dos Carolinos que fala das pedras entrou (cf. «Autores novos»).
- Tomás, Boaventura, Lourenço, Escrivá: grupo dos modernos / não citam Josué.

## Autores novos (não estão em `ferramentas/autores.json`)

- **Santo Adomnán de Iona** (`adomnan`): c. 624–704, abade de Iona, na Escócia; autor de *De locis sanctis* (relato do peregrino Arculfo). Sobre: «abade de Iona, na Escócia». Não oriental.
- **Quodvultdeus (atribuído)** (`quodvultdeus`): séc. V, bispo de Cartago (m. c. 453), discípulo de Agostinho; *Sobre as promessas e predições de Deus* (PL 51, antes sob Próspero de Aquitânia; autoria discutida). Sobre: «bispo de Cartago (m. c. 453), discípulo de Agostinho; a autoria da obra é discutida». Não oriental. Rel. 1: pode ser cortado.
- **Livros Carolinos (*Opus Caroli regis contra synodum*)** (`libri-carolini`): c. 790–793, tratado carolíngio contra o concílio de Niceia II, redigido sobretudo por Teodulfo de Orleães em nome de Carlos Magno. Não é santo nem Padre; texto de PL 98 (domínio público). Não oriental. Pode ser cortado se o Gere não quiser obra de controvérsia sobre as imagens.
- Já existem em `autores.json`: Agostinho, Jerônimo, Ruperto, Damião, Ricardo de São Vítor, Prudêncio, Tertuliano, «Sermão antigo atribuído a Santo Agostinho». Os `autor_id` seguem os já publicados (`pedro-damiao`, `ricardo-sao-vitor`, `pseudoagostinho`), não os slugs do `achados-latinos.json` de Js 3 (`damiao`, `ricardo`).

## Atenção na montagem

- Em `ruperto-matth-ii` o original e a tradução têm cortes `[...]`; os outros grupos (modernos: Tomás sobre Mt 3,9; Lápide) tratam do mesmo versículo de Mateus por outro ângulo (os filhos de Abraão); o de Ruperto é o único que diz que as «pedras» são profetas e apóstolos.
- `ruperto-josue-xiv` e `ruperto-matth-ii` vêm do mesmo trecho de Ruperto, mas em partes sem sobreposição (o primeiro, a pedra e o rio; o segundo, profetas e apóstolos).
- Os `[...]` nos originais só marcam cortes; as notas de Migne e as marcas de coluna foram tiradas. Nada de OCR duvidoso (todos os textos são do Corpus Corporum em texto digitado).

## Para outros capítulos

- Js 6: Agostinho, *Locutiones* VI, a mesma nota («Et Raab… usque in hodiernum diem») serve a Js 6,25; foi usada aqui só pelo trecho das pedras (Js 4,9). Quem fizer Js 6 deve decidir entre ficar com ela ou deixá-la aqui.
- Js 5: Jerônimo, Onomástico, verbete «Bunos» (colina dos prepúcios, Guilgal) e *Adv. Iov.* I, 21 (Galgala = revelação); Quodvultdeus II, 27 (fim: os cutelos de pedra); Comestor cap. IV (a circuncisão em Guilgal; o Hebraico diz «facas afiadas»).
- Js 3: Agostinho, *De civ. Dei* XXI, 6 (o Jordão parado contra o verso de Virgílio); Prudêncio, *Dittochaeon* 15 (o rio que reflui).
