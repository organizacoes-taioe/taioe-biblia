# Js 11: relatório dos modernos

11 achados (abaixo da meta de 15 a 22: o capítulo é pobre entre os modernos). Trecho 1: 5; trecho 2: 6.
Lápide 5, Bolandistas 5, Granada 1: Lápide e Bolandistas passam de um terço (não havia mais material).

## O que entrou
- Lápide, v. 6: jarretar os cavalos e queimar os carros, para não confiar neles (Dt 17,16; Sl 20,8; Sl 147,10); conferido na imagem (p. 58).
- Lápide, v. 11: «não deixou sobrevivente» e o reaparecimento de Jabin em Jz 4 (p. 58).
- Lápide, v. 13: por que só Hasor foi queimada (p. 58).
- Lápide, v. 19: o hebraico «que fizesse paz» e se Josué ofereceu paz (Dt 20,10) (p. 59).
- Lápide, v. 20: endurecimento por permissão, e os arrependidos teriam sido poupados (p. 59).
- Bolandistas, n. 361 (vv. 5–6): Josué vai ao encontro do inimigo; cavalos e carros inutilizados para a confiança ser só em Deus.
- Bolandistas, n. 362 (vv. 8–11): «nenhum sobrevivente» = não deu vida a quem caiu em seu poder.
- Bolandistas, n. 371 (vv. 19–20): Deus adiou a ruína para os cananeus se converterem; Gabaon mostra que a clemência valia para os arrependidos.
- Bolandistas, n. 370 (vv. 22–23): por que não toda a terra (Dt 7,22; Sb 12,3-10: Deus dá lugar ao arrependimento). O melhor do capítulo.
- Bolandistas, n. 369 (v. 18): a guerra durou seis anos.
- Granada, Carta V ao bispo de Badajoz (v. 20): Js 11,20 aplicado à Igreja do tempo dele (aviso aos prelados).

## Como se procurou
- Varredura (regex por Js 11, Jabin, Merom, subnervare, Hasor, Enacim, «Domini sententia», e por «Josué» perto de cavalos/endurecer/descanso) em todos os caches de `PRINC/pesquisa/cache/numeros*-modernos/` e `nm19-modernos/` (Lourenço, Belarmino 1–12, Granada, Sales, Bossuet, Antônio, Teresa, Vianney, Newman, Papas, Divinum Officium) e nas 325 páginas do Corpus Thomisticum já baixadas (`~/.cache/taioe-cont-js8-12/modernos/tom/`).
- Corpus Corporum (busca de frase, filtro séc. XIII em diante): só apareceram os Bolandistas (Acta Sanctorum, set. I, 1746, texto inteiro baixado do Corpus Corporum, idno 23517).
- Lápide conferido letra a letra nas imagens do archive.org (n65 e n66 = pp. 58–59; leaf = página + 7).
- Buscas na internet por Bossuet, Newman, Tomás e Calmet: nada utilizável.

## Descartado
- Belarmino, *De gratia et libero arbitrio* II, 14, p. 280 (cita Js 11,20 entre os textos do endurecimento e responde «negative, permittendo»): já publicado em Dt 2 (`belarmino-gratia-lib-ii-14-endurecimento-seon`); o `conferir` recusaria. Só serve se o principal quiser outra parte da p. 281.
- Belarmino, *De justificatione*, lista de provas de que se cumpre a lei (cita Js 11,15 só como prova): sem comentário.
- Belarmino, nota textual sobre Js 11,19 («quae se traderet», Opera omnia I, p. 143): é crítica de leitura, sem ajuda ao leitor (Lápide diz o mesmo e entrou).
- Lourenço de Bríndisi, Quaresmal II, 2.ª-feira depois do 4.º dom. (v08, pp. 330–331): «Cristo expulsa os vendilhões como Josué expulsou os cananeus quando se completou a iniquidade deles» (nota do editor: Gn 15,16; Js 11,15–12,1): alusão de uma linha, fraca.
- Lápide: v. 4 (hipérbole da areia do mar), v. 21 (enacim), v. 23 («tomou toda a terra», coberto pelos Bolandistas) e a tropologia de Orígenes no v. 6 (repete Orígenes).
- Verbum Domini 42 (violência nas passagens do AT): não cita Josué; princípio geral, não entra.

## Não comentam
Tomás (nenhuma citação de Js 11 nas obras baixadas; Suma, Hb, Salmos, Mateus), Francisco de Sales, Bossuet, Granada (fora a carta), Antônio, Teresa, Vianney, Newman, Escrivá, Catecismo, Papas recentes (nada achado). Liturgia: só o Ofício das Leituras da sexta da 10.ª semana (Js 10,1-4; 11,15-17), sem texto litúrgico que comente.

## Autores novos
- **Bolandistas (Acta Sanctorum)**, `autor_id` «Bolandistas»: jesuítas bolandistas de Antuérpia, Acta Sanctorum, Septembris t. I (1746), comentário prévio «De S. Josue Israëlitarum duce in Palaestina» (§ XXII). Não oriental. Compilam Saliano, Abulense, Masio, Lápide e Josefo; o que têm de próprio é a explicação do endurecimento e de Sb 12. O principal decide se um autor coletivo de 1746 entra no site (se não, só ficam 6 achados).
- Luís de Granada já existe em `autores.json` («Frei Luís de Granada»).

## Problemas
- Granada: só OCR do archive.org (t. XIV das *Obras*, ed. Cuervo, pp. 450–451), não conferido na imagem; corrigi à mão «e^iim» para «enim». A data da carta (provavelmente do tempo do Concílio de Trento) não foi checada.
- Bolandistas: texto do Corpus Corporum (digital, fiel ao impresso); retirei a numeração marginal e os resumos laterais; grafia u/v do original mantida.
- Os dois autores principais coincidem em v. 6, 11, 19–20; ficam pares diferentes (Lápide cita Masio/Abulense, os Bolandistas citam Sb 12 e Dt 7).

## Para outros capítulos
- Js 12 (reis, número 31): Bolandistas, § XXIII (n. 373 ss., «Catalogus regum a Josue debellatorum»), logo depois do trecho usado aqui, e § XVIII (juramento aos gabaonitas, para Js 9); texto local em `~/.cache/taioe-cont-js8-12/modernos/js11/bol.txt` (linhas ~11892 e ~13531).
- Js 14: Lourenço, Quaresmal (v09, p. 357) sobre «Adão maior entre os enacim» (Js 14,15), e Belarmino, *De Christo* (t. V, p. 326-327); Tomás, Suma III q. 46 a. 10.
- Js 9: Granada, *Imitação de Cristo* paráfrase (t. XII, cap. 43): gabaonitas enganaram Josué por não consultarem o Senhor; Belarmino, *De Eucharistia* (Orígenes, pão velho).
- Hugo de Folieto, *De claustro animae* I, 5–6 (séc. XII), lê Js 11,6 («equos eorum subnervabis»): vai ao grupo dos latinos; também Pedro Cantor, *Verbum abbreviatum* 135 (Js 11,6 e os glutões) e Pedro Celense, Sermão VII, séc. XII.
