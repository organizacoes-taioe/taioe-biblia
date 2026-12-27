"""São Bernardo, 86 sermões sobre o Cântico (cc 11258, PL 183).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-bernardo.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
L = C.cc_linhas(11258)
H = []
for i, l in enumerate(L):
    m = re.match(r'\s*(?:\S+ )?SERMON? +([IVXL]+)\b', l)
    if m:
        H.append((C.romano(m.group(1)), i))
assert [n for n, _ in H] == list(range(1, 86 + 1)), [n for n, _ in H]
pos = dict(H)
for cap, de, ate in [(1, 1, 23), (1, 24, 46), (2, 47, 60), (2, 61, 74), (3, 75, 86)]:
    a = 0 if de == 1 else pos[de]
    b = pos.get(ate + 1, len(L))
    T.gravar(11258, 'bernardo-sermones', 'São Bernardo de Claraval', 'Sermones in Cantica canticorum' + f', sermões {de}–{ate}', [(cap, a, b)], 183,
             sufixo=f'{de:02d}-{ate:02d}', cobre=f'sermões {de}–{ate}', notas='Cada sermão vai inteiro para o capítulo do versículo que comenta.')
