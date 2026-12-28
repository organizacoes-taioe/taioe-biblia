"""Haimo de Auxerre (atribuído no Corpus a Haimo de Halberstadt, † c. 855), Commentaria in Isaiam (Corpus Corporum 9072, PL 116).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/is-lat-haimo.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('is-lat-comum')
C = T.C
L = C.cc_linhas(9072)
marcas = T.por_caput(L)
print(sorted(set(range(1, 67)) - {c for _, c in marcas}), 'fora de ordem:', [(a, b) for (_, a), (_, b) in zip(marcas, marcas[1:]) if b != a + 1])
T.gravar('haimo-commentaria-in-isaiam', 'Haimo de Auxerre (atribuído no Corpus a Haimo de Halberstadt, † c. 855)', 'Commentaria in Isaiam', T.fatiar(L, marcas), 'PL 116', C.cc_url(9072), 'Cortado pelos títulos CAPUT do texto digital; prólogos gerais fora.')
