"""Orígenes, duas homilias sobre o Cântico, versão de Jerônimo (cc 7164, PL 23).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-origenes.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
L = C.cc_linhas(7164)
h2 = next(i for i, l in enumerate(L) if re.match(r'\s*HOMILIA SECUNDA', l))
f = next(i for i in range(h2 + 1, len(L)) if re.search(r'Ego flos campi', L[i]))
T.gravar(7164, 'origenes-homiliae', 'Orígenes', 'Homiliae in Canticum canticorum (versão de São Jerônimo)', [(1, 0, f), (2, f, len(L))], 23,
         cobre=lambda c: 'prólogo, homilia I e homilia II até Ct 1,17' if c == 1 else 'fim da homilia II: Ct 2,1-14')
