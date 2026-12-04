# Sl 119, estrofes 1 a 11 (Álefe a Cafe, vv. 1-88): relatório do Pesquisador B

52 achados em `achados-b.json`: Álefe 6, Bete 5, Guímel 5, Dálete 5, Hê 5, Vau 4, Zain 5, Hete 5, Tete 4, Iode 4, Cafe 4.

Autores: Hilário 12, Agostinho 10, Teodoreto 10, Ambrósio 8, Cassiodoro 4, Bruno de Segni 3, Bento XVI 2, Bento de Núrsia 2, Josemaria Escrivá 1. Nenhum autor novo (todos em `ferramentas/autores.json`).

## O que entrou (uma linha cada)
- Álefe: Agostinho (todos querem ser felizes, v. 1); Bento XVI (Maria, a «feliz», vv. 1-2); Hilário (o caminho é Cristo e se percorre, v. 1); Cassiodoro (o «quem dera» pede graça, v. 5); Ambrósio (a vergonha de Adão, v. 6); Teodoreto (o abandono que educa, v. 8).
- Bete: Agostinho (guardar é praticar, v. 9); Ambrósio (o jugo na juventude, v. 9); Teodoreto (o freio da juventude e o coração dividido, vv. 9-10); Teodoreto (o tesouro no coração, v. 11); Hilário (a consciência limpa e a riqueza da lei, v. 14).
- Guímel: Agostinho (as quatro retribuições, v. 17); Ambrósio (o médico e o véu, v. 18); Cassiodoro (estrangeiros na terra, v. 19); Hilário (a soberba e o fariseu, v. 21); Hilário (príncipes contra o profeta, v. 23).
- Dálete: Bruno de Segni (a alma colada ao chão, vv. 25-26); Cassiodoro (confessar e ser ouvido, v. 26); Ambrósio (afasta o caminho da iniquidade, v. 29); Hilário (a via da verdade, v. 30); Teodoreto (vontade e graça, v. 32).
- Hê: Teodoreto (a luz do alto para ler a Escritura, v. 34); Hilário (Cristo, o guia, v. 35); Agostinho (inclina o coração, v. 36); Ambrósio (a janela da morte, v. 37); Bruno de Segni (avareza de honras; saber sem temer, vv. 36 e 38).
- Vau: Agostinho (Pedro, que negou e não perdeu de todo a palavra, v. 43); Hilário (o coração largo, v. 45); Bruno de Segni (largura é caridade; os mártires diante dos reis, vv. 45-46); Cassiodoro (levantar as mãos, v. 48).
- Zain: Escrivá (Amigos de Deus 305, vv. 49-50); Agostinho («lembra-te» não adverte Deus, vv. 49-50); Hilário (os salmos no coração, v. 54); Hilário (a oração da noite, v. 55); Teodoreto (a noite das tentações, v. 55).
- Hete: Bento XVI (o Senhor, minha parte, v. 57); Hilário (pensar os caminhos antes, vv. 59-60); Bento de Núrsia (Regra 16: à meia-noite me levanto, v. 62); Agostinho (Cristo, companheiro de todos, v. 63); Teodoreto (a misericórdia enche a terra, v. 64).
- Tete: Ambrósio (a humilhação, remédio, v. 67); Agostinho (conhecer fazendo, vv. 68-69); Teodoreto (os remédios severos, vv. 71-72); Bento de Núrsia (Regra 7, sétimo grau, v. 71).
- Iode: Ambrósio (louvar os juízos na provação, v. 75); Teodoreto (orar pelos inimigos, v. 78); Hilário (não ousa dizer «imaculado», v. 80); Agostinho (só a vida eterna é vida, v. 77).
- Cafe: Agostinho (o desfalecer bom, v. 81); Ambrósio (pedir ajuda na perseguição, v. 86); Hilário (quase consumado, v. 87); Teodoreto (a vida é dom, v. 88).

## Como se procurou
- Todos os originais saem do `base/` (cortes automáticos por script, conferidos por construção contra o arquivo: `[col. …]`, `[PG …]`, números de página e marcas `[^N]` tirados; espaço antes de pontuação corrigido) ou de arquivos baixados em `pesquisa/cache/salmos118-122/b/` (Bento XVI, vatican.va; Regra de São Bento, thelatinlibrary.com). O de Escrivá vem de `base/_pistas-escriva.md` (o escriva.org recusa download automático).
- Fora do `base/`: Bento XVI (audiência de 09/11/2011, 2 achados, citação curta), Regra de São Bento (Prólogo, caps. 7 e 16) e Escrivá. A busca na web por santos modernos (Newman, Francisco de Sales, Bernardo, Teresa) não deu texto original que se pudesse transcrever e conferir no tempo; ficam como pista.
- Evitei comentários a palavras da Vulgata/LXX que o nosso texto não tem (v. 28 «dormitavit», v. 39 «suspicatus», v. 83 «uter in pruina»/«odre na geada»; v. 85 «narraverunt delectationes»).
- Conferido com `grep` contra `pesquisa/salmos/*/achados-*.json` e `conteudo/*/*.json`: o trecho do Prólogo da Regra (v. 32) já estava em 2Cor 6 e foi retirado; o excerto de Bruno de Segni sobre Ez 33,12 (Sl 78) foi cortado fora do v. 25. Restam dois avisos do tipo «fragmento comum», que são só a citação do versículo dentro de outro texto (Hilário, v. 54, com o Sl 34, Bernardo; Agostinho, v. 81, com o Sl 106, a citação de Simeão).

## Observações
- A Regra 16 (vv. 62 e 164) cita os dois versículos no mesmo texto: o C não deve usá-la de novo (o C já tem a Regra, cap. 58).
- Hilário e Teodoreto somam 22 dos 52; se for preciso enxugar, os mais fracos são Teodoreto v. 34 (curto), Bruno de Segni vv. 36/38 e Hilário v. 55.
- Numeração dos Padres: Sl 118 Vulgata/LXX = 119 hebraico, versículos iguais. Em Ambrósio e Hilário a «passagem» vai só pelo versículo (os números de parágrafo da edição antiga não são confiáveis no `base/`); em Agostinho vão o sermão e o número, verificados.
- Tradução «vós» onde o Padre fala ao público; nenhuma mesóclise; nenhum colchete além de `[...]`.

## Para outros salmos
- Agostinho, *Enarr.* Sl 118, sermão 17, nº 1 (v. 65-66, «suavitas, disciplina, scientia») e sermão 12 (v. 38) servem para Sl 25 e 34 (a «bondade» e a disciplina).
- Hilário, Sl 118 Mem-Nun-Sâmeque (C): a lista «Psalmos qualiter legere, audire et cantare» vale para Sl 95-100 (cantar os salmos).
- Teodoreto, v. 64 (o sol sobre maus e bons): Sl 36 e 145.
- Regra de São Bento 16 e 18 (Horas e Sl 119): Sl 134 e 141.
