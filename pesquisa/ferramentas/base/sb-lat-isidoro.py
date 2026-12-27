"""Isidoro, Prooemia in libros Veteris ac Novi Testamenti (idno 8215, cache): o proêmio da Sabedoria.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/sb-lat-isidoro.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('sb-lat-comum')
C = T.C
L = C.cc_linhas(8215)
a = next(i for i, l in enumerate(L) if l.strip() == 'De libro Sapientiae.')
b = a + 1
while b < len(L) and 'De Ecclesiastico' not in L[b]:
    b += 1
T.gravar('isidoro-prooemia', 'Santo Isidoro de Sevilha (c. 560–636)', 'Prooemia in libros Veteris ac Novi Testamenti',
         [(1, C.cortar(L, a, b), 'proêmio ao livro inteiro')], 'PL 83, 165', C.cc_url(8215), 'Vale para o livro todo.')
