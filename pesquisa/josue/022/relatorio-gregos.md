# Js 22: relatório do grupo gregos (2026-11-30)

**7 achados** em `achados-gregos.json` (abaixo dos 8 a 12 pedidos: os gregos só comentam o altar por Orígenes, Teodoreto e Efrém). Nenhum autor novo (ids: origenes, teodoreto, efrem). Direitos: Orígenes e Efrém «domínio público»; Teodoreto «citação curta».

## O que entrou (uma linha cada)
- **Trecho 1 (vv. 1–8)**
  - Orígenes, H26 §2 (relevância 2): Josué despede as tribos do outro lado do Jordão com presentes: figura dos justos da Antiga Aliança, que esperaram a nossa vocação.
  - Efrém (atribuído), Assemani p. 307 (relevância 1): Josué louva a fidelidade dos rubenitas, que ajudaram os irmãos como prometeram, e os despede com bons votos.
- **Trecho 2 (vv. 9–34)**
  - Orígenes, H26 §3 (relevância 3): a resposta das tribos aos enviados de Fineias: o altar é figura e imagem do altar verdadeiro, para que ninguém diga um dia que o rio as separa.
  - Orígenes, H26 §3 (relevância 3): o altar mostra que os justos anteriores a Cristo são nossos irmãos: um só rebanho e um só pastor.
  - Teodoreto, pergunta XIX (relevância 2): as nove tribos tomam o altar por apostasia e querem ir à guerra; Josué e Eleazar mandam Fineias.
  - Teodoreto, pergunta XIX (relevância 3): o altar era memorial da comunhão na fé; os enviados voltam alegres, em paz.
  - Efrém (atribuído), p. 307 (relevância 2): o altar é monumento para os pósteros, e o testemunho ali dado é oferta espiritual, não vítimas.

## Atenção na seleção
- Orígenes 3 de 7 (acima de um terço por pouco), Teodoreto 2, Efrém 2.
- Não entraram: o fim da H26 §3 (Aarão entre mortos e vivos; «ecce relinquetur vobis domus vestra deserta»), porque a leitura é contra os judeus e liga-se só de longe a Js 22; o principal pode retomá-lo (GCS pp. 462–463, já lido na imagem). A parte de Teodoreto sobre a idolatria dos judeus de seu tempo («τοῦτο ἐχρῆν καὶ τοὺς νῦν Ἰουδαίους εἰδέναι…») também ficou de fora.
- Efrém: leitura direta da imagem da p. 307 do volume de Assemani (n327 no archive.org), sem nome de outro autor na margem; grafia modernizada (s longo → s, æ → ae). Atribuição incerta: marcar como «atribuído».
- Procópio de Gaza (catena) copia Orígenes H26 (e o final do seu comentário coincide com o fim da H26).
- O pecado de Fegor e de Acã que caiu sobre todos (vv. 17–20): nenhum grego do grupo o comenta aqui (Orígenes H7 §6 já está em Js 7).
- Os Padres gregos que falam do juízo apressado, da correção fraterna (Mt 18,15) etc. não citam este episódio: busca por βωμὸς + Ῥουβήν / Φινεές no corpus não deu comentário.

## Quem não comenta
- Afraates (Dem. 8): bloco reconhecido pela máquina é falso positivo (José e os irmãos); Crisóstomo, Cirilo, Atanásio, Basílio, os Gregórios, Eusébio, Clemente Romano, Justino, Irineu, Isidoro de Pelúsio, Padres do deserto, Romano, Jacó de Sarug, hinografia: nada.
- Crisóstomo, *Synopsis* (e Atanásio, *Synopsis*): só listam que Fineias foi enviado.

## Para outros capítulos
- Js 21: Teodoreto XIX (início, sobre os levitas), já em `021/achados-gregos.json`.
- Js 23 e 24: Teodoreto XIX (as palavras de despedida e de pacto de Josué).

## Como se procurou
- Partiu-se de `BASE.md` e de `base/` do capítulo. O latim de Orígenes (Rufino) foi transcrito **da imagem da GCS 30** (Baehrens 1921, archive.org `origenes-werke.-bd-7-1921`, página P = imagem n(P+36)); as páginas citadas foram todas lidas na imagem (o OCR da GCS tem lacunas nessas páginas). Onde a GCS e a PG 12 diferem (ex.: «ex Zelpha», não «ex Lia», em H26 §3), seguiu-se a GCS.
- O grego (Teodoreto, Cirilo, Atanásio) foi comparado letra a letra, sem acento, com o texto-fonte (`gregos/verg.py`); as quebras de linha e os números de página soltos foram unidos.
- Busca no corpus grego já convertido (966 obras, `cache/genesis/gregos`, índice próprio em `~/.cache/taioe-cont-js18-22/gregos/idx.pkl`) por frases do capítulo em grego normalizado: ver cada capítulo.
