"""Ruperto de Deutz, De Trinitate et operibus eius, «In Danielem prophetam» (Corpus Corporum 10873, PL 167), caps. 1–17 dele.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dn-lat-ruperto.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('dn-lat-comum')
C = T.C
L = C.cc_linhas(10873)
a = next(i for i, l in enumerate(L) if 'IN DANIELEM PROPHETAM COMMENTARIORUM' in l)
ini = [i for i in range(a, a + 2500) if re.match(r'^ +CAPUT ', L[i])][:18]
assert re.match(r'^ +CAPUT XVIII\b', L[ini[17]])
CAPS = (1, 1, 1, 2, 2, 2, 3, 4, 5, 5, 6, 7, 7, 7, 9, 9, 9)  # à mão, pelo título e pela citação; o 1.º é introdução
por = {}
for n, c in enumerate(CAPS):
    por.setdefault(c, []).append((C.cortar(L, ini[n], ini[n + 1]), 'as perícopes do capítulo que Ruperto escolhe (não é comentário corrido)'))
for c in range(1, 15):
    if c not in por:
        C.ausente(c, 'lat', 'Ruperto, De Trinitate, In Danielem: não trata do capítulo (salvo citação solta).')
T.gravar('ruperto-de-trinitate', 'Ruperto de Deutz (c. 1075–1129)', 'De Trinitate et operibus eius, In Danielem prophetam', por,
         'PL 167 (ver as marcas de coluna)', 'https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrEtO', 'Capítulos de Ruperto distribuídos pela passagem citada.')
T.extras()
