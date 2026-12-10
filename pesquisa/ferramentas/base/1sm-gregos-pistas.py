"""Pistas dos gregos e orientais para I Samuel que NÃO foram seguidas (e ausências conferidas). Só grava _pistas-gregos-pistas.md e _ausentes-gregos-pistas.md.

    python3 -I -X utf8 pesquisa/ferramentas/base/1sm-gregos-pistas.py

Fontes das pistas: a leitura dos cabeçalhos das pastas da «Ψηφιακή Πατρολογία» (khazarzar, via cópia do Wayback Machine), onde NÃO há comentário a Reis/Samuel de Cirilo de Alexandria,
Basílio, Atanásio, Crisóstomo (nada sobre Reis além de De Anna e De Davide et Saule) nem catena a Reis separada da de Procópio; o resto vem do que os Padres citam.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C

G = 'gregos-pistas'
C.pista(28, G, 'Anastásio Sinaíta, Quaestiones et responsiones (PG 89, ~311–824; khazarzar: pasta Anastasius Sinaita): perguntas sobre a pitonisa de Endor e Samuel; pasta/arquivo não localizado no índice do khazarzar (conferir o PDF «Quaestiones et responsiones» em PG 89); só pista.')
C.pista(28, G, 'Diodoro de Tarso / Teodoro de Mopsuéstia sobre a pitonisa (citados por Eustátio e por Procópio): Teodoro é nestoriano, fora da comunhão; Diodoro, só em catena; só pista.')
C.pista(28, G, 'Teodoreto, Quaestiones in I Regn., pergunta ΞΓʹ (a pitonisa): já gravada em 028/base/teodoreto-quaestiones-in-regnorum.md; Procópio repete-a.')
C.pista(17, G, 'Basílio de Cesareia: não achei comentário a I Samuel nem homilia sobre Davi e Golias nas pastas Basilius Caesariensis_PG 29-32 (a conferir a Homilia sobre o Sl 33/«Davi fingindo-se louco», 1 Sm 21,13); só pista.')
C.pista(21, G, 'Atanásio, Expositiones in Psalmos (Sl 34, 55, 56: títulos «quando Davi fugiu de Saul»; 1 Sm 21–22); Eusébio de Cesareia, Comm. in Psalmos (idem): textos já cobertos pelos scripts dos Salmos (grc-atanasio-sl.py, grc-eusebio-sl.py), não repetidos aqui.')
C.pista(16, G, 'Cirilo de Alexandria: não há obra sobre Reis (a Glaphyra só cobre o Pentateuco; o De adoratione toca Davi e Saul de passagem); só pista.')
C.pista(1, G, 'Orígenes, Homilia I in I Reg. e Procópio: ver 001/base/. Hesíquio de Jerusalém, Comm. in Psalmos (títulos): pista para 1 Sm 21 e 22; não seguido.')
C.pista(24, G, 'Jacó de Sarug e Efrém: memre/hinos sobre «Davi e Saul na gruta» ou «Davi e Golias» (Bedjan, Homiliae selectae; CSCO): fora do que o Digital Syriac Corpus traz; a conferir.')
C.ausente(23, G, 'Nenhum dos gregos/orientais lidos (Teodoreto, Procópio, Orígenes, Crisóstomo, Efrém) comenta 1 Sm 23 (Ceila, Zif) além de menções de passagem.')
C.ausente(27, G, 'Nenhum dos gregos/orientais lidos comenta 1 Sm 27 (Davi em Siceleg) em separado.')
C.ausente(31, G, 'Gregos: só a conclusão do comentário de Efrém trata da morte de Saul e dos filhos (031/base/efrem-in-samuelem.md); nada de Teodoreto, Procópio ou Crisóstomo.')
C.gravar_extras(G)
C.finalizar()
