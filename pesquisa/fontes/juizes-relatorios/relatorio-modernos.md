# Juízes: relatório do grupo `modernos` (pré-pesquisa, 2026-12-08)

Scripts `jz-mod-*.py` em `pesquisa/ferramentas/base/`. Saída em `pesquisa/juizes/<ccc>/base/`. Só baixa e corta; nada traduzido nem escolhido.
Cache: `pesquisa/cache/juizes/` (Corpus Corporum `cc_*.txt` copiados dos outros livros) e `cache/juizes/modernos/` (`catecismo`, `liturgia` copiados do Levítico; `do` e `santos` ligados ao do Levítico).

## 5. Passagens dos Padres latinos e pistas modernas (seção do mapa)

Numeração: a da Nova Vulgata; Vulgata, Clementina, LXX e as notas de Migne («Judic. N») têm a mesma divisão de capítulos (versículos a conferir).
Corte dos Padres: por **nota de Migne** «N: (Judic. XIV, 14)» (o parágrafo da chamada [N]) e por **palavra-chave latina** por capítulo (`REGRAS` em
`_juizes_mod_passagens.py`: nomes e expressões como Aod/Eglon, Debora/Sisara/Jahel, Gedeon/vellus, Jephte, Sibboleth, Manue, Samson/leo/maxilla/Dalila/columnas, Michas,
Laïs, Gabaa, Jabes Galaad). Cada trecho é o parágrafo com as notas, limitado a ~3500 caracteres: APROXIMADO. Até 3–4 trechos por (capítulo, obra), notas primeiro.

| Obra | O que é e como se divide → Jz | Edição | Fonte | Script | base/ |
|---|---|---|---|---|---|
| Agostinho, outras obras (De civitate Dei, Contra Faustum, Contra Adimantum, Contra Gaudentium, De Trinitate, De Genesi ad litteram, Enarrationes, Tractatus in Ioan., Sermones, Cartas, pseudo-Agostinho…; ~30 obras) | passagens que citam ou comentam Juízes, por capítulo (Sansão e o suicídio, De civ. Dei I, 21 e 26; Jefté; Gedeão) | PL 26–45 (Migne) | Corpus Corporum (mlat.uzh.ch), idno no cabeçalho de cada arquivo | `jz-mod-agostinho.py` | `agostinho-passagens-sobre-juizes.md` (Jz 2, 4, 6–11, 13–17, 19; 76 trechos) |
| Ambrósio (De officiis I, 40–41 sobre o voto de Jefté; Expositio in Lucam, Sl 118, cartas, De virginibus, De Spiritu Sancto…; 23 obras) | idem | PL 14–17 | Corpus Corporum | `jz-mod-ambrosio.py` | `ambrosio-passagens-sobre-juizes.md` (Jz 4–7, 11, 13–16, 19–21; 69 trechos) |
| Jerônimo (cartas, comentários a Isaías, Ezequiel, Mateus, Jeremias, profetas menores, Paulo, Eclesiastes; Adv. Iovinianum, Dial. c. Pelagianos…; 23 obras) | idem | PL 22–26 | Corpus Corporum | `jz-mod-jeronimo.py` | `jeronimo-passagens-sobre-juizes.md` (Jz 1, 3–9, 11, 13, 14, 16, 17, 19, 21; 112 trechos) |
| Outros Padres (Tertuliano, Cipriano, Hilário, Zeno, Cromácio, Cassiano, Leão, Crisólogo, Salviano, **Gregório Magno**: Moralia, Hom. Ev., Hom. Ez., Regula pastoralis, Cartas, Dialogi; Beda, Isidoro, Alcuíno) | idem; o autor e a obra vão no rótulo de cada trecho | PL 1–100 | Corpus Corporum | `jz-mod-padres.py` | `padres-passagens-sobre-juizes.md` (Jz 2–7, 9, 11, 13, 15, 16; 50 trechos) |
| Tomás de Aquino, *Suma teológica* (toda, 83 páginas) | peças (objeção, sed contra, corpo, resposta) que citam «Judic. N»: II-II q. 64 a. 5 (Sansão), q. 88 a. 2 (o voto de Jefté), q. 95, 97, 125, 174, 177; I q. 108 a. 7; I-II q. 105 a. 1; III q. 69 a. 3 etc.; 17 peças | Corpus Thomisticum (latim; direitos a conferir) | corpusthomisticum.org/sthNNNN.html | `jz-mod-suma.py` | `tomas-suma-pecas-que-citam-juizes.md` (Jz 3–7, 11, 14–16); pistas por nome (sem «Judic.») em `_pistas-modernos-suma.md` (Jz 6, 16) |
| Catecismo (pt-PT, vatican.va) | só pista | CIC | vatican.va/archive/cathechism_po | `jz-mod-pistas.py` | `_pistas-modernos.md`: § 332 (Jz 6,11-24 e Jz 13), § 206 (Jz 13,1) |
| Lecionário (1981) e Ofício das Leituras | Missa: Jz 2,11-19; 6,11-24a; 9,6-15; 11,29-39a; 13,2-7.24-25a (dias de semana); Ofício: Jz 2,6–3,4; 4,1-24; 6,1-6.11-24a; 6,33-40 e 7,1-8.16-22a; 8,22-23.30-32 e 9,1-15.19-20; 13,1-25; 16,4-6.16-31 | tabelas de Felix Just | catholic-resources.org | `jz-mod-pistas.py` | `liturgia.md` (Jz 2, 3, 4, 6–9, 11, 13, 16) |
| Papas e Concílio | Francisco, *Evangelii gaudium* § 187 e Leão XIV, *Dilexi te* § 8 (Jz 3,15); *Gaudete et exsultate* § 3 (Gedeão, Hb 11); só pista | vatican.va | cache `modernos/papas` | `jz-mod-pistas.py` | `_pistas-modernos.md` (Jz 3, 6) |
| Missal e Breviário antigos (Divinum Officium) | nenhuma leitura de Juízes localizada (só 1 Sm 12,11 cita «Jefté») | | cache `modernos/do` | `jz-mod-pistas.py` | `_ausentes-modernos.md` em Jz 1 |
| Escrivá | índice bíblico: nenhuma citação de Juízes; no corpus, só Amigos de Deus 286 (Débora, com Judite e Ester) | escriva.org | cache `base/escriva` | `jz-mod-escriva.py` | `_pistas-modernos-escriva.md` em Jz 4 |

