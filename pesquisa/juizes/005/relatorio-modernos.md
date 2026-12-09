# Jz 5: relatório do grupo modernos

Arquivo: `achados-modernos.json`, 9 achados. Trechos: 1: 2, 2: 4, 3: 3.
Autores: Dionísio, o Cartuxo 3, Santo Antônio de Pádua 2, São John Henry Newman 2, São João Paulo II 1, Jacques-Bénigne Bossuet 1.

## O que entrou
- `antonio-sermones-39-jz5-1-o-cantico-de-gratidao` (trecho 1, v. 1, rel. 2): Depois de uma vitória, Débora cantou ao Senhor, como Maria e Judite: aprendemos a render a Deus cânticos de louvor e ação de graças pelos bens recebidos.
- `dionisio-enarr-jz5-2-oferecer-se-e-dom-de-deus` (trecho 1, v. 2, rel. 3): Os que se ofereceram de boa vontade correram um perigo real aos olhos humanos, mas devem bendizer o Senhor: a vitória não foi das suas forças, e até a coragem de ir foi dom de Deus, firmado na promessa de Débora.
- `newman-pps3-13-jz5-12-acorda-debora-e-o-repouso` (trecho 2, v. 12, rel. 3): Depois da tibieza que levara à ruína, o brado «Desperta, Débora; levanta-te, Barac» foi obedecido: as tribos se uniram e venceram na força do Senhor, e veio a paz.
- `antonio-sermones-23-jz5-16-entre-os-dois-termos` (trecho 2, v. 16, rel. 3): Quem fica «entre os dois termos» ouvindo os rebanhos é o que vive para os prazeres do corpo, sem pensar no começo nem no fim da vida; a voz dos sentidos parece inocente, mas é assobio de serpente.
- `dionisio-enarr-jz5-20-os-astros-e-os-anjos-contra-sisara` (trecho 2, v. 20, rel. 3): O céu combateu por Israel: Deus abateu os inimigos com tempestade, e as estrelas podem ser lidas como astros que cooperaram ou como anjos que ajudaram orando; a vitória difere da de Josué, em que o sol parou.
- `bossuet-anges-gardiens-jz5-20-les-etoiles-ont-combattu` (trecho 2, v. 20, rel. 3): Bossuet lê as estrelas que combateram contra Sísara como os anjos, que vêm em nosso socorro sem perder a glória que têm no céu.
- `joao-paulo-ii-aud-1996-03-27-jael-benedita-e-maria` (trecho 3, v. 24, rel. 3): O louvor de Débora a Jael é retomado, no Novo Testamento, por Isabel na Visitação: «Tu és bendita entre as mulheres».
- `dionisio-enarr-jz5-31-desejo-da-perdicao-e-zelo-de-amor` (trecho 3, v. 31, rel. 3): O «pereçam os teus inimigos» é pedido por zelo da justiça e amor espiritual, não por rancor: que os ímpios sejam contidos para não pecarem mais; e os que amam o Senhor brilharão como o sol, na graça e depois na glória.
- `newman-pps3-13-jz5-31-o-zelo-que-nao-e-espada` (trecho 3, v. 31, rel. 3): Newman lê o «pereçam os teus inimigos» de Débora como o zelo pela glória de Deus e o horror ao pecado, que o cristão deve ter; mas não deve tomar a espada: Pedro foi repreendido pelo uso dela, não pelo zelo.

