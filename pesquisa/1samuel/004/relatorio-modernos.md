# Relatório modernos: 1 Sm 4

5 achados em `achados-modernos.json`.

## O que entrou

- `francisco-cotidie-2014-01-16-a-arca-como-magia` (trecho 1, vv. 3,4,5; Papa Francisco, Meditações Quotidianas, 16/01/2014; relevância 3): Francisco vê na arca levada ao acampamento um gesto de magia: o povo buscava uma coisa, não o Senhor, e se sentia seguro sem uma relação viva com a Palavra.
- `francisco-cotidie-2016-01-14-silo-como-habito-cultural` (trecho 1, vv. 1,2,3; Papa Francisco, Meditações Quotidianas, 14/01/2016; relevância 3): Francisco explica a derrota diante dos filisteus: o povo ia a Silo por hábito cultural, perdera a relação filial com Deus e já não o adorava.
- `marulo-bene-vivendi-iii-1-heli-chora-mais-a-arca` (trecho 2, vv. 17,18; Marko Marulić (Marco Marulo), III, 1; relevância 3): Marulo vê na morte de Heli a prova do seu amor a Deus: suportou a morte dos filhos, mas caiu ao saber que a arca fora tomada.
- `lapide-i-regum-4-11-por-que-deus-permitiu-a-captura` (trecho 1, vv. 11; Cornélio a Lápide, cap. 4, v. 11; relevância 3): Lápide dá as razões de Deus ter permitido a captura da arca: ensinar que só quem vive retamente pode confiar, castigar os filhos de Heli e mostrar que Deus escolheu o povo, não o lugar.
- `lapide-i-regum-4-18-heli-piedoso-e-a-captura-da-terra-santa` (trecho 2, vv. 17,18; Cornélio a Lápide, cap. 4, v. 18; relevância 2): Lápide, com Abulense, Caetano e Dionísio, vê em Heli, que cai ao saber da arca, um homem piedoso e um aviso: devemos sofrer pela perda das igrejas e das almas.

## Como se procurou

Busca: `base/` do capítulo (Tomás, Lápide, Caetano, Dionísio, liturgia); busca de frase no Corpus Corporum (mlat.uzh.ch) por versículo, só autores de 1200 em diante; Corpus Thomisticum; vatican.va (Papas, Catecismo, «Meditações Quotidianas» de Francisco, exortações e audiências); escriva.org; texto espanhol de João da Cruz (Documenta Catholica Omnia, *Subida*). Scripts em `~/.cache/taioe-cont-1sm1-5/modernos/` (`mlat.py`, `fetch.py`, `entries*.py`). O `original` é cortado do texto baixado por script (`S(texto, início, fim)`), exceto Lápide.

**Quem não comenta / não entrou**
- Tomás, *S. Th.* II-II q. 108 a. 4 arg. 1 (os filhos de Heli e o povo): objeção; a resposta não cita 1 Sm 4. Tomás, *Super Ioannem* 18 (1 Sm 4,18, cair para trás): cita de passagem, sobre Jo 18,6.
- Inocêncio III, *De miseria humanae conditionis* I, 8 (Icabod): só cita o nome.
- Dionísio e Caetano: OCR, não conferidos.
**Pista**: Lápide, 4,6, o trecho sobre a arca e a Eucaristia («multo majorem fiduciam habent Christiani in sacramento Eucharistiae»), e a citação de Atanásio sobre a arca (OCR duvidoso: «aut hypocrisis...»): não entrou. Francisco, 16/1/2014 e 14/1/2016, entraram.
**Armadilha**: 4,1 (a LXX e a Vulgata trazem «os filisteus reuniram-se para a guerra»): nenhum achado gira nisso.
**Meta**: 5 achados (meta 8–12).

## Autores novos

Marko Marulić (Marco Marulo), 1450–1524, humanista e poeta católico de Split, autor de *De institutione bene vivendi per exempla sanctorum* (1506); `autor_id` `marulo`; não oriental; não está em `ferramentas/autores.json` desta worktree (já usado em outros livros: cadastrar).

## Direitos e conferência

- Papas e Catecismo: `citação curta` (duas ou três frases). Escrivá: autorizado pelo Opus Dei, com o link do escriva.org. Tomás (Corpus Thomisticum), Inocêncio III, Marulo, Lápide, João da Cruz: domínio público.
- Os textos de «Meditações Quotidianas» de Francisco são resumos do L’Osservatore Romano com falas do Papa entre aspas; os recortes que abrem aspas sem fechar estão marcados em `nota`.
- Lápide: OCR do archive.org muito ruim; o `original` dos trechos de Lápide foi corrigido à mão por leitura (só frases de leitura segura), **sem conferir a página na imagem**; está dito em `nota` de cada um.
- `grep -rlF` e comparação por sequências de 8 palavras com `conteudo/`: nenhum excerto repetido (Catecismo 489 retirado).
