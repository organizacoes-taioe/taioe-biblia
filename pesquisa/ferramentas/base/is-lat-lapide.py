"""Cornélio a Lápide, Commentaria in Isaiam prophetam (Vivès, t. XI, 1866; OCR do archive.org, commentariainscr11lapi).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/is-lat-lapide.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('is-lat-comum')
C = T.C
NOME = 'lapide_commentariainscr11lapi_djvu.txt'
C.baixar('https://archive.org/download/commentariainscr11lapi/commentariainscr11lapi_djvu.txt', NOME, minimo=1000000)
L = T.linhas(NOME)
UNI = {'PRIMUM': 1, 'SECUNDUM': 2, 'TERTIUM': 3, 'QUARTUM': 4, 'QUINTUM': 5, 'OUINTUM': 5, 'SEXTUM': 6, 'SEPTIMUM': 7, 'OCTAVUM': 8, 'NONUM': 9,
       'NONUXM': 9, 'UNDECIMUM': 11, 'DUODECIMUM': 12}
DEZ = {'DECIMUM': 10, 'VIGESIMUM': 20, 'TRIGESIMUM': 30, 'QUADRAGESIMUM': 40, 'QUINQUAGESIMUM': 50, 'SEXAGESIMUM': 60}
ini = {}
for i, l in enumerate(L[15000:120752], 15000):
    m = re.match(r'^\W*(?:n\s+)?CAPUT ([A-Z]+)(?: ([A-Z]+))?\.\s*$', l)
    if not m:
        continue
    a, b = m.group(1), m.group(2)
    c = DEZ.get(a, 0) + UNI.get(b, 0) if a in DEZ else UNI.get(a)
    if c:
        ini.setdefault(c, i)
ini.setdefault(10, next(i for i in range(37700, 37800) if 'SYNOPSIS' in L[i]) - 2)
faltam = sorted(set(range(1, 67)) - set(ini))
assert not faltam, faltam
assert [ini[c] for c in range(1, 67)] == sorted(ini.values())
por = {}
for c in range(1, 67):
    fim = ini[c + 1] if c < 66 else 120752
    por[c] = [(f'[linhas {ini[c] + 1}–{fim} de {NOME}]\n' + '\n'.join(L[ini[c]:fim]), 'o capítulo inteiro')]
T.gravar('lapide-commentaria-in-isaiam', 'Cornélio a Lápide (1567–1637)', 'Commentaria in Isaiam prophetam', por,
         'Paris, Vivès, t. XI, 1866', 'https://archive.org/details/commentariainscr11lapi',
         'OCR sem correção (grego e hebraico ilegíveis). Cortado pelos títulos CAPUT; o «Argumentum» inicial fora. Arquivos longos: ler por lema.')
