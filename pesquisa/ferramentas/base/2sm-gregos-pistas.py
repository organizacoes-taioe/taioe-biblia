"""Pistas dos gregos e orientais para II Samuel que NÃO foram seguidas (e ausências conferidas). Só grava _pistas-gregos-pistas.md e _ausentes-gregos-pistas.md.

    python3 -I -X utf8 pesquisa/ferramentas/base/2sm-gregos-pistas.py

Fontes: a leitura dos índices das pastas da «Ψηφιακή Πατρολογία» (khazarzar, via Wayback Machine) para Crisóstomo, Procópio, Teodoreto, Cirilo, Dídimo, Orígenes, Basílio, Nazianzo, Nissa, Atanásio.
Confirmado: não há comentário a Reis/Samuel de Basílio, Gregório de Nazianzo, Gregório de Nissa nem Atanásio (só trechos nos Salmos: ver 2sm-gregos-padres.py); o PDF de Dídimo «Commentarii in Octateuchum et Reges»
(PG 39, 1109–1122) só traz fragmentos do Octateuco (nada de Reis); a pasta de Procópio (PG 87a–87c) no khazarzar não tem os Commentarii in Regna (o texto vem do OCR do archive.org).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_comum as C

G = 'gregos-pistas'
C.pista(11, G, 'Teodoreto de Ciro, Interpretatio in Psalmos (PG 80, 857–1997): os títulos dos Sl 3, 7, 33, 50, 51, 53, 55–56, 58–59, 62, 142 e 144 aplicam 2 Sm 11–12 e 15–18; PDF grande, não varrido. Mesma busca para Eusébio de Cesareia, Comm. in Psalmos (PG 23–24) e Hesíquio de Jerusalém: pistas para os caps. 11, 12, 15, 16, 17.')
C.pista(12, G, 'Dídimo de Alexandria, Comm. in Psalmos (Papiros de Tura; ed. Gronewald, não na PG): Sl 50 e as menções a Natã e a Betsabeia; fora do que o khazarzar traz; só pista.')
C.pista(7, G, 'Orígenes, Hom. in Lc 8 / Contra Celsum, Eusébio, Dem. ev. VII: citam 2 Sm 7,12-16 (a promessa a Davi): fora deste lote; ver a pesquisa dos Salmos 88/131 (Vulgata) e do Evangelho.')
C.pista(6, G, 'Gregório de Nissa, In Psalmos (título do Sl 58/«Mical»: 1 Sm 19, não 2 Sm 6) e De vita Mosis II (a arca): não é comentário de 2 Sm 6; a dança de Davi diante da arca fica em Ambrósio (De officiis) e Jerônimo (Ep. 22), em 006/base/ (latinos).')
C.pista(23, G, 'A água de Belém (2 Sm 23,15-17): nenhum grego varrido a comenta; só a Synopsis de Pseudo-Atanásio a resume (023/base/pseudo-atanasio-synopsis-reis-ii.md). Procurar nos latinos (Ambrósio, De officiis I) e nas homilias sobre a mortificação.')
C.pista(24, G, 'O recenseamento de Davi (2 Sm 24 / 1 Cr 21): Orígenes o discute em homilias e no De principiis (Satanás induz Davi a numerar): conferir a edição, não varrida aqui; Teodoreto, Q. ΜΕʹ (já em 024/base/teodoreto-…), é a explicação grega principal.')
C.ausente(9, G, 'Nenhum dos gregos/orientais lidos (Teodoreto, Procópio, Orígenes, Cirilo, Crisóstomo, Efrém) comenta 2 Sm 9 (Mefiboset) além de menções de passagem; Teodoreto, Q. ΚΓʹ, toca o cap. 9 só ao fim da resposta sobre os carros dos sírios.')
C.ausente(4, G, 'Gregos: o caps. 4 (morte de Isboset) não tem pergunta de Teodoreto nem trecho de Procópio; só Efrém (ori-efrem) comenta.')
C.ausente(20, G, 'Gregos: Teodoreto ΛΗʹ–ΜΑʹ cobre 2 Sm 20; Procópio sem marca para este capítulo (o trecho de 20 pode estar dentro do 19/21 no OCR).')
C.gravar_extras(G)
C.finalizar()
