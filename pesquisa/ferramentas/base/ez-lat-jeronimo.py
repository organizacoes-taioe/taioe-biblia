"""São Jerônimo, Commentaria in Ezechielem, 14 livros (Corpus Corporum 21347, PL 25).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ez-lat-jeronimo.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ez-lat-comum')
C = T.C
L = C.cc_linhas(21347)
# nota «(Cap. N)» que marca cada capítulo: o começo é a linha com a chamada [n] no texto
NOTAS = {1:4, 2:103, 3:150, 4:205, 5:246, 6:282, 7:314, 8:412, 9:451, 10:480, 11:496, 13:549, 14:586, 15:620, 16:634, 17:881, 18:913, 19:1019, 20:1033, 21:1090, 22:1115, 23:1142, 24:1168, 25:1186, 26:1211, 27:1236, 28:1346, 29:1422, 30:1468, 31:1501, 32:1537, 33:1597, 34:1626, 35:1667, 36:1682, 37:1705, 38:1737, 41:1915, 42:1958, 43:1989, 44:2057, 45:2149, 46:2201, 47:2252, 48:2353}
# 12, 39 e 40 não têm nota de capítulo: 1.º lema visto no texto (12: chamada [526]; 39: «vaticinare adversum Gog»; 40: começo do livro XII)
ini = {12: next(i for i, l in enumerate(L) if l.strip() == '[526]'),
       39: next(i for i, l in enumerate(L) if 'fili hominis, vaticinare adversum Gog' in l),
       40: next(i for i, l in enumerate(L) if 'LIBER DUODECIMUS.' in l)}
for c, n in NOTAS.items():
    assert any(re.match(rf'^\s+{n}: \(Cap', l) for l in L), (c, n)
    ini[c] = next(k for k, l in enumerate(L) if f'[{n}]' in l and not re.match(r'^\s+\d+:', l))
ks = sorted(ini)
assert ks == list(range(1, 49)) and [ini[c] for c in ks] == sorted(ini.values()), [(c, ini[c]) for c in ks]
por = {}
for k, c in enumerate(ks):
    a, b = ini[c], ini[ks[k + 1]] if k + 1 < len(ks) else len(L)
    por[c] = [(C.cortar(L, a, b), 'o capítulo inteiro')]
T.gravar('jeronimo-commentaria-in-ezechielem', 'São Jerônimo (c. 347–420)', 'Commentaria in Ezechielem, libri XIV', por, 'PL 25', C.cc_url(21347),
         'Cortado pelas chamadas das notas «(Cap. N)» (12, 39 e 40 pelo lema); a fronteira pode cair poucas linhas depois do 1.º lema. O prefácio de cada livro fica no fim do capítulo anterior. Os lemas trazem também a LXX em latim.')
