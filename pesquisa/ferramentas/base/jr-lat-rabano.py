"""Rábano Mauro, Expositio super Jeremiam, livros I–XVII (Corpus Corporum 8921, PL 111; XVIII–XX são Lamentações).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/jr-lat-rabano.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('jr-lat-comum')
C = T.C
L = C.cc_linhas(8921)
fim = next(i for i, l in enumerate(L) if l.strip() == 'LIBER OCTAVUS DECIMUS.')
marcas = []
for i, l in enumerate(L[:fim]):
    m = re.match(r'^\s+CAPUT (PRIMUM|[IVXL]+)\b(?: ET ([IVXL]+))?', l)
    if m:
        c = 1 if m.group(1) == 'PRIMUM' else C.romano(m.group(1))
        marcas.append((i, c, C.romano(m.group(2)) if m.group(2) else None))
print('sem', sorted(set(range(1, 53)) - {c for _, c, _ in marcas} - {d for _, _, d in marcas}))
por = {}
for k, (i, c, d) in enumerate(marcas):
    t = C.cortar(L, i, marcas[k + 1][0] if k + 1 < len(marcas) else fim)
    por.setdefault(c, []).append((t, 'o capítulo inteiro' + (f' (junto com o {d})' if d else '')))
    if d:
        por.setdefault(d, []).append((t, f'o capítulo, junto com o {c}'))
T.gravar('rabano-expositio-super-jeremiam', 'Rábano Mauro (c. 780–856)', 'Expositio super Jeremiam, libri XVII', por, 'PL 111', C.cc_url(8921),
         'Cortado pelos títulos CAPUT. Compila sobretudo Jerônimo (até o 32) e outros. Os livros XVIII–XX (Lamentações) ficaram fora.')
