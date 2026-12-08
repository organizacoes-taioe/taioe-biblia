# Lv 11: relatório do grupo gregos

## O que entrou (7 achados)

- `ireneu-adv-haer-v-8-3-ruminar-e-casco-fendido` (trecho 1; rel. 3; domínio público): Os animais puros figuram o homem: ter o casco fendido é caminhar com firmeza, pela fé, para o Pai e o Filho; ruminar é meditar dia e noite a Palavra de Deus e adornar-se de boas obras.
- `origenes-selecta-lv11-3-casco-fendido-e-ruminar` (trecho 1; rel. 2; domínio público): O casco fendido é viver piedosamente neste mundo olhando o futuro; ruminar é lembrar e meditar sem cessar o alimento espiritual; as leis do puro e do impuro ensinam, antes de tudo, que a alma seja santa.
- `teodoreto-quest-lv-xi-casco-fendido-e-meditar` (trecho 1; rel. 2; citação curta): Ter o casco fendido é distinguir o bem do mal e viver também para o século futuro; ruminar é meditar sem cessar as palavras divinas, como diz o salmista.
- `teodoreto-quest-lv-xii-nada-e-impuro-por-natureza` (trecho 3; rel. 2; citação curta): A Lei manda quebrar o vaso de barro e só lavar o de bronze ou de madeira: sinal de que nenhum animal é impuro por natureza, e de que a distinção tem outra razão.
- `cirilo-adoracao-xiv-lv11-39-40-o-irmao-pecador` (trecho 3; rel. 2; domínio público): O cadáver de um animal puro contamina quem o toca: figura do irmão que morre pelo pecado e contamina quem se apega a ele (1Cor 5,11); mas a água purifica ao entardecer.
- `cirilo-hom-pasc-24-sede-santos-vestir-as-virtudes` (trecho 4; rel. 2; domínio público): Cirilo, na carta pascal, aplica «Sede santos» à Quaresma: purificar-se das faltas e revestir o brilho das virtudes, veste própria de quem vai à festa do Senhor.
- `barnabe-10-2-9-11-moises-falou-em-espirito` (trecho 1; rel. 2; citação curta): Barnabé: a Lei dos alimentos não era um mandamento sobre o comer; Moisés falou em espírito, e ruminar é meditar a palavra do Senhor com os que o temem.

## Como se procurou
- Base do capítulo (`base/`, `BASE.md`, `_pistas-gregos-pistas.md`) e o mapa `pesquisa/fontes/levitico.md`.
- Varredura por frases da LXX de Lv 11–15 (diqueli/ruminar, «sede santos», parto e purificação, aves, cedro e carmesim, orelha/polegar/pé, lepra das casas, fluxo, orla do manto, Morada) em cerca de 1.500 textos gregos já convertidos no cache dos lotes anteriores (Atanásio, Basílio, Clemente, Cirilo de Alexandria (todas as obras), Cirilo de Jerusalém, Crisóstomo (as ~400 obras), Dídimo, Epifânio, Eusébio, Nazianzeno, Nissa, Orígenes, Teodoreto, Máximo, Damasceno, Macário e outros); script `scan.py` e saída em `~/.cache/taioe-cont-lv11-15/gregos/hits/`.
- Baixados do khazarzar, para este lote: Barnabé, Clemente (*Paedagogus*, *Stromata*), Ireneu (livro V e fragmentos), Hesíquio (homilias da Hypapante); os PDFs foram apagados depois de convertidos.
- Conferência de repetição: `dup2.py` compara pedaços de 30 caracteres de cada `original` com todo o `conteudo/` (nada repetido); retirados antes de gravar, por já estarem em Dt 14: Clemente, *Strom.* VII, 18, 109-110 e Cirilo, *De adoratione* XIV (PG 68, 916-917).
- Procópio (OCR ruim) e Efrém (latim de Assemani em OCR de colunas) não foram usados; Afraates e os siríacos não entram (proibidos ou ilegíveis).
- Colunas da PG: vêm dos marcadores do texto digital do khazarzar, sem conferir na imagem; a numeração dos escritos de Teodoreto e de Hesíquio segue edições modernas, sem colunas (citação curta). Marcas de página, rodapés do texto digital e números de seção foram tirados do `original`; palavras partidas pelo texto digital foram juntadas à mão; os caracteres ∆ e µ do texto digital foram trocados por Δ e μ.

## Quem não comenta ou só de passagem
- Cirilo, *Glaphyra*: sem parte sobre Lv 11 (confirmado na base). Crisóstomo, *In Acta* 22-23 (visão de Pedro): fala do episódio, não do versículo do Levítico; fora.
- Atanásio, *Hom. in illud Ite in castellum* (burro impuro que não rumina): obra de autenticidade duvidosa e só alusão; fora. Crisóstomo, *In 1 Tim.* (ruminar = meditar a fé): só a palavra, sem o Levítico; fora.
- Cirilo, *De adoratione* XIV, PG 68, 929-933 (águia, gavião, rato…): alegoria animal por animal; fora. Procópio, Efrém: ver acima.
- Já publicados em Dt 14 e retirados: Clemente, *Strom.* VII, 18; Cirilo, *De ad.* XIV (Mc 7,15 e At 10).

## Observações

Autores: teodoreto 2, cirilo-alexandria 2, ireneu 1, origenes 1, barnabe 1 (nenhum passa de um terço de 7).
Os achados de Teodoreto, Hesíquio, Barnabé e do pseudo-Crisóstomo (*Hypapante*) vêm de edições modernas: `direitos: citação curta`, no máximo três frases.
Ireneu, *Adv. haer.* V, 8, 3 só existe em latim e armênio (o grego se perdeu): o `original` é o latim da ed. Harvey (OCR do archive.org com «æ» restabelecido onde o OCR traz «z»; as notas de rodapé da página foram cortadas). Se for preciso conferir, ver Harvey II, pp. 340-341.

## Autores novos

Nenhum novo (todos já estão em `autores.json`).

## Para o `proximos.md` (outros capítulos do Levítico)
- Lv 18: Clemente, *Paed.* II, 10, 83-86 (a lebre e a hiena, de Barnabé 10, aplicados à pederastia e ao adultério).
- Lv 19,2 e 20,26 («sede santos»): Cirilo, *Cartas pascais* 7 (PG 77, 533), 9 (PG 77, 601) e 18 (PG 77, 804); Eusébio, *Dem. ev.* VIII, 2, 40-41 (só Cristo é «santo dos santos», os outros santos por participação); Cirilo, *Glaphyra* (PG 69, 665).
- Lv 5,2 e 7,21: Cirilo, *De ad.* XIV, PG 68, 936-937 (tocar o morto = comunhão com o pecador) já entrou aqui (Lv 11,39-40); não repetir.
- Lv 22: Teodoreto, *Quaest. in Lev.* XXXI (sem leitura minha).
