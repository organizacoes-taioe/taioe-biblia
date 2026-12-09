# Jz 2: relatório do grupo modernos

Arquivo: `achados-modernos.json`, 6 achados. Trechos: 1: 1, 2: 5.
Autores: Dionísio, o Cartuxo 3, Cornélio a Lápide 1, São Tomás de Aquino 1, São Lourenço de Bríndisi 1.

## O que entrou
- `dionisio-enarr-jz2-4-o-anjo-que-repreende-e-o-choro` (trecho 1, vv. 1–5, rel. 3): O choro de Boquim nasce de uma compunção que abala o coração; o anjo mostra o melhor modo de levar alguém ao bem: lembrar-lhe os benefícios divinos e a sua ingratidão.
- `dionisio-enarr-jz2-10-quem-nao-conhece-o-senhor` (trecho 2, vv. 10–13, rel. 3): Quem diz conhecer o Senhor e o nega com as obras serve a outros deuses: o que mais se ama é o deus de cada um (a honra, o dinheiro, a carne, o ventre).
- `dionisio-enarr-jz2-18-o-senhor-ouvia-os-gemidos` (trecho 2, vv. 16–18, rel. 3): Depois dos efeitos da justiça, o Senhor mostra a clemência que lhe é própria: ouve os gemidos, perdoa e, muitas vezes, antecipa-se aos que não se arrependiam, dando-lhes entendimento pela aflição.
- `lapide-jz2-22-por-que-deus-deixou-os-cananeus` (trecho 2, vv. 21–23, rel. 3): Lápide reúne as razões de Deus para deixar os cananeus: castigar a idolatria, forçar Israel a voltar a Ele com a aflição, não deixar a terra despovoada e livrar o povo do ócio, causa de toda malícia.
- `tomas-super-mt-4-1-tentados-para-ficar-mais-fortes` (trecho 2, vv. 21–23, rel. 2): Tomás dá cinco razões da tentação depois da graça; entre elas, tornar o fiel mais forte, como os soldados se fortalecem pela experiência, e recorda por que Deus deixou inimigos com Israel.
- `lourenco-quadragesimale-3-jz2-22-as-nacoes-e-o-ocio` (trecho 2, vv. 21–23, rel. 2): Lourenço, falando da tribulação que purifica os eleitos como o fogo ao ouro, explica que o Senhor deixou muitos cananeus para Israel lutar sem parar e não definhar no ócio.

## Como se procurou
- Partiu-se de `BASE.md` e de `base/` (só Tomás, Lápide e as pistas de Escrivá e dos Papas eram do grupo; o resto é dos latinos e gregos).
- Web: Corpus Thomisticum inteiro (237 páginas dos comentários bíblicos, mais o *De regno* e o *Scriptum*; as 83 páginas da *Suma* já estavam em cache), vatican.va (Papas, audiências), Documenta Catholica Omnia (Antônio de Pádua), newmanreader.org, e os caches de `PRINC/pesquisa/cache/` (Lourenço de Bríndisi vv. 1–15, Belarmino t. 1–12, Bossuet, Vianney, Sales, Granada, Antônio, Newman, Escrivá), varridos por script por Jael/Débora/Barac/Sísara/Aod/Eglon/Otoniel/Acsa/Adonibezec/Boquim/Meroz e por referência «Juízes N» (latim, francês, espanhol, italiano, inglês).
- **Dionísio, o Cartuxo**: o texto vem do tomo 3 das *Opera omnia* (archive.org, `doctorisecstati02denigoog`, cópia em `PRINC/pesquisa/cache/juizes1-5/modernos/dionisio-t3.txt`; mesmo item que já estava em `cache/josue/modernos18/dion/`). O OCR do Google mistura as duas colunas e as letras da margem; limpei à mão cada excerto. **Não conferi na imagem.** A numeração dele de capítulos difere da nossa (o «cap. IV» dele vai de Jz 3,12 a 4,24).
- Cache novo só o `dionisio-t3.txt`; scripts em `~/.cache/taioe-cont-jz1-5/modernos/` (`jz5.py` … `jz1.py` geram os JSON; `common.py` confere cada `original` contra o texto da fonte).
- Texto digital limpo, conferido letra a letra por script: Tomás (Corpus Thomisticum), Antônio de Pádua (Documenta Catholica Omnia), Newman, João Paulo II e Francisco (vatican.va). Só por OCR, sem conferir na imagem: Dionísio, Lápide, Bossuet, Belarmino, Lourenço, Vianney (OCR do archive.org, corrigidos só erros evidentes).
- Direitos: tudo domínio público, menos João Paulo II e Francisco (citação curta, 1 a 2 frases). Tomás: o texto latino do Corpus Thomisticum segue a edição leonina; manter «domínio público» como nos lotes anteriores, mas vale conferir antes do site.

## Quem não comenta (ou ficou de fora)
- Escrivá, Sales, Granada, Belarmino, Bossuet, Teresa, Boaventura, Afonso, Catecismo, Papas: nada de Jz 2 achado. Liturgia: Jz 2,11-19 (Missa, 2.ª-feira da 20.ª semana do TC, ano I) e Jz 2,6–3,4 (Ofício das Leituras) só como pista de uso; não procurei os responsórios (Liturgia das Horas em latim, 1971, não está online em texto limpo).
- Papas: João Paulo II, Bento XVI e Francisco não citam Jz 2,10 (procurei a geração «que não conhecia o Senhor» em vatican.va sem sucesso).
- Tomás: só o *Super Mt.* 4 (a tentação que fortalece, com Jz 3,1-2), e a *Suma* III q. 69 a. 3 (em Jz 3). Dionísio já tem 3 dos 6: acima de um terço, por falta de outros modernos neste capítulo.

## Autores novos
Nenhum: todos já estão em `ferramentas/autores.json` (Dionísio, o Cartuxo; Tomás; Antônio de Pádua; Newman; João Paulo II; Francisco; Bossuet; Belarmino; Lourenço de Bríndisi; Vianney; Lápide).

## Outros capítulos de Juízes (para o `proximos.md`)
- Jz 1: Newman, PPS III 13 (a indolência e a apostasia, Jz 1,28-32 + 2,11-15); Antônio de Pádua sermão 43 (Acsa).
- Jz 3: Antônio de Pádua sermão 38 (as nações que ficam = os vícios que humilham o justo), Tomás *Suma* III q. 69 a. 3.
