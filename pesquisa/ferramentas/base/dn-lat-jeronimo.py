"""São Jerônimo, Commentaria in Danielem (Corpus Corporum 21346, PL 25), com Susana (13) e Bel (14) no fim.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dn-lat-jeronimo.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('dn-lat-comum')
C = T.C
L = C.cc_linhas(21346)
# nota «(Cap. N)» que marca cada capítulo: o começo é a linha com a chamada [n]
NOTAS = {1: 3, 2: 21, 3: 65, 4: 108, 5: 137, 6: 161, 7: 186, 8: 233, 9: 252, 10: 289, 11: 311, 12: 345, 13: 365, 14: 383}
ini = {}
for c, n in NOTAS.items():
    ini[c] = next(k for k, l in enumerate(L) if f'[{n}]' in l and not re.match(r'^\s+\d+:', l))
assert [ini[c] for c in range(1, 15)] == sorted(ini.values()), ini
prol = next(i for i, l in enumerate(L) if 'INCIPIT LIBER' in l)
por = {}
for c in range(1, 15):
    a, b = ini[c], ini[c + 1] if c < 14 else len(L)
    por[c] = [(C.cortar(L, a, b), 'o capítulo inteiro' + (' (Jerônimo o traz como apêndice, com as reservas do prólogo)' if c > 12 else ''))]
por[1].insert(0, (C.cortar(L, 0, ini[1]), 'o prólogo (contra Porfírio)'))
T.gravar('jeronimo-commentaria-in-danielem', 'São Jerônimo (c. 347–420)', 'Commentaria in Danielem', por, 'PL 25', C.cc_url(21346),
         'Cortado pelas chamadas das notas «(Cap. N)»; a fronteira pode cair poucas linhas depois do 1.º lema. O prólogo vai no 1. Susana e Bel no fim (13 e 14).')
