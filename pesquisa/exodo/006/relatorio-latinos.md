# Relatório do grupo latinos: Êxodo 6

Pesquisador: latinos (até o séc. XII). Entregue: 6 achados em `achados-latinos.json`.

## O que entrou

- `ruperto-trin-ex-1-24-o-nome-nao-dado-e-a-fe` — Ruperto de Deutz, Sobre a Trindade e as suas obras: o Êxodo, I, 24 (PL 167, 591–592); vv. 2,3; relevância 3. O nome «Adonai» não foi dado a conhecer aos patriarcas no sentido de poder visível: eles creram sem pedir milagres, e por isso a sua fé vale mais do que a dureza do faraó, que exigiu sinais.
- `gregorio-hom-ez-2-4-12-a-ciencia-de-deus-cresce` — São Gregório Magno, Homilias sobre Ezequiel, II, 4, 12 (PL 76, 980); vv. 2,3; relevância 3. Deus se deu a conhecer por graus: Abraão soube menos do que Moisés, a quem é revelado o nome que aos patriarcas ficou oculto; assim cresce o conhecimento de Deus com o passar dos tempos.
- `hugo-adnot-ex-6-3-poder-e-misericordia-do-nome` — Hugo de São Vítor, Anotações ao Pentateuco: Êxodo, In Exodum, cap. VI (PL 175, 63); vv. 3,4; relevância 2. Hugo lê o v. 3 de dois modos: aos patriarcas Deus mostrou piedade e sabedoria, não o poder do nome «Adonai»; ou o nome que agora dá a conhecer ao dar a terra prometida.
- `jeronimo-comm-ez-44-labios-incircuncisos` — São Jerônimo, Comentário a Ezequiel, XIII, sobre Ez 44, 7 (PL 25, 431–432); vv. 12,30; relevância 3. Jerônimo, contra quem quer a circuncisão só da carne, lê os «lábios incircuncisos» de Moisés como figura: circuncidam-se os ouvidos e os lábios quando nada de torpe se ouve nem se diz.
- `agostinho-quaest-hept-2-15-a-genealogia-para-em-levi` — Santo Agostinho, Questões sobre o Heptateuco, II, 15 (PL 34, 601); vv. 14,15,16,17,18,19,20,21,22,23,24,25,26,27; relevância 3. A Escritura começa a genealogia por Rúben, passa a Simeão e a Levi e para aí, porque de Levi vem Moisés; Deus quis que a tribo sacerdotal fosse a terceira.
- `ruperto-trin-ex-1-25-por-que-a-genealogia-de-levi` — Ruperto de Deutz, Sobre a Trindade e as suas obras: o Êxodo, I, 25 (PL 167, 593–594); vv. 12,14,15,16,17,18,19,20,25,26,27; relevância 2. Moisés interrompe a sua escusa para dar a genealogia: assim se prova a palavra de Deus a Abraão, de que a quarta geração voltaria, pois Moisés e Aarão são a quarta geração a partir de Levi.

Autores: Ruperto de Deutz 2; São Gregório Magno 1; Hugo de São Vítor 1; São Jerônimo 1; Santo Agostinho 1

Autores novos: nenhum (todos já constam em `ferramentas/autores.json`; os sermões do Apêndice entram como «Sermão antigo atribuído a Santo Agostinho», provavelmente de Cesário de Arles, como no Êx 1).

## Como se procurou

