"""Pistas do grupo lat para 1 Reis (obras que não deu para baixar e cortar na pré-pesquisa).

    python3 -I -X utf8 pesquisa/ferramentas/base/1rs-lat-pistas.py

Só grava base/_pistas-lat-extras.md nos capítulos citados (não baixa nada).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C

G = 'lat-extras'
NL = 'Nicolau de Lira, Postilla litteralis super Biblia (III Regum): fora do Corpus Corporum e sem PDF limpo conferido; procurar no archive.org («Biblia sacra cum glossa ordinaria et postilla Nicolai de Lyra», edições do séc. XV–XVII, OCR ruim) ou na edição de Roma (1471–72, Sweynheym e Pannartz). Também a «Postilla moralis» e as «Additiones» de Paulo de Burgos e Mateus Doring.'
for cap in C.CAPS:
    C.pista(cap, G, NL)
for cap in (17, 18, 19):
    C.pista(cap, G, 'São Pedro Damião (1007–1072), sermões e opúsculos sobre Elias (p. ex. sermão da festa de Santo Elias, PL 144) e as passagens sobre a vida eremítica de Elias (carmelitas e eremitas): ainda não achado texto limpo; conferir PL 144–145 no Corpus Corporum ou na Documenta Catholica Omnia.')
    C.pista(cap, G, 'Ricardo de São Vítor, Liber exceptionum (Excerptiones) e In Apocalypsim (as «duas testemunhas» Elias e Enoque): conferir PL 177 e 196; nada baixado nesta rodada.')
for cap in (6, 7, 8):
    C.pista(cap, G, 'Ricardo de São Vítor, «De Templo Salomonis» e Hugo de São Vítor, «De arca Noe mystica» e «De area Noe morali» (a arca e o templo); Pedro Comestor e Beda já estão em base/. Conferir PL 175–177.')
C.pista(8, G, 'Beda, «De tabernaculo» (Corpus 8463, PL 91, 393–498) e Pseudo-Beda «Aliquot quaestiones» (Corpus 8475): trechos sobre a arca e o oráculo; não seguidos.')
C.gravar_extras(G)
