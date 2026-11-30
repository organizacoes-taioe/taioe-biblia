# Js 7, grupo latinos: relatório

15 achados em `achados-latinos.json` (trecho único; textos do Corpus Corporum, conferidos nas páginas da PL/CSEL baixadas, sem OCR duvidoso).
Nenhum autor passa de um terço (Agostinho 3, Ruperto 2, Jerônimo 2, os demais 1).

## O que entrou

Versículos 1, 11–13 (um só peca, todos sofrem; a derrota em Hai)
- `agostinho-qhept-6-8-um-peca-o-povo-todo-e-advertido`: o povo é um só corpo (QH VI, 8).
- `salviano-gub-8-19-um-so-pecado-turva-o-olho-da-igreja`: o cisco no olho; Acã, Saul e Davi.
- `pseudoagostinho-sermao-app288-2-nao-poupar-quem-peca`: calar-se diante do mal alheio; Acã como aviso (do grupo de Cesário).
- `odo-cluny-collationes-2-aca-e-os-bens-da-igreja`: o povo não resiste nem sabendo do furto; quem rouba bens da Igreja.
- `adao-escoto-sermao-20-5-o-pecado-escondido-pesa-sobre-todos`: o pecado escondido pesa sobre os inocentes (confissão).
- `ruperto-trin-21-imitadores-de-aca-na-igreja`: a avareza dos que presidem e o silêncio dos que repreenderiam.

Versículos 5–9 (derrota, Josué)
- `ambrosiaster-qvnt-36-os-mortos-em-hai-faltou-o-socorro`: os 36 mortos não pagaram por Acã, faltou-lhes o auxílio; Josué rasga as vestes.

Versículos 16–21 (a sorte, «dá glória ao Senhor», a cobiça)
- `ruperto-trin-21-a-confissao-de-aca-veio-tarde-demais`: a sorte e a confissão tardia (vv. 16–20, 24–25).
- `godefrido-admont-hom-16-confessar-e-dar-gloria-a-deus`: «dá glória a Deus» = confessar; Cristo, médico.
- `ambrosio-off-2-26-aca-e-a-avareza-que-nao-parou`: Josué parou o sol, não a avareza; Acã não pôde negar.
- `isidoro-in-iosue-8-esconder-o-mundo-na-tenda`: o esconderijo na tenda (leitura moral, relevância 1).

Versículos 24–26 (os filhos de Acã, o vale de Acor)
- `agostinho-opimp-4-12-deus-julga-diferente-do-homem`: Dt 24,16 vale para os juízes humanos.
- `agostinho-qhept-6-9-os-filhos-de-aca-e-o-temor-do-povo`: por que os filhos; o temor do povo.
- `jeronimo-inos-2-15-o-vale-de-acor-porta-da-esperanca`: Acor «perturbação» e Os 2,17 «porta da esperança».
- `jeronimo-inis-65-10-o-vale-de-acor-sera-repouso-de-rebanhos`: Is 65,10, o vale de Acor repouso de rebanhos.

## Notas de conferência
- Corrigido letra a letra só o que era erro evidente do texto digital: `ipsamorietur`, `apud cum apud quem` (CSEL dá `apud eum`), o número de página «166» no meio de Salviano, a nota «74» em Adão Escoto e o espaço em «ipsa morietur». Cortes marcados com `[...]` (também onde o texto do Corpus omite o hebraico entre parênteses, em Jerônimo).
- Ambrosiaster: texto da PL 35 (q. 36), que entrou no Corpus sob «Auctor incertus (Agostinho?)»; é a questão 36 do Ambrosiaster (CSEL 50), com variantes.
- Odo de Cluny: o Corpus Corporum traz as *Collationes* em três livros; o trecho está no livro II (PL 133, 563), pelo arquivo do Corpus.
- O pseudo-Agostinho App. 288 é, na PL 39, o mesmo texto do sermão atribuído a Cesário (Corpus `CaeAre.Sermon`); entrou como «Apêndice», como em Js 1.
- Nada de Orígenes, Rufino, gregos ou orientais (grupo gregos).