Parti do `BASE.md` e do `base/` de cada capítulo e baixei do Corpus Corporum (`download.php?idno=…&type=file-txt`) o que não estava no cache: Bruno de Segni (*Expositio in Pentateuchum*, 21403, a obra que mais rendeu), Orígenes/Rufino *De principiis* (21750), Agostinho *De diversis quaestionibus* (7400), *Ad Simplicianum* (7399), *De gratia et libero arbitrio* (7476), Ambrosiaster (6990), Ruperto *De voluntate Dei* e *De victoria Verbi Dei* (10903, 10885), Hugo de São Vítor, Filipe de Harvengt (11634), Gilberto de Hoyland (11316) e outros. Varri por expressão regular todo o cache (`cache/exodo*/`, Moralia, Hom. Ez., Reg. past., Bernardo etc.) pelas frases de cada versículo, e usei a busca de frase do Corpus Corporum para achar quem cita cada versículo. O `original` de cada achado foi cortado por script (`lib.py`/`mk.py` em `~/.cache/taioe-cont-ex6-10/latinos/`) do texto do Corpus Corporum (PL), sem retoque, tirando só os números de página/nota de Migne; onde sobrou número solto ou erro óbvio, está dito abaixo. Não conferido contra edição impressa. Colunas da PL tiradas dos marcadores do Corpus Corporum (podem errar uma coluna nas pontas). **Orígenes *Hom. in Ex.* 3–5 (Rufino) e Hilário *Tract. myst.* ficaram de fora**: o OCR do `base/` (GCS 29, CSEL 65) é ruim demais para citar letra a letra e não houve tempo de conferir na imagem; Orígenes entra só pelo *De principiis* (texto limpo do Corpus Corporum, PG 11 em versão de Rufino, sem coluna).

## Quem não comenta (ou não entrou)

Não comentam de fato o capítulo: Rábano e Beda atribuído (copiam Agostinho e Orígenes), Isidoro e pseudo-Beda (nada sobre Êx 6), Cesário/pseudo-Agostinho, Hilário, Ambrósio, Leão Magno. Jerônimo, *Ep.* 18A, 15 (Moisés «incircunciso de lábios» × Isaías purificado) trata na verdade de Êx 4,13: ficou de fora. Gregório, *Moralia* XI (Paterio): cita só Êx 4,10 («tardioris linguae»), que é do Êx 4. Para os «quatro verbos» (6,6-7) não achei comentário bom em latim até o séc. XII. Para Êx 6,9 («falta de ânimo») só achei Ruperto, que **ficou de reserva** (não está no JSON) porque ele já tem 2 dos 6 achados do capítulo (limite de um terço): `ruperto-trin-ex-1-24-o-povo-sem-animo-nao-ouve`, PL 167, 593, trecho «Narravit ergo Moyses omnia filiis Israel… [...] Sic nihilominus nonnunquam… proximus enim est desperationi». Se o principal quiser, entra no lugar de outro; os grupos de Gregório Magno, Crisóstomo e Sales (vv. 9) cabem aos outros pesquisadores.

## Pistas para outros capítulos e para depois

Bruno de Segni (PL 164, 243–244) lê Êx 6,3 como «não dei a conhecer o nome Adonai» = Cristo, não conhecido dos judeus (alegórico, não entrou). Cassiodoro, *Expositio in Ps* 49 (21404): «nomen esse secretum quod nec electis famulis cognoscitur indicatum» (curto). Bernardo e Hugo, *De baptismo/De sacramentis* II, 10, 6: «Moisés… subentende-se: como a ti». Ruperto, *De glorificatione Trinitatis* VII, 2–3 e *De omnipotentia Dei* I, 16: repetem o cap. 24 do *In Exodum*. Pedro Comestor, *Hist. schol.* (Êx 6): «Adonai… fortitudinem, Eli… pietatem» (= Hugo).

## Para conferir

- Colunas da PL tiradas dos marcadores do Corpus Corporum (podem estar fora por uma coluna nas pontas).
- Numeração de parágrafos e de livros (Moralia, Hom. Ez., *De fide*, *De officiis*, *Hexaemeron*) tirada dos cabeçalhos do Corpus Corporum: conferir antes de publicar.
- Correções no `original` (números de página/nota de Migne e erros de digitação): Jerônimo, *In Ez.* (PL 25, 432A): «Ego autem 541 incircumcisus» → «Ego autem incircumcisus» (número de página do Migne); Ruperto I, 25: «in 179 terra» → «in terra».
