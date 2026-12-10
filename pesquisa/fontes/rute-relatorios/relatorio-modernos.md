# Relatório: grupo modernos (Rute)

Scripts em `pesquisa/ferramentas/base/` (auxiliar `_rute_mod_passagens.py`, copiado do de Juízes; REGRAS e nota de Migne «(Ruth N)»). Rodar com `systemd-run ... python3 -I -X utf8`. Nada commitado.

## Obras, scripts e arquivos (base/ de cada capítulo)
| Script | Arquivo | Caps | Trechos |
|---|---|---|---|
| rt-mod-agostinho | agostinho-passagens-sobre-rute | 1, 4 | 5 (Sermo 51/Sermones de Scripturis, De doctrina christiana, De bono viduitatis 3) |
| rt-mod-ambrosio | ambrosio-passagens-sobre-rute | 1–4 | 18 (Expositio in Lucam III, De viduis, De fide…) |
| rt-mod-jeronimo | jeronimo-passagens-sobre-rute | 1, 3, 4 | 31 (Epistolae, Isaías, Mateus 1,5, Oséias, Adv. Iovinianum, De nominibus Hebraicis…) |
| rt-mod-padres | padres-passagens-sobre-rute | 1, 4 | 19 (Gregório Magno, Isidoro, Beda, Gaudêncio, Alcuíno, Hilário) |
| rt-mod-medievais | medievais-passagens-sobre-rute | 1–4 | 62 (Alcuíno a Pedro de Blois; Pascásio, Ruperto, Hugo S. Vítor, Gerhoh, Pedro Damião etc.) |
| rt-mod-bernardo | bernardo-passagens-sobre-rute | 1 | 1 (69 textos de Bernardo varridos; só um «Appendix», provável pseudo) |
| rt-mod-suma | tomas-suma-pecas-que-citam-rute | 1, 3, 4 | 5 peças (por «Ruth N» e por nome: Ruth, Booz, Noemi; I-II q. 105 a. 3-4 (lei sobre estrangeiros e Moabitas), III q. 31 a. 3 (Rute na genealogia), III q. 81 a. 1) |
| rt-mod-catena | tomas-catena-aurea-mt1-rute | 4 | Catena aurea Mt 1,5 (Crisóstomo, Jerônimo, Ambrósio, Remígio, Rábano) + frase de Ambrósio «Ruth Moabitis ponitur» |
| rt-mod-liturgia | liturgia.md (só pista) | 1, 2, 4 | Lecionário: 20ª sem. TC, sexta (Rt 1,1.3-6.14b-16.22; nº 423) e sábado (Rt 2,1-3.8-11; 4,13-17; nº 424), ano ímpar; Mt 1,1-17 (17/12, Vigília do Natal, 8/9) no Rt 4 |
| rt-mod-pistas | `_pistas-modernos.md`, `_ausentes-modernos.md` | 1–4 | CIC §§ 120, 489, 1611; Francisco (27/4/2022 Noemi; 25/4/2022; Avós 2024; 18/12/2024 genealogia); JPII 6/2/1999 (Rt 1,16) |
Total por capítulo (arquivos do grupo, sem contar `_`): Rt 1 = 9, Rt 2 = 3 (Ambrósio, medievais, liturgia), Rt 3 = 4 (Ambrósio, Jerônimo, medievais, Suma), Rt 4 = 10. Orientais: nenhum (grupo só latino/moderno).

## Ausentes confirmados
- Escrivá: nenhuma citação (índice bíblico sem «Rute»; varredura dos 4.546 pontos por Rut/Ruth/Noemí/Booz/moabita/Orfa: nada).
- Ofício das Leituras (1971): nenhuma leitura de Rute (vai de Jz 16 a 1 Sm 16). Missal/Breviário antigos (Divinum Officium): não varridos.
- Bento XVI: nenhuma catequese sobre Rute localizada (busca web; é só pista negativa).
- Santos modernos (Francisco de Sales, Afonso, Bossuet, Belarmino, Lourenço de Brindisi, Granada, Vianney): nada localizado, mas SÓ por busca na web; não varri os corpora (a confirmar na pesquisa do capítulo).
- Agostinho: poucos trechos (De civ. Dei e Contra Faustum não citam Rute por nome).

## Armadilhas
- Corte por palavra-chave: «Ruth», «Noemi» e «Orpha» sem contexto vão para Rt 1; «Booz» sem contexto, para Rt 4 (genealogia, Mt 1,5); capítulo e versículo exatos a conferir. Rt 2 e 3 quase só aparecem por nota de Migne de Ambrósio (In Lucam III) e Jerônimo (Ezequiel).
- Medievais e Gregório dão muito ruído em Rt 1 (34 e 12 trechos: tudo que cita «Ruth» cai no cap. 1).
- Tomás: Suma e Catena em latim do Corpus Thomisticum (conferir direitos). A *Lectura super Matthaeum* e a Catena in Lucam (genealogia, Lc 3) não foram localizadas/baixadas.
- Papas, CIC, liturgia: só pistas com link (direito autoral); a tradução da CNBB não se copia. CIC é pt-PT (vatican.va).
- Grupo latinos (Rábano, Ruperto, Hugo, Comestor, Lápide, Isidoro) fora desta saída. Obras no Corpus Corporum conhecidas só por idno do cache; Leão Magno, Cassiodoro e Beda além das já listadas não foram ampliados (mapa de idno parcial em `modernos/idx.txt`).

## Origem dos .txt do cache (`pesquisa/cache/rute/`)
- `cc_<idno>.txt` do Corpus Corporum: copiados de `cache/juizes/`, `cache/levitico/` etc. ou dos caches de `Software MEU/taioe/biblia/pesquisa/cache/*`; baixados de https://mlat.uzh.ch/php_modules/download.php?idno=N&type=file-txt: as obras de Agostinho adicionadas e as de Bernardo (11186–11330).
- `modernos/santos/sth*.html` (Suma): copiados de `cache/juizes/modernos/santos`; `cmt01.html` (Catena aurea Mt 1–2): baixado de https://www.corpusthomisticum.org/cmt01.html.
- `modernos/catecismo/` e liturgia (`cache/juizes/modernos/liturgia`, tabelas de Felix Just): copiados do Juízes.
- Rascunhos em `~/.cache/taioe-cont-rute-base/modernos/` (`idx.txt`: mapa parcial de idno).
