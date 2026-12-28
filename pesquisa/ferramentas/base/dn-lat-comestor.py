"""Pedro Comestor, Historia scholastica, Historia libri Danielis (Corpus Corporum 11575, PL 198).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dn-lat-comestor.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('dn-lat-comum')
C = T.C
L = C.cc_linhas(11575)
a = next(i for i, l in enumerate(L) if 'HISTORIA LIBRI DANIELIS' in l)
b = next(i for i in range(a, len(L)) if 'HISTORIA LIBRI JUDITH' in L[i])
ini = [i for i in range(a, b) if re.match(r'^ +CAP\. ', L[i])]
assert len(ini) == 20, len(ini)
# capítulos de Comestor → capítulos de Daniel (ele reordena as visões segundo a história); 16–20 (volta do exílio) ficam fora
CAPS = ((1,), (2,), (3,), (4,), (5,), (7,), (8,), (5,), (6,), (9,), (10,), (11, 12), (13,), (14,), (14,))
por = {}
for n, caps in enumerate(CAPS):
    t = C.cortar(L, ini[n], ini[n + 1])
    for c in caps:
        por.setdefault(c, []).append((t, f'cap. {n + 1} de Comestor'))
T.gravar('comestor-historia-danielis', 'Pedro Comestor († c. 1178)', 'Historia scholastica, Historia libri Danielis', por, 'PL 198', C.cc_url(11575),
         'História parafraseada com glosas. Os caps. 16–20 dele (Ciro, a volta, o templo, Cambises) não se cortaram.')
