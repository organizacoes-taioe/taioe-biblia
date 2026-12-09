# Jz 1: relatório do grupo modernos

Arquivo: `achados-modernos.json`, 6 achados. Trechos: 1: 5, 2: 1.
Autores: Dionísio, o Cartuxo 2, São John Henry Newman 1, São Tomás de Aquino 1, Santo Antônio de Pádua 1, Cornélio a Lápide 1.

## O que entrou
- `dionisio-enarr-jz1-7-como-fiz-assim-deus-me-pagou` (trecho 1, vv. 6–7, rel. 3): Adonibezec reconhece no seu castigo a justiça de Deus: pelo que pecou, por isso é punido (Sb 11,17); Dionísio nota que, se o aceitou arrependido, não se perdeu.
- `lapide-jz1-6-os-polegares-cortados-de-adonibezec` (trecho 1, vv. 6–7, rel. 2): Lápide explica a mutilação de Adonibezec: pena de talião, por ter feito o mesmo a setenta reis, e golpe que impede de combater e de fugir, além de marca de covardia.
- `tomas-super-mt-5-2-as-fontes-de-cima-e-de-baixo` (trecho 1, vv. 14–15, rel. 3): Tomás vê nas fontes de cima e de baixo, pedidas por Acsa, as duas lágrimas do cristão: o pranto pelos pecados e o pranto pelo exílio da pátria celeste.
- `antonio-sermones-43-jz1-15-acsa-chora-a-agua-de-cima` (trecho 1, vv. 14–15, rel. 2): Antônio lê a água de cima, pela qual Acsa chora sobre o jumento, como a suavidade da contemplação: a alma a alcança quando reprime a carne e se volta, com devoção, para Deus.
- `dionisio-enarr-jz1-19-os-carros-de-ferro-e-a-pouca-fe` (trecho 1, v. 19, rel. 3): Judá tomou a montanha com o auxílio de Deus; os carros de ferro da planície não o detiveram por serem invencíveis, mas por faltar a fé de esperar da virtude divina o que a natureza parecia negar.
- `newman-pps3-13-jz1-28-nao-expulsaram-e-cairam` (trecho 2, vv. 27–33, rel. 3): Newman liga os cananeus tolerados em Jz 1 à apostasia e à ruína de Jz 2: a indolência e a infidelidade levam à covardia, ao culto de outros deuses e à derrota.

## Como se procurou
- Partiu-se de `BASE.md` e de `base/` (só Tomás, Lápide e as pistas de Escrivá e dos Papas eram do grupo; o resto é dos latinos e gregos).
- Web: Corpus Thomisticum inteiro (237 páginas dos comentários bíblicos, mais o *De regno* e o *Scriptum*; as 83 páginas da *Suma* já estavam em cache), vatican.va (Papas, audiências), Documenta Catholica Omnia (Antônio de Pádua), newmanreader.org, e os caches de `PRINC/pesquisa/cache/` (Lourenço de Bríndisi vv. 1–15, Belarmino t. 1–12, Bossuet, Vianney, Sales, Granada, Antônio, Newman, Escrivá), varridos por script por Jael/Débora/Barac/Sísara/Aod/Eglon/Otoniel/Acsa/Adonibezec/Boquim/Meroz e por referência «Juízes N» (latim, francês, espanhol, italiano, inglês).
- **Dionísio, o Cartuxo**: o texto vem do tomo 3 das *Opera omnia* (archive.org, `doctorisecstati02denigoog`, cópia em `PRINC/pesquisa/cache/juizes1-5/modernos/dionisio-t3.txt`; mesmo item que já estava em `cache/josue/modernos18/dion/`). O OCR do Google mistura as duas colunas e as letras da margem; limpei à mão cada excerto. **Não conferi na imagem.** A numeração dele de capítulos difere da nossa (o «cap. IV» dele vai de Jz 3,12 a 4,24).
- Cache novo só o `dionisio-t3.txt`; scripts em `~/.cache/taioe-cont-jz1-5/modernos/` (`jz5.py` … `jz1.py` geram os JSON; `common.py` confere cada `original` contra o texto da fonte).
- Texto digital limpo, conferido letra a letra por script: Tomás (Corpus Thomisticum), Antônio de Pádua (Documenta Catholica Omnia), Newman, João Paulo II e Francisco (vatican.va). Só por OCR, sem conferir na imagem: Dionísio, Lápide, Bossuet, Belarmino, Lourenço, Vianney (OCR do archive.org, corrigidos só erros evidentes).
- Direitos: tudo domínio público, menos João Paulo II e Francisco (citação curta, 1 a 2 frases). Tomás: o texto latino do Corpus Thomisticum segue a edição leonina; manter «domínio público» como nos lotes anteriores, mas vale conferir antes do site.

## Quem não comenta (ou ficou de fora)
- Jz 1 é fraco entre os modernos. Nada achado em: Papas, Catecismo, Escrivá, Sales, Granada, Bossuet, Belarmino, Lourenço, Vianney, Teresa.
- Antônio de Pádua, sermão 44 (Jz 1,1-2: «Judá subirá», Judá = a confissão, Canaã = o diabo ciumento): alegoria por nomes, fora. Dionísio, mesmo capítulo: ficaram de fora Jz 1,1-2 (Judá, dux belli, e a controvérsia com Nicolau de Lira), Jz 1,16 (os quenitas; palavra que o nosso texto vê diferente da Vulgata: «com Amalec» não aparece) e o sentido místico (os Apóstolos são os juízes).
- Acsa (Jz 1,15 = Js 15,19): o Tomás do *Super Mt.* 5 lect. 2 e o Antônio do sermão 43 não estão em `conteudo/josue/015.json` (lá só há Gregório Magno e Guerrico de Igny sobre as duas compunções); conferido por busca de texto.

## Autores novos
Nenhum: todos já estão em `ferramentas/autores.json` (Dionísio, o Cartuxo; Tomás; Antônio de Pádua; Newman; João Paulo II; Francisco; Bossuet; Belarmino; Lourenço de Bríndisi; Vianney; Lápide).

## Outros capítulos de Juízes (para o `proximos.md`)
- Jz 2: Newman, PPS III 13 também cita Jz 2,11-15 (já usado em Jz 1); Dionísio, Lápide, Tomás (*Super Mt.* 4) e Lourenço têm as razões de Deus deixar as nações (Jz 2,21-22, em `002/achados-modernos.json`).
- Jz 3 a 5: ver os `achados-modernos.json` de cada capítulo; Jz 3,15 (Francisco, EG 187) e Jz 4,4 (Tomás *Suma* II-II q. 177 a. 2) são os de maior interesse.
- Jz 6 em diante: o tomo 3 de Dionísio (`PRINC/pesquisa/cache/juizes1-5/modernos/dionisio-t3.txt`) cobre Juízes e Rute (comentário por versículo, com «sentido místico» no fim de cada capítulo dele).