## Como se procurou
Base do capítulo (`base/`), o cache `cache/josue/latinos/` (42 arquivos do Corpus Corporum) e a busca de frase no Corpus Corporum (`fulltext_search.php`) por Achan/Achar/Acham, «linguam auream», «regulam auream», «turbasti nos», «da gloriam Deo», «scidit vestimenta», «de anathemate Jericho», «valle Achor». Textos baixados um a um (`download.php`) para `~/.cache/taioe-cont-js3-7/latinos7/`.

## Quem não comenta (ou só cita de passagem)
- Gregório Magno (*Moralia*, *Regula pastoralis*, *Hom. in Ezech.*, *Hom. in Ev.*): nenhuma ocorrência de Acã/Acor; só a base e o cache, conferidos por busca. Sem achado.
- Cassiano: *Conl.* (XIV?) cita Acã e a régua de ouro só como figura dos dogmas dos filósofos que seduzem monges; alegoria solta, não entrou.
- Cipriano (*De lapsis* etc.): sem Acã. O *De duplici martyrio*, atribuído a Cipriano na PL, é pseudepígrafo humanista (Erasmo); fora do site.
- Tertuliano, Lactâncio, Hilário (*Tract. myst.* II), Cesário (sermões 34–35): nada sobre Js 7 (já na base).
- Bernardo, Beda (*Ep.*; só cita Acã numa lista), Pedro Damião (*Ep.*, *Coll.* VI: lista de pecadores ou cópia de Isidoro), Rábano (só copia Agostinho, QH VI, 8–9), pseudo-Beda (cópia de Isidoro), Paciano (*Ep.* 3, 20: uso polêmico contra os novacianos), Jônas de Orléans, Hildeberto, Pedro de Blois, Haimo (cópia de Jerônimo): só de passagem.
- Lúcifer de Cagliari, *De non parcendo*, fala longamente de Acã, mas é cismático: só pista.
- Tichônio (donatista): só pista.
- Ruperto, *In XII prophetas*, Mq 1,10 (PL 168, 444): põe Josué prostrado («e que farás ao teu grande nome?») junto de Moisés; era ótimo para os vv. 6–9, mas o mesmo excerto já está publicado em Números 14. Não entrou.
- Pedro Damião, *Disceptatio synodalis*: usa Acã (200 ciclos de prata) contra um antipapa; uso político, não entrou.

## Vv. 6–9 e 14–18
Há pouco: Ambrosiaster (o desamparo de Josué) é o único latino claro; Ruperto XXI e Ambrósio tocam a sorte e o furto revelado. O «santifica o povo» (v. 13) não tem comentário próprio nos latinos achados; os modernos (Lapide, Tomás) cobrem a sorte.

## Autores novos (não estão em `ferramentas/autores.json`)
- **Santo Odo de Cluny**, `odo-de-cluny`: «abade de Cluny (c. 878–942)»; não oriental.
- **Adão Escoto**, `adao-escoto`: «cônego premonstratense (c. 1140–c. 1212), escritor espiritual (Adão de Dryburgh)»; não oriental.
- **Godefrido de Admont**, `godefrido-de-admont`: «abade beneditino de Admont (c. 1060–1165)»; não oriental.
- (Já existem e foram usados com o id dos capítulos publicados: `ambrosiaster`, `salviano`, `ambrosio`, `isidoro`, `ruperto`, `jeronimo`, `agostinho`, `pseudo-agostinho`.)

## Para outros capítulos
- Js 6 (v. 26, maldição sobre Jericó): Ruperto, *De Trin.* (cap. XX, antes de XXI): Hiel de Betel, 1Rs 16,34 (`10873`, PL 167, 1020A).
- Js 6–7 (Raab e Acã): Jerônimo, *Ep.* 108,13: «o vale de Acor, onde furto e avareza foram condenados» (só de passagem).
- Js 8: Isidoro VIII e pseudo-Beda VIII seguem para o rei de Hai («Hai suspenso no madeiro da cruz»).
- Js 22,20 (Js 22,16-20, a assembleia de Rúben e Gad cita Acã): Adão Escoto, mesmo sermão.

## Problemas
- O Corpus Corporum responde devagar em alguns downloads; nada fora do esperado.
- Nenhum excerto confere com os publicados de `conteudo/`; `ferramentas/conferir.mjs` passa (não lê `pesquisa/`).
