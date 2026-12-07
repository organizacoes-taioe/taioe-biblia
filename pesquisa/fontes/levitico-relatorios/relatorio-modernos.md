## 5. Passagens dos Padres latinos e pistas modernas (grupo modernos; pré-pesquisa de 2026-12-07)

### Scripts
Sem argumentos, qualquer ordem (cada um usa grupo/arquivos próprios); ordem em `lv-tudo-modernos.txt`. Módulos: `_levitico_mod_passagens.py` (passagens por nota de Migne «(Levit. N, v)»/«(Lev. N, v)» e palavra-chave; Vulgata 6,1-7 → NV 5,20-26 e 6,8-30 → NV 6,1-23; `REGRAS` = regex latinos dos 27 capítulos; `rodar()`) e `_levitico_comum.py`.
1. `lv-mod-pistas.py` (cache `cache/levitico/modernos/{catecismo,liturgia,do,papas}`, copiado de `cache/josue/modernos`; os papas foram baixados à parte do vatican.va, ver armadilhas). `--ver N` mostra o capítulo N; `baixar` baixa só Catecismo e tabelas do Lecionário.
2. `lv-mod-escriva.py` · 3. `lv-mod-suma.py` (84 páginas do Corpus Thomisticum, ~4 min de download na 1ª vez) · 4. `lv-mod-ambrosio.py` · 5. `lv-mod-jeronimo.py` · 6. `lv-mod-agostinho.py` · 7. `lv-mod-padres.py`.
Os textos do Corpus Corporum (`cc_<idno>.txt`) são copiados do cache dos outros livros (`~/Geremias/Software MEU/taioe/biblia/pesquisa/cache/*/`, só leitura) ou baixados.

