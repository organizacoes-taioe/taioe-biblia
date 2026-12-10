# Relatório modernos: 1 Sm 5

3 achados em `achados-modernos.json`.

## O que entrou

- `marulo-bene-vivendi-iv-12-a-arca-no-templo-de-dagon` (trecho 1, vv. 2,3,4,6; Marko Marulić (Marco Marulo), IV, 12; relevância 2): Marulo conclui da arca posta no templo de Dagon, e dos males que os filisteus sofreram, que muito pior é receber o corpo do Senhor sem adoração e sem purificar-se dos vícios.
- `lapide-i-regum-5-3-deus-vinga-a-arca-dagon-prostrado` (trecho 1, vv. 3,4; Cornélio a Lápide, cap. 5, v. 3; relevância 2): Lápide explica a queda de Dagon: a arca fora posta junto dele como troféu de vitória, e Deus o prostra diante dela, como a adorá-la.
- `lapide-i-regum-5-2-arca-e-dagon-nao-habitam-juntos` (trecho 1, vv. 2,3; Cornélio a Lápide, cap. 5, vv. 2-3; relevância 2): Lápide aplica a arca junto a Dagon: virtude e vício não convivem; cita Boaventura, que vê nos maus sacerdotes quem põe, no altar, o Filho da Virgem junto ao ídolo.

## Como se procurou

Busca: `base/` do capítulo (Tomás, Lápide, Caetano, Dionísio, liturgia); busca de frase no Corpus Corporum (mlat.uzh.ch) por versículo, só autores de 1200 em diante; Corpus Thomisticum; vatican.va (Papas, Catecismo, «Meditações Quotidianas» de Francisco, exortações e audiências); escriva.org; texto espanhol de João da Cruz (Documenta Catholica Omnia, *Subida*). Scripts em `~/.cache/taioe-cont-1sm1-5/modernos/` (`mlat.py`, `fetch.py`, `entries*.py`). O `original` é cortado do texto baixado por script (`S(texto, início, fim)`), exceto Lápide.

**Quem não comenta / não entrou**
- Tomás, Dionísio, Caetano, Escrivá, Catecismo, Papas: nada sobre Dagon encontrado (Francisco, *Meditações Quotidianas* de janeiro 2013–2020 varridas por «Dagon»: 0).
- Alexandre Nequam (†1217), *Sol Meldunensis*, III 14 e V 20: põe a arca junto a Dagon contra a simonia («ponitis archam domini iuxta dagon»); o texto não pôde ser baixado do Corpus Corporum (erro do servidor); autor novo possível, não entrou.
- Lápide, 5,6 em diante (ratos, tumores): fora, por ser 1 Sm 6.
**Armadilha**: Lápide cita Boaventura («in psal. 28») sobre Dagon como ídolo de Vênus; a citação não foi conferida na obra.
**Meta**: 3 achados (meta 4–8), dois deles de Lápide (mais de um terço do capítulo); faltou fonte moderna aberta sobre a arca e Dagon.

## Autores novos

Marko Marulić (Marco Marulo), 1450–1524, humanista e poeta católico de Split, autor de *De institutione bene vivendi per exempla sanctorum* (1506); `autor_id` `marulo`; não oriental; não está em `ferramentas/autores.json` desta worktree (já usado em outros livros: cadastrar).

## Direitos e conferência

- Papas e Catecismo: `citação curta` (duas ou três frases). Escrivá: autorizado pelo Opus Dei, com o link do escriva.org. Tomás (Corpus Thomisticum), Inocêncio III, Marulo, Lápide, João da Cruz: domínio público.
- Os textos de «Meditações Quotidianas» de Francisco são resumos do L’Osservatore Romano com falas do Papa entre aspas; os recortes que abrem aspas sem fechar estão marcados em `nota`.
- Lápide: OCR do archive.org muito ruim; o `original` dos trechos de Lápide foi corrigido à mão por leitura (só frases de leitura segura), **sem conferir a página na imagem**; está dito em `nota` de cada um.
- `grep -rlF` e comparação por sequências de 8 palavras com `conteudo/`: nenhum excerto repetido (Catecismo 489 retirado).
