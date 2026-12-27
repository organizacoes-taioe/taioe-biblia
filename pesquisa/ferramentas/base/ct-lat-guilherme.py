"""Commentatio ex Bernardo contexta, atribuída a Guilherme de Saint-Thierry (cc 11321, PL 184).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-guilherme.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
L = C.cc_linhas(11321)
f = next(i for i, l in enumerate(L) if 'Ego flos campi' in l)
T.gravar(11321, 'guilherme-ex-bernardo', 'Guilherme de Saint-Thierry (atribuído)', 'Commentatio in Cantica ex Bernardo contexta', [(1, 0, f), (2, f, len(L))], 184,
         notas='Compêndio dos sermões 1–51 de São Bernardo; o editor hesita na autoria. Sentido moral.')