### Obras
| Obra | O que é e como se divide → Lv NV | Edição | Fonte | Script | base/ |
|---|---|---|---|---|---|
| **Liturgia** (Lecionário da Missa 1981, Ofício das Leituras) | Missa: Lv 13,1-2.44-46 (6º dom. TC B), 19,1-2.17-18 (7º dom. TC A), 19,1-2.11-18 (2ª fer. 1ª sem. Quar.), 23,1.4-11.15-16.27.34b-37 (6ª 17ª sem. TC, ano I), 25,1.8-17 (sáb. 17ª sem. TC, ano I); Ofício das Leituras: Lv 19,1-18.31-37 (3ª 4ª sem. Quar.) e outros (Lv 8, 9, 16); só tabela e links, sem texto | Lecionário 1981; LoH 1971 | catholic-resources.org (Felix Just); Palavra do Dia: vaticannews.va (5 links conferidos: trazem o Lv do dia) | `lv-mod-pistas.py` | `liturgia.md` em Lv 8, 9, 13, 16, 19, 23, 25 |
| Catecismo (CIC, pt-PT) | 12 pares (§, capítulo): §§ 433, 436, 613, 1539 (Lv 8; 16), 1807, 2055, 2434, 2811 (Lv 19), 2260 (17,14), 2388 (18,7-20), 2550 (26,12), 2813 (citado «Lv 14,44», a conferir); só pista (direito autoral) | CIC vatican.va | vatican.va/archive/cathechism_po | `lv-mod-pistas.py` | `_pistas-modernos.md` em Lv 8, 14, 16, 17, 18, 19, 26 |
| Papas e Concílio | 15 documentos varridos por «Lv N,v»/«Levítico» (vatican.va, pt): Bento XVI, *Deus caritas est* § 1 (Lv 19,18) e *Verbum Domini* § 77 (Lv 11,44; 19,2); João Paulo II, *Tertio millennio adveniente* §§ 12, 13, 51 (jubileu, Lv 25), *Veritatis splendor* §§ 10, 115 (Lv 19,2; 26,12), *Evangelium vitae* §§ 25, 40, 94 (Lv 17,11; 19,18; 19,3); Francisco, *Laudato si’* §§ 67, 71 (Lv 25; 19,9-10), *Fratelli tutti* §§ 59, 61 (Lv 19,18; 19,33-34), *Gaudete et exsultate* §§ 10, 103, *Evangelii gaudium* § 197 (Lv 5,7); Leão XIV, *Dilexi te* §§ 20, 24–25 (Lv 12,8; 19,18) | vatican.va | | `lv-mod-pistas.py` | pistas em Lv 5, 11, 12, 17, 19, 25, 26 |
| Missal antigo e Breviário (Divinum Officium) | Missa: Lv 19,1-2.11-19.25 (4ª fer. 5ª sem. Quar.), Lv 23,9-11.15-17.21 e 26,3-12 (sáb. Têmporas de Pentecostes), Lv 23,26-32 e 39-43 (sáb. Têmporas de setembro); Matinas de 2/2: Lv 12,1-5 e 6-8 | | cache de Josué (`modernos/do`) | `lv-mod-pistas.py` | pistas em 12, 19, 21, 23, 26 |
| **Tomás de Aquino**, *Suma teológica* | Toda a Suma varrida por «Levit. N» (94 peças): I-II qq. 102–103 (as cerimônias da Lei antiga) cortadas **por peça** (objeção, sed contra, corpo, resposta) pelo capítulo citado, em latim e, em inglês (New Advent, 1920, domínio público), por parágrafo; as outras (I-II qq. 77, 98–108; II-II; III) só pistas | Corpus Thomisticum (latim; direitos da edição a conferir) e New Advent | corpusthomisticum.org/sthNNNN.html; newadvent.org/summa/2102.htm, 2103.htm | `lv-mod-suma.py` | `tomas-suma-i-ii-q102-103.md` (Lv 1, 4, 7, 8, 10, 11, 14, 16, 19, 20, 21); `…-en.md` (Lv 1, 4, 7–10, 12, 14, 16, 17, 19–21, 23); `_pistas-modernos-suma.md` em 23 caps |
| Escrivá | índice bíblico: Lv 6,12 (Cartas II, Carta 6, n. 10), Lv 22,20 (Amigos de Deus 55); mais 25 pontos do corpus por palavra-chave em espanhol (leproso, jubileu, «sede santos»…), só indício de tema | escriva.org | `pesquisa/fontes/escriva-indice.md` e corpus `cache/base/escriva` | `lv-mod-escriva.py` | `_pistas-modernos-escriva.md` em 8 caps |
| **Santo Ambrósio** (passagens) | sem comentário; 21 obras (Expositio in Lucam, Expositio Ps. 118, Epistolae, De Cain, De officiis, De Tobia, De sacramentis, Hexaemeron…), por nota de Migne e palavra-chave | PL 14–16 | Corpus Corporum (idnos no script) | `lv-mod-ambrosio.py` | `ambrosio-passagens-sobre-o-levitico.md` em 20 caps (1, 6, 7, 9–20, 23–27) |
| **São Jerônimo** (passagens) | sem comentário ao Lv; 23 obras (Epistolae, Comentários a Isaías, Ezequiel, Mateus, profetas menores, Paulo, Contra Pelagianos…) | PL 22–26 | Corpus Corporum | `lv-mod-jeronimo.py` | `jeronimo-passagens-sobre-o-levitico.md` em 24 caps (todos menos 3, 6, 27) |
| **Santo Agostinho** (outras obras) | 27 obras (Contra Faustum, De civ. Dei, Enarrationes, Tract. in Io., Sermões, Cartas, Opus imperfectum, anti-donatistas, pseudo-Agostinho: Breviarium in Ps., Quaestiones V. et N.T., Sermones suppositii); *Quaestiones in Heptateuchum* é do grupo dos latinos | PL 33–45 | Corpus Corporum | `lv-mod-agostinho.py` | `agostinho-passagens-sobre-o-levitico.md` em 22 caps (1–5, 9–20, 22–26) |
| **Outros Padres** | Tertuliano (Adv. Marcionem, De pudicitia…), Cipriano (Testimonia), Hilário (Tr. super psalmos), Zeno, Cromácio, Gaudêncio, Cassiano, Leão Magno, Crisólogo, Salviano, Gregório Magno (Moralia, Hom. Ev., Hom. Ez., Reg. past.), Beda (Hom., In Lucam, In Ioannem), Isidoro (De eccl. officiis), Alcuíno: 36 obras | PL (vols. no rótulo de cada trecho) | Corpus Corporum | `lv-mod-padres.py` | `padres-passagens-sobre-o-levitico.md` em 27 caps |