## Como se procurou
- Partiu-se de `BASE.md` e de `base/` (só Tomás, Lápide e as pistas de Escrivá e dos Papas eram do grupo; o resto é dos latinos e gregos).
- Web: Corpus Thomisticum inteiro (237 páginas dos comentários bíblicos, mais o *De regno* e o *Scriptum*; as 83 páginas da *Suma* já estavam em cache), vatican.va (Papas, audiências), Documenta Catholica Omnia (Antônio de Pádua), newmanreader.org, e os caches de `PRINC/pesquisa/cache/` (Lourenço de Bríndisi vv. 1–15, Belarmino t. 1–12, Bossuet, Vianney, Sales, Granada, Antônio, Newman, Escrivá), varridos por script por Jael/Débora/Barac/Sísara/Aod/Eglon/Otoniel/Acsa/Adonibezec/Boquim/Meroz e por referência «Juízes N» (latim, francês, espanhol, italiano, inglês).
- **Dionísio, o Cartuxo**: o texto vem do tomo 3 das *Opera omnia* (archive.org, `doctorisecstati02denigoog`, cópia em `PRINC/pesquisa/cache/juizes1-5/modernos/dionisio-t3.txt`; mesmo item que já estava em `cache/josue/modernos18/dion/`). O OCR do Google mistura as duas colunas e as letras da margem; limpei à mão cada excerto. **Não conferi na imagem.** A numeração dele de capítulos difere da nossa (o «cap. IV» dele vai de Jz 3,12 a 4,24).
- Cache novo só o `dionisio-t3.txt`; scripts em `~/.cache/taioe-cont-jz1-5/modernos/` (`jz5.py` … `jz1.py` geram os JSON; `common.py` confere cada `original` contra o texto da fonte).
- Texto digital limpo, conferido letra a letra por script: Tomás (Corpus Thomisticum), Antônio de Pádua (Documenta Catholica Omnia), Newman, João Paulo II e Francisco (vatican.va). Só por OCR, sem conferir na imagem: Dionísio, Lápide, Bossuet, Belarmino, Lourenço, Vianney (OCR do archive.org, corrigidos só erros evidentes).
- Direitos: tudo domínio público, menos João Paulo II e Francisco (citação curta, 1 a 2 frases). Tomás: o texto latino do Corpus Thomisticum segue a edição leonina; manter «domínio público» como nos lotes anteriores, mas vale conferir antes do site.

## Quem não comenta (ou ficou de fora)
- Escrivá: *Amigos de Deus* 286 só nomeia Débora entre as heroínas do Antigo Testamento («Judit, Ester, Débora»), sem dizer nada do cântico: não entra. Francisco de Sales, Granada, Teresa de Ávila, Boaventura, Afonso, Catecismo: nada de Jz 5 nos textos em cache.
- Tomás, *Suma* I q. 108 a. 7 s.c. («Judic. V, stellae manentes in ordine… exponitur de Angelis») e *Super Io.* 15 lect. 3 / *Super I Cor.* 15 lect. 6 (Jz 5,20 só como citação de passagem): fora, porque giram em «ordine et cursu suo», palavras da Vulgata que o nosso texto não tem («das suas órbitas»); o sentido (as estrelas = anjos) já vem em Bossuet e em Dionísio.
- Antônio de Pádua, sermões 36 e 69 (Jz 5,24-26: Jael = Maria, a estaca = a virgindade, o martelo = a cruz) e 57 (Jz 5,9-10: «nitentes asini» = corpos dos religiosos): alegoria peça por peça, ficaram de fora (pista).
- Dionísio, mesmo capítulo: ficaram de fora Jz 5,9 (o perigo espiritual que ninguém deve correr), 5,24 (Jael «benedicta», não «mais santa que as outras», como a Virgem) e a leitura mística do cântico (Débora = a Igreja); o autor já está no limite de um terço.
- Meroz (5,23) e Bendita Jael (5,24, fora o João Paulo II): sem texto moderno bom achado; Gregório e Bernardo são do grupo latinos.

## Autores novos
Nenhum: todos já estão em `ferramentas/autores.json` (Dionísio, o Cartuxo; Tomás; Antônio de Pádua; Newman; João Paulo II; Francisco; Bossuet; Belarmino; Lourenço de Bríndisi; Vianney; Lápide).

## Outros capítulos de Juízes (para o `proximos.md`)
- Jz 1: Newman, PPS III 13 (entrou), Antônio de Pádua sermões 43 (Acsa) e 44 («Judas ascendet»).
- Jz 3: Francisco, EG 187 (Jz 3,15); Tomás, *De regno* I, 7 (Aod e Eglon); Lourenço, vv. 11 e 14 (Aod ambidestro).
- Jz 6–8 (Gedeão): o tomo 3 de Dionísio está em cache (`dionisio-t3.txt`, a partir da linha ~19080); Tomás, *Super Hb.* 11 lect. 7 comenta Gedeão, Barac, Sansão e Jefté.
- Jz 14–16 (Sansão): Antônio de Pádua, sermões 22 (Jz 14,18), 25 (Jz 15,8), 59 (Jz 14,5-6) e o de são Pedro e são Paulo (Jz 16,9).
- Jz 11 (Jefté): Tomás, *Suma* II-II q. 88 a. 2 (já na base).
