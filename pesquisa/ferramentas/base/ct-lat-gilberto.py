"""Gilberto de Hoyland, 48 sermões sobre Ct 3,1–5,10 (cc 11316, PL 184).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-gilberto.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
L = C.cc_linhas(11316)
H = []
for i, l in enumerate(L):
    m = re.match(r'\s*(?:\S+ )?SERMON? +([IVXL]+)\b', l)
    if m:
        H.append((C.romano(m.group(1)), i))
assert [n for n, _ in H] == list(range(1, 48 + 1)), [n for n, _ in H]
pos = dict(H)
for cap, de, ate in [(3, 1, 11), (3, 12, 21), (4, 22, 31), (4, 32, 40), (5, 41, 48)]:
    a = 0 if de == 1 else pos[de]
    b = pos.get(ate + 1, len(L))
    T.gravar(11316, 'gilberto-sermones', 'Gilberto de Hoyland', 'Sermones in Canticum Salomonis' + f', sermões {de}–{ate}', [(cap, a, b)], 184,
             sufixo=f'{de:02d}-{ate:02d}', cobre=f'sermões {de}–{ate}', notas='Continuação dos sermões de São Bernardo; cada sermão vai inteiro. O sermão 40 («Veniat dilectus meus in hortum suum») é o nosso 4,16.')
