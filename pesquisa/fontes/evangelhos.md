# Evangelhos: os capítulos remontados da harmonia

O projeto antigo traz os Evangelhos só como harmonia (`evangelhos.js`, 202 tópicos, 388 passagens).
Desde 2026-12-31 o `importar.mjs` monta dela qualquer capítulo de `mateus`, `marcos`, `lucas` e `joao`:

    node ferramentas/importar.mjs mateus 1

## O que falta

Nada a traduzir. Comparada versículo a versículo com o grego do SBLGNT (MorphGNT), a harmonia cobre tudo:

| Evangelho | capítulos | versículos | notas do projeto antigo |
|---|---|---|---|
| Mateus | 28 | 1068 | 291 |
| Marcos | 16 | 673 | 118 |
| Lucas | 24 | 1149 | 212 |
| João | 21 | 878 | 221 |

- **Tamanho de cada versículo contra o grego**: olhados os 22 mais curtos e os 14 mais longos; nenhum está
  cortado. A comparação é de tamanho: a tradução se confere com o grego ao preparar o capítulo.
- **Versículos ausentes da harmonia e do SBLGNT** (a Vulgata Clementina os traz, às vezes com outro número; dito de memória, conferir): Mt 17,21;
  18,11; 23,14; Mc 7,16; 9,44; 9,46; 11,26; 15,28; Lc 17,36; 23,17; Jo 5,4. O número salta; pôr uma nota
  no lugar ao preparar o capítulo.
- **Jo 7,53–8,11** (a mulher adúltera) está na harmonia; o SBLGNT não a traz. O final longo de Marcos
  (16,9-20) está nos dois; o final breve, que o SBLGNT põe em 16,8, não está na harmonia.

## Versículos em dois tópicos

| Versículo | Tópicos | O que o importador faz |
|---|---|---|
| Mt 14,3-5 | 29 e 88, em traduções diferentes | vale o 88 |
| Mc 14,18 | 173 (começo) e 176 (fim) | junta os dois |
| Lc 9,43 | 99 (inteiro) e 102 (só a 1ª metade) | vale o 99 |
| Jo 13,38 | 177 e 179, iguais | vale o 177 |

Outro versículo que apareça em dois tópicos faz o importador parar com erro.

## Ao preparar um capítulo

- **Os subtítulos são provisórios**: vêm do tópico da harmonia, comum aos quatro relatos, e vários não
  servem ao capítulo sozinho. Exemplos: Mt 4,18 («A pesca milagrosa», que só Lucas conta), Mt 8,28 (gerasenos),
  Mt 9,35 («As mulheres que serviam a Jesus»), Mt 20,29 («O cego»; em Mateus são dois), Mc 16,14 («Tomé»),
  Lc 7,36 («Unção em Betânia»; é a pecadora em casa do fariseu), Lc 22,24 («O lava-pés»; é a disputa sobre o maior).
- A divisão também: um tópico pode cobrir um capítulo inteiro (Mt 10, 18, 23 e 24; Mc 13) ou partir uma
  cena (Mt 8,18-23; Lc 6,27-36).
- Os exemplos acima servem também à avaliação da divisão da harmonia, que vem depois dos capítulos.
