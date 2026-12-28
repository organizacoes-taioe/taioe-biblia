# Lamentações e Baruc: mapa das fontes (pré-pesquisa de 2026-12-28)

Mapa de Lamentações (5 capítulos) e de Baruc (6 capítulos; o 6 é a Carta de Jeremias), feito junto com Jeremias (branch `base-jeremias`), porque os comentadores os trazem
nos mesmos volumes. Relatórios dos três grupos copiados abaixo (originais e `PEDIDO.md` em `pesquisa/cache/lamentacoes/relatorios/`).

- **Onde estão os textos**: `lamentacoes/<ccc>/base/` e `baruc/<ccc>/base/`, com `BASE.md` em cada capítulo. Lamentações: 152 textos, 53 orientais (por capítulo: 35, 25, 34, 41, 17).
  Baruc: 117 textos, 56 orientais (14, 16, 51, 16, 10, 10; o 3 é forte por causa de Br 3,36-38).
- **Scripts**: `pesquisa/ferramentas/base/lm-*.py` e `br-*.py`; módulos `_lamentacoes_comum.py` (LXX `Lam`) e `_baruc_comum.py` (LXX `Bar`, e `EpJer` como cap. 6).
- **Numeração**: Lamentações igual em tudo (na Vulgata o cap. 5 é a «Oratio Ieremiae»). Baruc: nossa = NV = Vulgata; sem hebraico (o original é o grego); Jerônimo não o comentou.
- **Comentários corridos**: Lamentações: Rábano, Pascásio Radberto, Tomás (*In Threnos*), Glosa com Lira, Hugo de São Caro, Dionísio, Lápide, Sánchez, Maldonado e Knabenbauer nos 5;
  Ruperto (1–4), Hugo de São Vítor (1–2), pseudo-Jerônimo (1); gregos: Olimpiodoro (1–5), Teodoreto e Orígenes (1–4), Efrém (1–3). Baruc: Glosa com Lira, Hugo de São Caro, Dionísio,
  Lápide, Maldonado e Knabenbauer nos 6; Olimpiodoro (1–6), Teodoreto (1–5).
- **Fraco**: Lm 5 (entre os gregos, só Olimpiodoro) e Br 5–6. Santo Afonso sobre Baruc não baixou; João da Cruz (Lm 3 na *Noite escura*) não foi achado pela máquina: procurar à mão.
- **Não conferido**: miolo não lido, OCR sem correção; passagens sem amostra de versículo e autoria; indicações litúrgicas (Ofício de Trevas, Dores de Nossa Senhora, Vigília Pascal) de memória.

---

## Relatório do grupo lat (latinos)

### Relatório do grupo lat (Lamentações e Baruc, 2026-12-28)

Scripts `pesquisa/ferramentas/base/{lm,br}-lat-*.py` (tabela comum em `lm-lat-comum.py`); arquivos em `pesquisa/{lamentacoes,baruc}/<ccc>/base/`.

#### Cortado
| Obra | Lm | Br |
|---|---|---|
| Rábano (CC 8921, livros XVIII–XX) | 1–5 | — |
| Pascásio Radberto (CC 9116) | 1–5 | — |
| Pseudo-Jerônimo (CC 7173) | 1 (só expõe o 1º alfabeto) | — |
| Hugo de São Vítor, Adnotatiunculae (CC 11058) | 1–2 | — |
| Ruperto (CC 10873) | 1–4 | — |
| Tomás, In Threnos (cth.html) | 1–5 | — |
| Glosa com Lira 1603 | 1–5 | 1–6 |
| Glosa ordinária PL 114 | omitida pelo editor | 1 (só o prefácio; o texto de Baruc vem sem glosa) |
| Hugo de São Caro, t. IV | 1–5 | 1–6 |
| Dionísio, t. 9 | 1–5 | 1–6 |
| Lápide, Vivès XII | 1–5 | 1–6 |
| Maldonado | 1–5 | 1–6 |
| Sánchez 1618 | 1–5 | não está no volume |
| Knabenbauer 1891 (baixado) | 1–5 | 1–6 |

