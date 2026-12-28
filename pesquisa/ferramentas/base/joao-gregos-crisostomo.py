"""Crisóstomo, 88 homilias sobre João (PG 59, khazarzar): cada homilia no(s) capítulo(s) da sua perícope.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/joao-gregos-crisostomo.py [ver]   («ver» só lista a repartição)"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _joao_comum as C
G = importlib.import_module('joao-gregos-comum')

t = '\n'.join(G.do_cache('esdras/crisx-In-Joannem.pdf.txt'))
CAB = re.compile(r'(?:59\.\d+(?:\.\d+)?\s+)?ΟΜΙΛΙΑ\s+([^.]{1,8})\.')
ms = list(CAB.finditer(t))
ms = [m for i, m in enumerate(ms) if not (i and m.group(1) == ms[i-1].group(1) and m.start() - ms[i-1].start() < 6000)]
assert len(ms) == 88, len(ms)
# verso em que começa a perícope de cada homilia (conferido no lema de cada uma)
LEMAS = [tuple(map(int, x.split('.'))) for x in "1.1 1.1 1.1 1.1 1.3 1.6 1.9 1.9 1.11 1.11 1.14 1.14 1.15 1.16 1.18 1.19 1.28 1.35 1.41 1.43 1.49 2.4 2.11 2.23 3.5 3.6 3.12 3.17 3.22 3.31 3.35 4.13 4.21 4.28 4.40 4.54 5.6 5.14 5.22 5.31 5.39 6.1 6.16 6.26 6.28 6.41 6.53 7.1 7.9 7.25 7.37 7.45 8.20 8.31 8.48 9.1 9.6 9.17 9.34 10.14 10.22 11.1 11.30 11.41 11.49 12.9 12.25 12.34 12.42 13.1 13.12 13.20 13.36 14.8 14.15 14.31 15.11 16.4 16.16 17.1 17.6 17.14 18.1 18.37 19.16 20.10 20.24 21.15".split()]
assert len(LEMAS) == 88
ini = [[n, m.start(), ms[n].start() if n < 88 else len(t), LEMAS[n - 1]] for n, m in enumerate(ms, 1)]
if 'ver' in sys.argv:
    for n, a, b, cv in ini:
        print(n, cv, b - a, t[a:a + 110].replace('\n', ' '))
    sys.exit()

caps_de = {}
for i, (n, a, b, cv) in enumerate(ini):
    prox = ini[i + 1][3] if i + 1 < 88 else (21, 25)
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
    cols = [(int(v), int(k)) for v, k in re.findall(r'(?<![\d.])(59)\.(\d{2,3})(?![\d])', corpo)]
    ed = f'PG {min(cols)[0]}, {min(cols)[1]} – PG {max(cols)[0]}, {max(cols)[1]}' if cols else 'PG 59'
    d = G.dominante(c, corpo)
    if d is None:
        prob.append(f'{c} sem medida')
    elif d is not True:
        prob.append(f'{c}: mede mais {d[0]} ({d[1]}×{d[2]})')
    C.gravar(c, 'crisostomo-homiliae-in-joannem', 'São João Crisóstomo, Homiliae in Joannem',
             G.campos('São João Crisóstomo (c. 349–407)', 'Homiliae in Joannem (88 homilias)', f'Jo {c} (homilias {G.faixa(hs)})', ed,
                      G.kh('John Chrysostom_PG 47-64', 'In Joannem (homiliae 1-88).pdf'), 'as homilias cuja perícope toca o capítulo, inteiras'),
             corpo, 'Uma homilia por perícope: a que cobre dois capítulos está nos dois. Repartição por script, pelo lema de cada homilia.')
C.finalizar()
G.registrar('joao-gregos-crisostomo.py', 'Crisóstomo, Homiliae in Joannem', list(por_cap), len(por_cap), '; '.join(prob))
print(prob, {c: G.faixa(h) for c, h in sorted(por_cap.items())})