## Scripts, na ordem de rodar
Todos com `systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/<script>` (cada um leva de 1 a 30 s):
1. `jz-mod-agostinho.py`, 2. `jz-mod-ambrosio.py`, 3. `jz-mod-jeronimo.py`, 4. `jz-mod-padres.py` (auxiliar `_juizes_mod_passagens.py`)
5. `jz-mod-suma.py`, 6. `jz-mod-pistas.py` (o `baixar` só se faltar `cache/juizes/modernos/{catecismo,liturgia}`), 7. `jz-mod-escriva.py`

## Ausências
- Escrivá: nenhuma citação explícita de Jz (índice sem a seção «Juízes»; só a pista de Débora). Missal/Breviário antigos: nada.
- Santos modernos sem texto localizado (Boaventura, Francisco de Sales, Newman, Afonso, Bossuet, Belarmino, Bento XVI): só uma pista «A CONFERIR» de memória (Jael e Débora em Maria; Sansão e Gedeão como figuras de Cristo) em `_pistas-modernos.md` de Jz 1. Nada entra como texto.
- Papas: não varridos audiências, Angelus e homilias (a busca do vatican.va não funciona por script).
- Beda, Isidoro, Cassiano, Leão etc. entram só no que as palavras-chave acham; Moralia de Gregório (maior fonte sobre Gedeão e Sansão) tem só até 3 trechos por obra e capítulo.

## Armadilhas
- Corte por palavra-chave APROXIMADO. Nome sem contexto é atribuído assim: Sansão a Jz 16 (pode ser 13–15), Gedeão a Jz 6 (pode ser 7–8), Débora a Jz 4 (pode ser 5), Jefté a Jz 11. «Debora» também é a ama de Rebeca (Gn 35) e «Michas» o profeta Miqueias em algumas notas: conferir.
- A regra do velo exige `\bvellus\b`; antes pegava «convellere» (falso positivo). Cuidado com qualquer nome curto sem `\b`.
- Rótulo «Agostinho, [pseudo-Agostinho]…» (curto do autor + nome da obra duvidosa): só cosmético.
- «Jud» das notas e das rubricas do Breviário é a Epístola de Judas: o regex de notas exige numeral romano depois (Jud. IV...) e pode ainda pegar Judas com «Jud. I»; conferir notas «(Jud. I, 9)».
- A numeração de versículos da LXX/Vulgata em Jz 5, 9, 11, 16 difere pontualmente da NV: o capítulo vai certo, o versículo a conferir.
- Corpus Thomisticum: texto latino com direitos da edição; antes de levar ao site, conferir.

## Capítulos fracos (sem passagem moderna ou só pista)
- Jz 12 e 18: nada (nenhum Padre, nenhuma pista; Sibboleth, Abdon, Laís).
- Jz 10, 20: um só autor (Agostinho em 10; Ambrósio em 20).
- Jz 1 e 21: só Jerônimo (1) e Ambrósio e Jerônimo (21), 1 trecho cada.
- Jz 2, 3, 8, 17, 19: poucos autores (2: Agostinho e Padres; 3: Jerônimo, Padres, Suma; 8: Agostinho e Jerônimo; 17 e 19: Agostinho, Jerônimo, Ambrósio em 19).
- Mais forte: Jz 6 (Gedeão), 11 (Jefté), 14–16 (Sansão), 4 (Débora).
