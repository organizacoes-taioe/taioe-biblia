"""Glosa ordinaria (escola de Anselmo de Laon, séc. XII; na PL sob Valafrido Estrabão), Liber Isaiae prophetae (Corpus Corporum 8956, PL 113).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/is-lat-glosa-ordinaria.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('is-lat-comum')
C = T.C
L = C.cc_linhas(8956)
marcas = T.por_caput(L)
print(sorted(set(range(1, 67)) - {c for _, c in marcas}), 'fora de ordem:', [(a, b) for (_, a), (_, b) in zip(marcas, marcas[1:]) if b != a + 1])
T.gravar('glosa-ordinaria-isaias', 'Glosa ordinaria (escola de Anselmo de Laon, séc. XII; na PL sob Valafrido Estrabão)', 'Liber Isaiae prophetae', T.fatiar(L, marcas), 'PL 113', C.cc_url(8956), 'Cortado pelos títulos CAPUT do texto digital; prólogos gerais fora.')