#### Pistas e ausentes (`_pistas-lat.md`, `_ausentes-lat.md`)
- Boaventura sobre Lamentações: não aberto (OCR da ed. de 1609, t. 1 e 2, sem o texto).
- Rábano sobre Baruc: nada no cache; não procurado fora.

#### Conferência do miolo (`auditoria-lat.md`)
- Dominante certo em todos os arquivos, menos dois sem medida: Glosa ordinária Br 1 (prefácio curto) e Maldonado Br 5 (2 trigramas; cortado pelo título CAPVT V).
- Glosa/Lira Br 5: só 3 trigramas.

#### Aproximado / não conferido
- Cortes por linhas, vistos nos títulos e lemas; OCR não lido nem corrigido.
- Há sobreposição ou fronteira aproximada em: Hugo de São Caro Lm 2/3; Maldonado Br 1/2; Knabenbauer (entre capítulos, sobretudo Br); Glosa/Lira (passagem Lm 5 / Br 1).
- Glosa/Lira: capítulos com poucos trigramas (OCR ruim), sobretudo Br.

#### Contagem (arquivos do grupo lat)
- Lm: 57 arquivos; por capítulo: 1: 13, 2: 12, 3: 11, 4: 11, 5: 10
- Br: 37 arquivos; por capítulo: 1: 7, 2: 6, 3: 6, 4: 6, 5: 6, 6: 6


---

## Relatório do grupo gregos (gregos e orientais)

### Lamentações e Baruc: pré-pesquisa, grupo gregos, 2026-12-28

Scripts em `pesquisa/ferramentas/base/`: `lm-gregos-{comum,corridos,citacoes}.py`, `br-gregos-{corridos,citacoes,famosos}.py`, `lm-ori-corridos.py`.
Arquivos do grupo: Lamentações 53 (36 de passagens), Baruc 56 (42 de passagens).

#### Textos cortados
| Obra | Lamentações | Baruc |
|---|---|---|
| Teodoreto (PG 81) | 1–4 | 1–5 |
| Olimpiodoro (PG 93, OCR grego) | 1–5 | 1–6 (o 6 = Carta de Jeremias) |
| Orígenes, *Fragmenta* (118 fragmentos) | 1–4 | — |
| Efrém, *In Threnos* (latim, OCR) | 1–3 | — |
| Cirilo, fragmento (sobre Br 3,3) | — | 3 |
| Sinopse pseudo-Atanásio | 1 | 1 e 6 |

- Passagens: `<autor>-passagens.md` (varredura da LXX) e `<autor>-versiculo.md` (Br 3,36-38; Lm 4,20; Lm 1,12, pelas palavras próprias do versículo, um trecho por obra).

#### Ausentes ou não achado
- Teodoreto: Lm 5 (encerra em 4,22) e Br 6. Orígenes: Lm 5. Efrém: Lm 4–5 (conferido só no OCR).
- Lm 5: nenhuma passagem grega avulsa; só Olimpiodoro.

#### O que falhou ou ficou de fora
- *Selecta in Threnos* de Orígenes na PG 13: mesmos fragmentos, não cortados.
- Sinopse pseudo-Crisóstomo: nada achado sobre os dois livros.
- Orientais siríacos (Afraates, Tiago de Sarug) sobre Lamentações e Baruc: não varridos.

#### Aproximado / não conferido
- Orígenes: fronteiras de capítulo pelo conteúdo (fragmentos 1–44, 45–64, 65–91, 92–118); bordas podem tocar o vizinho.
- Efrém: OCR muito estragado, sobretudo no cap. 3.
- Medida pela LXX: nenhum texto corrido com outro capítulo dominante; vários sem medida (curtos ou OCR).
- Passagens: versículo, contexto e autoria não conferidos; sem amostragem nesta rodada. «Basílio» sobre Isaías é de autoria contestada.
- Colunas da PG aproximadas ou de memória (marcado no cabeçalho). O nome do PDF dos *Fragmenta* de Orígenes no khazarzar não foi conferido.


---

## Relatório do grupo mod (passagens latinas, modernos, Magistério e liturgia)

### Lamentações e Baruc, pré-pesquisa: grupo mod (2026-12-28)

