"""Crisóstomo, 90 homilias sobre Mateus (PG 57–58, khazarzar): cada homilia no(s) capítulo(s) da sua perícope.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mt-gregos-crisostomo.py [ver]   («ver» só lista a repartição)"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _mateus_comum as C
G = importlib.import_module('mt-gregos-comum')

t = '\n'.join(G.do_cache('esdras/crisx-In-Matthaeum.pdf.txt'))
CAB = re.compile(r'(?:5[78]\.\d+(?:\.\d+)?\s+)?ΟΜΙΛΙΑ\s+[^.]{1,7}\.')
ms = list(CAB.finditer(t))
ms = [m for i, m in enumerate(ms) if not (i and m.group(0).split('ΟΜΙΛΙΑ')[1] == ms[i-1].group(0).split('ΟΜΙΛΙΑ')[1] and m.start() - ms[i-1].start() < 6000)]
assert len(ms) == 90, len(ms)
# verso em que começa a perícope de cada homilia (conferido no lema de cada uma)
LEMAS = [tuple(map(int, x.split('.'))) for x in "1.1 1.1 1.1 1.17 1.22 2.1 2.4 2.11 2.16 3.1 3.7 3.13 4.1 4.12 5.1 5.17 5.27 5.38 6.1 6.16 6.24 6.28 7.1 7.21 7.28 8.5 8.14 8.23 9.1 9.9 9.18 9.27 10.16 10.23 10.34 11.1 11.7 11.25 12.1 12.9 12.25 12.33 12.38 12.46 13.10 13.24 13.34 13.53 14.13 14.23 15.1 15.21 15.32 16.13 16.24 16.28 17.10 17.22 18.7 18.15 18.21 19.1 19.16 19.27 20.17 20.29 21.12 21.33 22.1 22.15 22.34 23.1 23.14 23.29 24.1 24.16 24.32 25.1 25.31 26.6 26.17 26.26 26.36 26.51 26.67 27.11 27.27 27.45 27.62 28.11".split()]
assert len(LEMAS) == 90
ini = [[n, m.start(), ms[n].start() if n < 90 else len(t), LEMAS[n - 1]] for n, m in enumerate(ms, 1)]
if 'ver' in sys.argv:
    for n, a, b, cv in ini:
        print(n, cv, b - a, t[a:a + 110].replace('\n', ' '))
    sys.exit()

caps_de = {}
for i, (n, a, b, cv) in enumerate(ini):
    prox = ini[i + 1][3] if i + 1 < 90 else (28, 20)
    c1 = cv[0]
    c2 = prox[0] if prox[1] > 2 else max(c1, prox[0] - 1)
    caps_de[n] = list(range(c1, max(c1, c2) + 1))
por_cap = {}
for n, cs in caps_de.items():
    for c in cs:
        por_cap.setdefault(c, []).append(n)
prob = []
for c, hs in sorted(por_cap.items()):
    corpo = '\n\n'.join(f'## Homilia {n} (perícope a partir de {ini[n-1][3][0]},{ini[n-1][3][1]})\n\n{t[ini[n-1][1]:ini[n-1][2]].strip()}' for n in hs)
    cols = [(int(v), int(k)) for v, k in re.findall(r'(?<![\d.])(5[78])\.(\d{2,3})(?![\d])', corpo)]
    ed = f'PG {min(cols)[0]}, {min(cols)[1]} – PG {max(cols)[0]}, {max(cols)[1]}' if cols else 'PG 57–58'
    d = G.dominante(c, corpo)
    if d is None:
        prob.append(f'{c} sem medida')
    elif d is not True:
        prob.append(f'{c}: mede mais {d[0]} ({d[1]}×{d[2]})')
    C.gravar(c, 'crisostomo-homiliae-in-matthaeum', 'São João Crisóstomo, Homiliae in Matthaeum',
             G.campos('São João Crisóstomo (c. 349–407)', 'Homiliae in Matthaeum (90 homilias)', f'Mt {c} (homilias {G.faixa(hs)})', ed,
                      G.kh('John Chrysostom_PG 47-64', 'In Matthaeum (homiliae 1-90).pdf'), 'as homilias cuja perícope toca o capítulo, inteiras'),
             corpo, 'Uma homilia por perícope: a que cobre dois capítulos está nos dois. Repartição por script, pelo lema de cada homilia.')
C.finalizar()
G.registrar('mt-gregos-crisostomo.py', 'Crisóstomo, Homiliae in Matthaeum', list(por_cap), len(por_cap), '; '.join(prob))
print(prob, {c: G.faixa(h) for c, h in sorted(por_cap.items())})
