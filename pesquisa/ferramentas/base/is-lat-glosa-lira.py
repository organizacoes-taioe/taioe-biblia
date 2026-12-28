"""Biblia sacra cum Glossa ordinaria, Postilla de Nicolau de Lira e Additiones, t. IV (Veneza 1603; OCR do archive.org, ruim, colunas misturadas).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/is-lat-glosa-lira.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('is-lat-comum')
C = T.C
NOME = 'glossa_1603_04_djvu.txt'
L = T.linhas(NOME)
r = T.segmentar(L, 672, 83600, 40, list(range(1, 67)))
r[31] = 43339  # título CAP. XXXI
ks = sorted(r)
assert ks == list(range(1, 67)) and [r[c] for c in ks] == sorted(r.values()), sorted(set(range(1, 67)) - set(r))
por = {}
for c in ks:
    a, b = r[c], r[c + 1] if c < 66 else 83600
    a2, b2 = max(672, a - 60), min(83600, b + 60)
    por[c] = [(f'[linhas {a2 + 1}–{b2} de {NOME}; fronteiras aproximadas]\n' + '\n'.join(L[a2:b2]), 'o capítulo (fronteiras aproximadas, com folga de ~60 linhas)')]
T.gravar('glosa-lira-1603', 'Glosa ordinaria com Nicolau de Lira († 1349)', 'Biblia sacra cum Glossa ordinaria et Postilla, t. IV, Super Isaiam', por,
         'Veneza, 1603, t. IV', 'https://archive.org/details/bibliorumsacror04strauoft',
         'OCR ruim, com as colunas da Glosa e da Postilla misturadas: conferir na imagem. Corte por trigramas da Vulgata e títulos CAP.')
