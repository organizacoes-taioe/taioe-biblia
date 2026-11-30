# Js 5, latinos: relatório

21 achados em `achados-latinos.json` (trecho 1: 8; trecho 2: 5; trecho 3: 8). Nenhum autor passa de 3 (Ruperto).

## O que entrou
**Trecho 1 (circuncisão)**
- Agostinho, *QH* VI, 6: o «de novo» é do povo, não de um homem; contra o rebatismo.
- Jerônimo, *Adv. Iov.* I, 21: a segunda circuncisão não é à letra; faca do Evangelho; Guilgal = revelação.
- Lactâncio, *Inst.* IV, 17: «a Jesus», e não «a mim»; circuncisão do coração por Cristo.
- Ambrósio, *Ps. 118*, sermão 5, 24: a Palavra de Deus circuncida.
- Hilário, *Tract. myst.* II, 6: Josué e Cristo lado a lado (texto do Corpus, CSEL).
- Ruperto XV: por que ninguém circuncidou no deserto (culpa dos pais, não de Moisés).
- Comestor: as crianças do deserto, o opróbrio = prepúcio, nomes de Guilgal.
- Pedro Damião, Josué III: cortar os vícios; Guilgal = revelação.

**Trecho 2 (Páscoa e maná)**
- Ruperto XVII: maná = Palavra, pão dos anjos; cessa na pátria.
- Isidoro VI: ordem batismo, fé, Páscoa, pão (o pseudo-Beda é cópia dele).
- Pedro Damião, Josué III: o maná cessa quando o Pão vivo sai do ventre da Virgem.
- Balduíno de Cantuária, *De sacramento altaris*: o maná cessa na Páscoa de Cristo.
- Beda, *In Lucam* VI (Lc 22,15): o fim do maná prefigura a última Ceia.

**Trecho 3 (chefe do exército)**
- Agostinho, *QH* VI, 7: anjo ou o próprio Senhor.
- Ambrósio, *De fide* III, 71 e Cipriano, *Testimonia* II, 19: as sandálias; Josué não é o esposo (Cipriano traz o costume da Lei).
- Ruperto XVIII: fogo a Moisés, espada a Josué; humildade.
- Gregório Magno, *Moralia* XXXIII: «És dos nossos…?» e o anjo de luz.
- Guerrico de Igny: o temor de Deus interroga até o anjo de luz.
- Ambrosiaster, 1Ts 4,16: o chefe do exército é Cristo, «arcanjo».
- Comestor: leitura à letra; pés nus = inocência.

## Como se procurou
`BASE.md` e `base/`; Corpus Corporum (busca de frase: «cultris lapideis», «cultellis petrinis», «Noster es an adversariorum», «defecit manna», «opprobrium Aegypti», «secundam circumcisionem», «locus in quo stas»), textos baixados em `~/.cache/taioe-cont-js3-7/latinos5/txt/`. Originais cortados por script do texto do Corpus (PL; Lactâncio PL 6; Hilário CSEL 65 do Corpus), com notas e numeração de coluna do Migne retiradas.

## Não entraram
- Rábano: quase tudo é Orígenes H6 (grupo gregos) e Isidoro; nada próprio.
- Ps.-Beda: cópia de Isidoro. Hugo de São Vítor (*De sacr.*): só diz que a faca de pedra foi «por tipo»; fraco.
- Jerônimo, Ep. 22, 76 e 108: Ep. 108,12 já publicada em Js 4 (Galgala); Ep. 22 só cita os pés descalços de passagem.
- Agostinho, Sermões 231 e 260 (PL 38): só «faca de pedra, a pedra era Cristo» em passagem. *Locutiones*: gramática.
- Ambrósio, *Spir. Sanct.* I, 9 e *Lc* VII, 97: pouco além do «Noster es…» (Gregório e Guerrico dizem mais). Hildeberto de Le Mans (sermão 143, PL 171): alegoria longa demais, descartado. Máximo de Turim, *Tract.* (fragmento com lacunas, citação com Js 5 trocado por «Josue III»): não conferido.
- Bernardo, *Parabolae*; Pedro de Celle; Adão Escoto sermão 42; Abelardo: citam «Noster es…» ou o opróbrio do Egito sem acrescentar ao já escolhido (não lidos por inteiro; pistas).
- Comestor, Escrivá: Escrivá não cita Josué.

## Autores novos (não estão em `ferramentas/autores.json`)
- **Balduíno de Cantuária** (`balduino`), c. 1125–1190: «monge cisterciense e arcebispo de Cantuária»; ocidental.
Os demais já estão no `autores.json` (ids da pesquisa: `ruperto`, `comestor`, `pedro-damiao`, `gregorio-magno`, `guerrico`, `ambrosiaster` etc.; o nome em `autor` é o do `autores.json`).

## Para outros capítulos
- Js 6/7: Pedro Damião, Josué IV e V (Jericó, trombetas, a arca); Beda *In Lucam* VI continua em Lc 22.
- Jerônimo, *Adv. Iov.* I, 21 (PL 23, 239C–240A): trombetas de Jericó, os cinco reis (Js 6, 10).
- Jerônimo, Ep. 76: resumo de Josué (Galgala, Jericó, Hai).

## Problemas
- Hilário: texto do Corpus (CSEL), com grafia u/v; páginas citadas só como pp. 32–36 do CSEL 65 (a página exata não se conferiu).
- Balduíno e Guerrico: obra e passagem pelo Corpus (PL 204, 767; PL 185, 102); capítulo/sermão exato não conferido em edição impressa.
- Nenhuma tradução conferida por segundo leitor; verificar `conferir.mjs` (ids, https, autor `balduino` a acrescentar).
