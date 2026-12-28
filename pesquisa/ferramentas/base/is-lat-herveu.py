"""Herveu de Bourg-Dieu (c. 1080–1150), Commentaria in Isaiam (Corpus Corporum 11181, PL 181).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/is-lat-herveu.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('is-lat-comum')
C = T.C
L = C.cc_linhas(11181)
marcas = T.por_caput(L)
print(sorted(set(range(1, 67)) - {c for _, c in marcas}), 'fora de ordem:', [(a, b) for (_, a), (_, b) in zip(marcas, marcas[1:]) if b != a + 1])
T.gravar('herveu-commentaria-in-isaiam', 'Herveu de Bourg-Dieu (c. 1080–1150)', 'Commentaria in Isaiam', T.fatiar(L, marcas), 'PL 181', C.cc_url(11181), 'Cortado pelos títulos CAPUT do texto digital; prólogos gerais fora.')