Total: 66 arquivos, 177 trechos, 424 pistas.

#### Cortado
- Scripts `pesquisa/ferramentas/base/lm-mod-*.py` e `br-mod-*.py`: latinos (Corpus Corporum em cache), Tomás (Suma), santos, Papas (com *Dei Verbum*), Catecismo, liturgia, Escrivá, conferência.
- Santo Afonso, concordância «thren» do IntraText (só Lamentações).

#### Aproximado ou não conferido
- Escolha e corte por máquina, sem leitura; miolo só medido nos latinos (Vulgata antiga); OCR não corrigido.
- Indicações litúrgicas do Ofício de Trevas, Dores de Nossa Senhora e Vigília Pascal: de memória: conferir.
- Papas: não é varredura completa (audiências já em cache, poucos documentos).

#### O que falhou ou ficou de fora
- Santo Afonso em Baruc: as concordâncias «baruch» e «bar» não estão no web.archive (404) e o site direto dá erro de certificado (não contornado).
- Santo Afonso em Lamentações: concordância «lam» não localizada; 14 de 28 páginas não baixaram na 1ª rodada (houve uma 2ª; as que faltaram viraram pista).
- Sem trecho de Teresa, João da Cruz (a *Noite escura* não rendeu achado nos textos varridos: conferir à mão Lm 3), Teresinha, Montfort, Vianney; latinos sem Cipriano, Tertuliano, Bernardo, Boaventura.
- Escrivá não tem ponto de Baruc no índice; Catecismo pt em cache sem referência a Baruc.

#### Lamentações: 42 arquivos, 125 trechos, 308 pistas

| Lm | arquivos | trechos | pistas |
|---|---|---|---|
| 1 | 10 | 31 | 82 |
| 2 | 7 | 26 | 33 |
| 3 | 13 | 38 | 125 |
| 4 | 6 | 22 | 56 |
| 5 | 6 | 8 | 12 |

Por autor (arquivos, trechos):
- afonso-ocr-passagens-sobre-lamentacoes: 1, 2
- afonso-passagens-sobre-lamentacoes: 4, 25
- bellarmino-passagens-sobre-lamentacoes: 1, 2
- bossuet-passagens-sobre-lamentacoes: 4, 6
- catecismo-sobre-lamentacoes: 1, 1
- escriva-pontos-que-citam-lamentacoes: 2, 2
- granada-passagens-sobre-lamentacoes: 4, 14
- gregorio-magno-passagens-sobre-lamentacoes: 3, 5
- jeronimo-passagens-sobre-lamentacoes: 1, 1
- liturgia: 4, 6
- liturgia-comuns: 1, 4
- medievais-passagens-sobre-lamentacoes: 5, 23
- newman-passagens-sobre-lamentacoes: 1, 1
- padres-passagens-sobre-lamentacoes: 3, 4
- papas-sobre-lamentacoes: 1, 2
- sales-passagens-sobre-lamentacoes: 4, 22
- tomas-passagens-sobre-lamentacoes: 2, 5

#### Baruc: 24 arquivos, 52 trechos, 116 pistas

| Br | arquivos | trechos | pistas |
|---|---|---|---|
| 1 | 3 | 5 | 4 |
| 2 | 3 | 4 | 10 |
| 3 | 12 | 35 | 73 |
| 4 | 4 | 6 | 17 |
| 5 | 1 | 1 | 4 |
| 6 | 1 | 1 | 8 |

Por autor (arquivos, trechos):
- afonso-ocr-passagens-sobre-baruc: 1, 1
- agostinho-passagens-sobre-baruc: 1, 1
- ambrosio-passagens-sobre-baruc: 1, 1
- bellarmino-passagens-sobre-baruc: 2, 4
- bossuet-passagens-sobre-baruc: 1, 2
- granada-passagens-sobre-baruc: 3, 7
- liturgia: 5, 11
- medievais-passagens-sobre-baruc: 2, 10
- padres-passagens-sobre-baruc: 2, 5
- papas-sobre-baruc: 1, 1
- sales-passagens-sobre-baruc: 3, 6
- tomas-passagens-sobre-baruc: 2, 3

