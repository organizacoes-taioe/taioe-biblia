"""Ricardo de São Vítor, De eruditione hominis interioris, três livros sobre os sonhos de Dn 2, 4 e 7 (Corpus Corporum 11535, PL 196).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dn-lat-richard.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('dn-lat-comum')
C = T.C
L = C.cc_linhas(11535)
lv = [i for i, l in enumerate(L) if re.match(r'^\s+LIBER [A-Z]+\.', l)]
assert len(lv) == 3
por = {c: [(C.cortar(L, lv[k], lv[k + 1] if k < 2 else len(L)), f'livro {k + 1} (leitura tropológica do sonho)')] for k, c in enumerate((2, 4, 7))}
T.gravar('ricardo-de-eruditione', 'Ricardo de São Vítor († 1173)', 'De eruditione hominis interioris, libri III', por, 'PL 196', C.cc_url(11535),
         'Livro I: a estátua (Dn 2); II: a árvore (Dn 4); III: as quatro bestas (Dn 7). Sentido moral.')
