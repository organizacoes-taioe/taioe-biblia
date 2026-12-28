"""Pistas gerais dos gregos. Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ez-gregos-pistas.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ezequiel_comum as C
C.pista(1, 'gregos', 'Policrônio de Apameia, escólios a Ezequiel (A. Mai, Nova Patrum Bibliotheca VII; dado de memória: conferir): não cortado, não há texto no cache.')
C.pista(1, 'gregos', 'Catena grega em Ezequiel (J. B. Villalpando, In Ezechielem explanationes, Roma 1596–1604, traz fragmentos gregos; dado de memória: conferir): não procurada.')
C.pista(1, 'gregos', 'São Gregório de Nissa: não há no cache obra dele sobre a visão do carro; passagens em nisseno-passagens.md, onde houver.')
C.gravar_extras('gregos')
