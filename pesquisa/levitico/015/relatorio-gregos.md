# Lv 15: relatório do grupo gregos

## O que entrou (6 achados)

- `teodoreto-quest-lv-xx-nada-natural-e-impuro-de-verdade` (trecho 1; rel. 2; citação curta): Teodoreto: as impurezas naturais de Lv 15 não são verdadeiras manchas, como mostra a Lei, que só manda quebrar o vaso de barro e limpar o de bronze; o matrimônio, diz o Apóstolo, é honroso.
- `teodoreto-quest-lv-xxi-a-morada-e-o-involuntario` (trecho 3; rel. 2; citação curta): Teodoreto: Lv 15,31 dá a razão destas leis, a santidade da Morada de Deus; se até o involuntário contamina, muito mais mancha o que é voluntário.
- `cirilo-adoracao-xv-lv15-4-12-quem-toca-o-piche` (trecho 1; rel. 2; domínio público): Cirilo: a impureza que passa pelo toque ensina a evitar as más companhias, que contagiam pela simples proximidade espiritual.
- `cirilo-adoracao-xv-lv15-31-a-morada-e-os-purificados` (trecho 3; rel. 2; domínio público): Cirilo: as impurezas do corpo são figura das do coração; purificados por Cristo, já não contaminamos a santa Morada de Deus e o adoramos puros nas igrejas.
- `crisostomo-mt-hom-31-a-mulher-que-se-julgava-impura` (trecho 2; rel. 3; domínio público): Crisóstomo explica por que a mulher de Mc 5 se aproxima às escondidas: a Lei a tinha por impura; o Senhor a traz ao meio para tirar-lhe o medo e dar a todos o exemplo da sua fé.
- `pseudo-crisostomo-fluxo-de-sangue-a-voz-da-mulher` (trecho 2; rel. 2; domínio público): A homilia põe na boca da mulher de Lc 8 o que a Lei de Lv 15 a fazia sentir: impura, repelida pela multidão; ela confia no médico vindo do céu, que cura sem se manchar.

## Como se procurou
- Base do capítulo (`base/`, `BASE.md`, `_pistas-gregos-pistas.md`) e o mapa `pesquisa/fontes/levitico.md`.
- Varredura por frases da LXX de Lv 11–15 (diqueli/ruminar, «sede santos», parto e purificação, aves, cedro e carmesim, orelha/polegar/pé, lepra das casas, fluxo, orla do manto, Morada) em cerca de 1.500 textos gregos já convertidos no cache dos lotes anteriores (Atanásio, Basílio, Clemente, Cirilo de Alexandria (todas as obras), Cirilo de Jerusalém, Crisóstomo (as ~400 obras), Dídimo, Epifânio, Eusébio, Nazianzeno, Nissa, Orígenes, Teodoreto, Máximo, Damasceno, Macário e outros); script `scan.py` e saída em `~/.cache/taioe-cont-lv11-15/gregos/hits/`.
- Baixados do khazarzar, para este lote: Barnabé, Clemente (*Paedagogus*, *Stromata*), Ireneu (livro V e fragmentos), Hesíquio (homilias da Hypapante); os PDFs foram apagados depois de convertidos.
- Conferência de repetição: `dup2.py` compara pedaços de 30 caracteres de cada `original` com todo o `conteudo/` (nada repetido); retirados antes de gravar, por já estarem em Dt 14: Clemente, *Strom.* VII, 18, 109-110 e Cirilo, *De adoratione* XIV (PG 68, 916-917).
- Procópio (OCR ruim) e Efrém (latim de Assemani em OCR de colunas) não foram usados; Afraates e os siríacos não entram (proibidos ou ilegíveis).
- Colunas da PG: vêm dos marcadores do texto digital do khazarzar, sem conferir na imagem; a numeração dos escritos de Teodoreto e de Hesíquio segue edições modernas, sem colunas (citação curta). Marcas de página, rodapés do texto digital e números de seção foram tirados do `original`; palavras partidas pelo texto digital foram juntadas à mão; os caracteres ∆ e µ do texto digital foram trocados por Δ e μ.

## Quem não comenta ou só de passagem
- Orígenes: sem trecho grego sobre Lv 15 (confirmado na base). Procópio, Efrém: ver acima.
- Clemente, *Strom.* II, 14, 61: cita «o que tem fluxo involuntário» só de passagem, numa lista de atos involuntários; fora.
- Cirilo, *De adoratione* XV, PG 68, 1001 e 1004: a parte sobre a emissão noturna e o casamento entra em detalhes; deixei só as partes sobre as más companhias (v. 4-12) e a Morada (v. 31).
- Cirilo, *Comm. in Lc.* (a hemorroíssa e a Sinagoga): alegoria de sinagoga e Igreja; fora. Eusébio, *HE* VII, 18 (a estátua de Paneas): não liga ao versículo.

## Observações

Autores: teodoreto 2, cirilo-alexandria 2, crisostomo 1, pseudo-crisostomo 1 (nenhum passa de um terço de 6).
Os achados de Teodoreto, Hesíquio, Barnabé e do pseudo-Crisóstomo (*Hypapante*) vêm de edições modernas: `direitos: citação curta`, no máximo três frases.


## Autores novos

- **Pseudo-Crisóstomo** (`pseudo-crisostomo`; chave em `autores.json`: «Autor antigo (obra atribuída a São João Crisóstomo)»): sobre: «homilia grega transmitida entre as obras de São João Crisóstomo (na PG, entre as espúrias); a autoria é discutida»; datas: séc. IV–V; oriental: sim. Obras usadas: *In centurionem* (PG 61, 771), *In sanguinis fluxu laborantem* (PG 64, 19), *Oratio de hypapante* (a homilia da Hypapante «dita em Antioquia»; texto digital sem colunas).

## Para o `proximos.md` (outros capítulos do Levítico)
- Lv 12: Cirilo, *De ad.* XV, PG 68, 1004-1005 (Lv 12,2-8 citado por inteiro).
- Mc 5 / Mt 9: Crisóstomo, *In Mt.* 31 e o pseudo-Crisóstomo entraram aqui (Lv 15,19-27); para Mc 5 em outro lugar, usar Pedro Crisólogo (latinos).
