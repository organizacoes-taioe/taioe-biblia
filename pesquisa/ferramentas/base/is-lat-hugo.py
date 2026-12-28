"""Hugo de São Caro (e sua equipe), Postilla super Isaiam (Opera omnia, t. IV, ed. de 1669; OCR do archive.org bub_gb_78lz_oucS0QC).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/is-lat-hugo.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('is-lat-comum')
C = T.C
NOME = 'hugo_bub_gb_78lz_oucS0QC.txt'
C.baixar('https://archive.org/download/bub_gb_78lz_oucS0QC/bub_gb_78lz_oucS0QC_djvu.txt', NOME, minimo=1000000)
L = T.linhas(NOME)
TIT = re.compile(r'^.{0,25}?(?:E ?X ?P\w*\s*\S*\s*)?C ?A ?[PT]\.?\s*([IVXL][IVXLl1 T/]{0,9})\W{0,4}$')
A, B = 690, 76600
r = T.segmentar(L, A, B, 40, list(range(1, 67)), titulo=TIT)
print('sem', sorted(set(range(1, 67)) - set(r)))
ks = sorted(r)
por = {}
for n, c in enumerate(ks):
    a, b = r[c], r[ks[n + 1]] if n + 1 < len(ks) else B
    a2, b2 = max(A, a - 50), min(B, b + 50)
    por[c] = [(f'[linhas {a2 + 1}–{b2} de {NOME}; fronteiras aproximadas]\n' + '\n'.join(L[a2:b2]), 'o capítulo (fronteiras aproximadas, com folga de ~50 linhas)')]
    d = T.medir('\n'.join(L[a:b]), c)
    print(c, a, b - a, d, '' if d[0] == c else '!!', end='; ')
T.gravar('hugo-postilla-super-isaiam', 'Hugo de São Caro (c. 1200–1263)', 'Postilla super Isaiam', por,
         'Opera omnia, t. IV, ed. de 1669', 'https://archive.org/details/bub_gb_78lz_oucS0QC',
         'OCR sem correção, duas colunas: conferir na imagem. Corte por trigramas da Vulgata e títulos «Expositio cap.».')
