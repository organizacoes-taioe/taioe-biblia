# Lv 14: relatório do grupo gregos

## O que entrou (9 achados)

- `cirilo-glaphyra-lv14-3-o-sacerdote-sai-ao-leproso` (trecho 1; rel. 3; domínio público): Cirilo: o sacerdote que sai do acampamento ao encontro do leproso figura Cristo, que visita os que estavam fora da cidade santa e os purifica pelo batismo e pela sua morte.
- `cirilo-glaphyra-lv14-6-7-a-ave-viva-e-a-morte-do-verbo` (trecho 1; rel. 3; domínio público): Das duas aves, uma é imolada e a outra, mergulhada no sangue, sai ilesa: figura de Cristo, que morre na carne e continua vivo no espírito, pois a carne que assumiu é própria dele.
- `teodoreto-quest-lv-xix-o-oleo-no-ouvido-na-mao-e-no-pe` (trecho 2; rel. 2; citação curta): Teodoreto: o óleo sobre a orelha, a mão e o pé direitos do leproso purificado consagra o ouvido às palavras retas e a mão e o pé às ações retas; na cabeça, consagra a razão.
- `origenes-hom-lv-fr-14-8-9-progresso-na-purificacao` (trecho 1; rel. 2; domínio público): Orígenes: o leproso curado é purificado por etapas (lavar as vestes, raspar o pelo, banhar-se): a purificação é um progresso até a pureza perfeita.
- `crisostomo-mt-hom-25-mostra-te-ao-sacerdote` (trecho 1; rel. 3; domínio público): Crisóstomo: Cristo cura o leproso, mas o manda ao sacerdote, porque a Lei exigia que só o sacerdote declarasse a purificação; assim honra a Lei e faz dos sacerdotes testemunhas do milagre.
- `cirilo-glaphyra-lv14-34-por-que-a-casa-e-o-leproso` (trecho 3; rel. 2; domínio público): Cirilo: a Escritura toma o leproso como imagem da alma que passa do bem ao mal sem perdê-lo todo; e, quando fala de um povo ou de uma cidade, usa a figura da casa, que reúne os que nela moram.
- `pseudo-crisostomo-centuriao-a-casa-leprosa-e-o-sacerdote` (trecho 3; rel. 3; domínio público): O centurião de Mt 8,8 conhecia Lv 14: o sacerdote que entra na casa leprosa declara contaminado tudo o que nela está; por isso recusa a visita do Senhor antes de se purificar.
- `teodoreto-quest-lv-xix-as-duas-aves` (trecho 1; rel. 2; citação curta): Teodoreto: das duas aves, uma imolada e a outra solta no seu sangue, figuram a Paixão de Cristo: a carne recebe a morte, e a divindade faz sua a Paixão da humanidade.
- `origenes-hom-lv-fr-14-5-a-agua-e-o-sangue-do-lado` (trecho 1; rel. 2; domínio público): Orígenes liga a água viva e o sangue da ave imolada à água e ao sangue que saíram do lado de Cristo, e ao Espírito de que fala a primeira carta de João.

## Como se procurou
- Base do capítulo (`base/`, `BASE.md`, `_pistas-gregos-pistas.md`) e o mapa `pesquisa/fontes/levitico.md`.
- Varredura por frases da LXX de Lv 11–15 (diqueli/ruminar, «sede santos», parto e purificação, aves, cedro e carmesim, orelha/polegar/pé, lepra das casas, fluxo, orla do manto, Morada) em cerca de 1.500 textos gregos já convertidos no cache dos lotes anteriores (Atanásio, Basílio, Clemente, Cirilo de Alexandria (todas as obras), Cirilo de Jerusalém, Crisóstomo (as ~400 obras), Dídimo, Epifânio, Eusébio, Nazianzeno, Nissa, Orígenes, Teodoreto, Máximo, Damasceno, Macário e outros); script `scan.py` e saída em `~/.cache/taioe-cont-lv11-15/gregos/hits/`.
- Baixados do khazarzar, para este lote: Barnabé, Clemente (*Paedagogus*, *Stromata*), Ireneu (livro V e fragmentos), Hesíquio (homilias da Hypapante); os PDFs foram apagados depois de convertidos.
- Conferência de repetição: `dup2.py` compara pedaços de 30 caracteres de cada `original` com todo o `conteudo/` (nada repetido); retirados antes de gravar, por já estarem em Dt 14: Clemente, *Strom.* VII, 18, 109-110 e Cirilo, *De adoratione* XIV (PG 68, 916-917).
- Procópio (OCR ruim) e Efrém (latim de Assemani em OCR de colunas) não foram usados; Afraates e os siríacos não entram (proibidos ou ilegíveis).
- Colunas da PG: vêm dos marcadores do texto digital do khazarzar, sem conferir na imagem; a numeração dos escritos de Teodoreto e de Hesíquio segue edições modernas, sem colunas (citação curta). Marcas de página, rodapés do texto digital e números de seção foram tirados do `original`; palavras partidas pelo texto digital foram juntadas à mão; os caracteres ∆ e µ do texto digital foram trocados por Δ e μ.

## Quem não comenta ou só de passagem
- Cirilo, *De adoratione*, PG 68, 1040: cita Nm 6 (o nazireu), não Lv 14.
- Orígenes, *Selecta* sobre Lv 14 (aves, cedro, escarlate, hissopo, os três décimos de farinha): alegoria peça por peça e repete o que Nm 19 já tem; só os dois fragmentos da homilia (as etapas da purificação, a água e o sangue) entraram.
- Teodoreto XVIII (a casa leprosa como Israel): leitura anti-judaica; fora (a questão XVIII entrou em Lv 13, só na parte sobre as vestes).
- Para «o pobre também pode oferecer» (vv. 21-32) não achei texto grego específico; a lacuna fica para os latinos ou os modernos.
- Procópio, Efrém: ver acima.

## Observações

Autores: cirilo-alexandria 3, teodoreto 2, origenes 2, crisostomo 1, pseudo-crisostomo 1 (nenhum passa de um terço de 9).
Os achados de Teodoreto, Hesíquio, Barnabé e do pseudo-Crisóstomo (*Hypapante*) vêm de edições modernas: `direitos: citação curta`, no máximo três frases.


## Autores novos

- **Pseudo-Crisóstomo** (`pseudo-crisostomo`; chave em `autores.json`: «Autor antigo (obra atribuída a São João Crisóstomo)»): sobre: «homilia grega transmitida entre as obras de São João Crisóstomo (na PG, entre as espúrias); a autoria é discutida»; datas: séc. IV–V; oriental: sim. Obras usadas: *In centurionem* (PG 61, 771), *In sanguinis fluxu laborantem* (PG 64, 19), *Oratio de hypapante* (a homilia da Hypapante «dita em Antioquia»; texto digital sem colunas).

## Para o `proximos.md` (outros capítulos do Levítico)
- Lv 16: Cirilo, *Glaphyra* (PG 69, 584-590, o Dia da Expiação) e Orígenes, fragmento da *Hom.* (GCS 29, p. 409, as duas aves e os dois bodes).
- Lv 8 e Êx 29: Teodoreto XIX (o óleo na orelha, mão e pé) já entrou aqui (Lv 14,14-18); lá só se o texto for diferente.