### Correspondências
- **Numeração**: notas de Migne e a Suma citam a Vulgata; `converter()` põe Vulgata 6,1-7 em NV 5 e 6,8-30 em NV 6. A Suma cita «Levit. VI» sem versículo: vai para NV 6 (conferir).
- **Palavras-chave** (`REGRAS` em `_levitico_mod_passagens.py`): 13 → `lepra/leprosus`; 14 → «ostende te sacerdoti», pássaros, cedro; 16 → bode emissário, Azazel, dia da expiação; 19 → «diliges proximum», «sancti estote»; 23 → feixe, Pentecostes, tendas; 25 → jubileu. Ruído conhecido: Lv 13 e 19 (lepra e amor ao próximo aparecem em todo lugar, via Evangelhos).

### Armadilhas
- Corte APROXIMADO: cada trecho é o parágrafo da nota de Migne ou da palavra-chave (≤ 3500 caracteres), com o bloco de notas; o capítulo atribuído pode errar. «achado por nota de Migne» é o mais seguro; «palavra-chave» exige conferência. Máximo de 3–4 trechos por (obra, capítulo).
- Notas de Migne só pegam a 1ª referência de cada parêntese («(Levit. XVI, 8; Num. …)»); referências sem «Levit./Lev.» escapam.
- A Suma do Corpus Thomisticum só traz «Levit. N» sem versículo; I-II qq. 102–103 também citam o Levítico sem nomeá-lo («sicut dicitur in lege»): essas peças não entram. O latim do Corpus Thomisticum é edição Marietti/Busa: conferir os direitos antes de levar ao site; o inglês de New Advent é domínio público.
- Catecismo, papas e Escrivá têm direito autoral: só números de parágrafo e links; os papas foram conferidos por script (busca do vatican.va por «Lv»/«Levítico»), sem leitura integral.
- Documentos conciliares (LG, DV, GS, SC, PO), *Centesimus annus*, *Novo millennio ineunte*, *Misericordiae vultus*, *Amoris laetitia* e *Sacramentum caritatis* não citam o Levítico pela sigla «Lv».
- Palavra do Dia (Vatican News): conferidas só as 5 datas acima (2023 a 2025).
- Boaventura, Francisco de Sales, Newman, Afonso, Bossuet, Belarmino: nenhuma passagem localizada com endereço; nada fabricado.

### Só pista (não cortado)
- Bula *Incarnationis mysterium* (JPII 1998; Lv 25) e *Spes non confundit* (Francisco 2024; Jubileu): a página testada deu 404; Mediator Dei, Mystici corporis: sem página em português; audiências, Angelus e homilias dos papas sobre Lv 16, 19 e 25 (jubileu 2000 e 2025): conferir à mão.
- Cesário de Arles (Morin, CCSL 103; a Lv aparece nos Sermões 95–106?) e Orígenes (homilias): grupo dos latinos.
- Boaventura, *Breviloquium* e *Collationes in Hexaemeron* (Quaracchi): citam Lv 16 e 25; sem endereço fixado.

### Contagem de arquivos por capítulo (só deste grupo)
Textos = arquivos de passagens, Suma e liturgia; pistas = `_pistas-modernos*.md`.

| Lv | textos | pistas | | Lv | textos | pistas | | Lv | textos | pistas |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 2 | | 10 | 6 | 1 | | 19 | 7 | 3 |
| 2 | 3 | 1 | | 11 | 5 | 2 | | 20 | 6 | 1 |
| 3 | 2 | 1 | | 12 | 5 | 3 | | 21 | 4 | 2 |
| 4 | 5 | 1 | | 13 | 5 | 1 | | 22 | 3 | 2 |
| 5 | 3 | 2 | | 14 | 6 | 1 | | 23 | 6 | 3 |
| 6 | 2 | 1 | | 15 | 4 | 1 | | 24 | 4 | 1 |
| 7 | 5 | 1 | | 16 | 7 | 2 | | 25 | 5 | 3 |
| 8 | 5 | 2 | | 17 | 5 | 2 | | 26 | 4 | 2 |
| 9 | 6 | 0 | | 18 | 4 | 2 | | 27 | 2 | 2 |

Total: 125 textos e 45 arquivos de pistas nos 27 capítulos. Mais fracos: Lv 3, 6 e 27 (2 textos cada), Lv 2 e 22 (3).
