"""Filipe de Harveng, Commentaria in Cantica (cc 11632, PL 203): os capítulos dele agrupados pelo capítulo do Cântico.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-filipe.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
L = C.cc_linhas(11632)
pos, livro = {}, 0
for i, l in enumerate(L):
    m = re.match(r'\s*LIBER (\w+)', l)
    if m:
        livro += 1
    m = re.match(r'\s*CAPUT (PRIMUM|[IVXL]+)\b', l)
    if m:
        pos[(livro, 1 if m.group(1) == 'PRIMUM' else C.romano(m.group(1)))] = i
marcos = [(1, 0), (2, pos[(2, 18)]), (3, pos[(3, 19)]), (4, pos[(4, 7)]), (5, pos[(5, 1)]), (6, pos[(6, 1)]), (7, pos[(6, 13)]), (8, pos[(6, 33)])]
trechos = [(c, a, marcos[k + 1][1] if k < 7 else len(L)) for k, (c, a) in enumerate(marcos)]
T.gravar(11632, 'filipe-commentaria', 'Filipe de Harveng', 'Commentaria in Cantica canticorum', trechos, 203,
         avisos=['cortes pelos capítulos do próprio Filipe e lema dominante (aproximado nas fronteiras)'])
