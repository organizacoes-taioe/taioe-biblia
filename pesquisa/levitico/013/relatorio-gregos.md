# Lv 13: relatório do grupo gregos

## O que entrou (11 achados)

- `teodoreto-quest-lv-xv-o-corpo-mostra-a-alma` (trecho 1; rel. 2; citação curta): Teodoreto: a Lei da lepra mostra, pelas doenças do corpo, as enfermidades da alma; o sacerdote que discerne a lepra figura o juiz dos pecados.
- `teodoreto-quest-lv-xvi-o-todo-leproso-esta-puro` (trecho 1; rel. 2; citação curta): Teodoreto: a Lei é cheia de humanidade; quem já está todo branco deixa de ser isolado, não porque seja são, mas porque já não contamina ninguém.
- `clemente-paed-iii-11-54-a-cor-simples-da-verdade` (trecho 1; rel. 2; domínio público): Clemente: a Lei rejeita o variegado, como a serpente, e declara puro quem ficou todo branco: figura da alma que deixa a astúcia e ama a cor simples da verdade.
- `origenes-selecta-lv13-2-a-cicatriz-do-pecado` (trecho 1; rel. 2; domínio público): O escólio liga a marca da pele à alma: mesmo curada, a ferida do pecado pode deixar uma cicatriz.
- `crisostomo-sacerdocio-iii-6-lepra-do-corpo-e-da-alma` (trecho 1; rel. 3; domínio público): Crisóstomo: os sacerdotes antigos só examinavam os leprosos já curados; os da Nova Aliança receberam o poder de eliminar a impureza da alma.
- `crisostomo-mt-hom-25-cristo-toca-o-leproso` (trecho 1; rel. 3; domínio público): Cristo toca o leproso, que a Lei mandava manter à distância: não contrai a impureza, mas purifica; o que se deve temer é a lepra da alma, o pecado.
- `cirilo-adoracao-xv-lv13-39-o-eczema-esta-puro` (trecho 2; rel. 3; domínio público): Cirilo: o eczema e a calvície, que a Lei declara puros, figuram as faltas pequenas de que nem os bons escapam; Deus, que conhece a nossa formação, as perdoa.
- `cirilo-adoracao-xv-lv13-45-46-vestes-boca-e-acampamento` (trecho 3; rel. 3; domínio público): Cirilo explica os sinais do leproso: as vestes soltas e a cabeça descoberta, o pecado sem disfarce; a boca coberta, a falta de defesa diante de Deus; o acampamento, a assembleia dos santos de que se fica excluído.
- `origenes-selecta-lv13-45-nao-encobrir-os-pecados` (trecho 3; rel. 2; domínio público): As vestes soltas do leproso ensinam a não encobrir os pecados, como um túmulo caiado; a boca coberta, a perda da liberdade de falar; o acampamento, o coro dos santos.
- `nazianzeno-or-14-35-869-os-leprosos-expulsos` (trecho 3; rel. 3; domínio público): Gregório descreve os leprosos do seu tempo, expulsos das cidades, das casas e até da água: a separação de Lv 13,46 tornada cruel, que ele pede aos cristãos que curem pela misericórdia.
- `teodoreto-quest-lv-xviii-a-lepra-das-vestes-e-a-misericordia` (trecho 4; rel. 2; citação curta): Teodoreto: Deus feria as vestes e as casas, não as pessoas, quando os homens pecavam: sinal do seu amor, que oferece assim o remédio aos donos.

## Como se procurou
- Base do capítulo (`base/`, `BASE.md`, `_pistas-gregos-pistas.md`) e o mapa `pesquisa/fontes/levitico.md`.
- Varredura por frases da LXX de Lv 11–15 (diqueli/ruminar, «sede santos», parto e purificação, aves, cedro e carmesim, orelha/polegar/pé, lepra das casas, fluxo, orla do manto, Morada) em cerca de 1.500 textos gregos já convertidos no cache dos lotes anteriores (Atanásio, Basílio, Clemente, Cirilo de Alexandria (todas as obras), Cirilo de Jerusalém, Crisóstomo (as ~400 obras), Dídimo, Epifânio, Eusébio, Nazianzeno, Nissa, Orígenes, Teodoreto, Máximo, Damasceno, Macário e outros); script `scan.py` e saída em `~/.cache/taioe-cont-lv11-15/gregos/hits/`.
- Baixados do khazarzar, para este lote: Barnabé, Clemente (*Paedagogus*, *Stromata*), Ireneu (livro V e fragmentos), Hesíquio (homilias da Hypapante); os PDFs foram apagados depois de convertidos.
- Conferência de repetição: `dup2.py` compara pedaços de 30 caracteres de cada `original` com todo o `conteudo/` (nada repetido); retirados antes de gravar, por já estarem em Dt 14: Clemente, *Strom.* VII, 18, 109-110 e Cirilo, *De adoratione* XIV (PG 68, 916-917).
- Procópio (OCR ruim) e Efrém (latim de Assemani em OCR de colunas) não foram usados; Afraates e os siríacos não entram (proibidos ou ilegíveis).
- Colunas da PG: vêm dos marcadores do texto digital do khazarzar, sem conferir na imagem; a numeração dos escritos de Teodoreto e de Hesíquio segue edições modernas, sem colunas (citação curta). Marcas de página, rodapés do texto digital e números de seção foram tirados do `original`; palavras partidas pelo texto digital foram juntadas à mão; os caracteres ∆ e µ do texto digital foram trocados por Δ e μ.

## Quem não comenta ou só de passagem
- Orígenes, *Adnotationes* sobre Lv 13,9-17 (a lepra, o «χρὼς ζῶν» e o lógos que cresce) e o fragmento grego da *Hom.* 8 (as cicatrizes da alma): lidos; o primeiro é obscuro e o segundo repete o que entrou do *Selecta*; fora. A *Adnotatio* sobre Lv 13,45 é cópia de Teodoreto XVII, por isso não entrou como de Orígenes; Teodoreto XVII (a cabeça descoberta) ficou fora por repetir Cirilo e Orígenes.
- Nissa, *De beneficentia*: não trata do leproso (sem a palavra); Basílio, *Hom. in famem*: não achei no cache.
- Cirilo, *Glaphyra*, Lv 14,33 ss. (a Sinagoga como casa leprosa) e Teodoreto XVIII (Israel como casa leprosa): leitura anti-judaica; só o trecho neutro de Cirilo entrou (em Lv 14).

## Observações

Autores: teodoreto 3, origenes 2, crisostomo 2, cirilo-alexandria 2, clemente-alexandria 1, nazianzeno 1 (nenhum passa de um terço de 11).
Os achados de Teodoreto, Hesíquio, Barnabé e do pseudo-Crisóstomo (*Hypapante*) vêm de edições modernas: `direitos: citação curta`, no máximo três frases.


## Autores novos

Nenhum novo (todos já estão em `autores.json`).

## Para o `proximos.md` (outros capítulos do Levítico)
- Lv 14: Crisóstomo, *In Mt.* 25 (Mt 8,4: «mostra-te ao sacerdote»), já em Lv 14; e o pseudo-Crisóstomo *In centurionem* (a lepra da casa).
- Lv 16: Orígenes, fragmento grego da *Hom.* (GCS 29, p. 409): as duas aves comparadas com os dois bodes de Lv 16.
- Lv 21,18-20: Nazianzeno, *Or.* 2 (os defeitos do corpo do sacerdote).
