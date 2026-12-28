"""Gaspar Sánchez SJ, In Isaiam prophetam commentarii cum paraphrasi (1615; OCR do Google Books/archive.org bub_gb_V4wxgd0iYUYC).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/is-lat-sanchez.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('is-lat-comum')
C = T.C
NOME = 'sanchez_djvu.txt'
C.baixar('https://archive.org/download/bub_gb_V4wxgd0iYUYC/bub_gb_V4wxgd0iYUYC_djvu.txt', NOME, minimo=1000000)
L = T.linhas(NOME)
TIT = re.compile(r'^\W{0,3}C ?A ?P ?[VU] ?T\W{0,4}([IVXLl1][IVXLl1 ]{0,10})')
A, B = 2785, 123517
r = T.segmentar(L, A, B, 30, list(range(1, 67)), titulo=TIT, bonus=60)
print('sem', sorted(set(range(1, 67)) - set(r)))
ks = sorted(r)
por = {}
for k, c in enumerate(ks):
    a, b = r[c], r[ks[k + 1]] if k + 1 < len(ks) else B
    a2, b2 = max(A, a - 40), min(B, b + 30)
    por[c] = [(f'[linhas {a2 + 1}–{b2} de {NOME}; fronteiras aproximadas]\n' + '\n'.join(L[a2:b2]), 'o capítulo (com folga)')]
    d = T.medir('\n'.join(L[a:b]), c)
    print(c, a, b - a, d[0], d[1], '' if d[0] == c and d[1] >= 6 else '!!', end='; ')
T.gravar('sanchez-commentarii-in-isaiam', 'Gaspar Sánchez SJ (1554–1628)', 'In Isaiam prophetam commentarii cum paraphrasi', por,
         '1615', 'https://archive.org/details/bub_gb_V4wxgd0iYUYC',
         'OCR sem correção. Corte pelos títulos CAPVT e pelos trigramas da Vulgata, com folga.')
