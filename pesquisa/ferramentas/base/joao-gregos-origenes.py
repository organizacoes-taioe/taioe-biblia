"""Orígenes sobre João (khazarzar; baixados em cache/joao/kh): Commentarii in Ioannem, tomos que restam, e os fragmentos das catenas.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/joao-gregos-origenes.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _joao_comum as C
G = importlib.import_module('joao-gregos-comum')
KH = os.path.join(C.CACHE, 'kh')
AU = 'Orígenes (c. 185–c. 253)'
PASTA = 'Origenes_PG 11-17'
# tomo -> (capítulo, versículos)
TOMOS = {1: (1, '1,1'), 2: (1, '1,1-7'), 4: (1, 'restos'), 5: (1, 'restos'), 6: (1, '1,19-29'), 10: (2, '2,12-25'), 13: (4, '4,13-54'),
         19: (8, '8,19-25'), 20: (8, '8,37-53'), 28: (11, '11,39-57'), 32: (13, '13,2-33')}
t = '\n'.join(G.do_cache('esdras/orig-Commentarii-in-evangelium-Joannis.pdf.txt') +
              G.limpar(C.ler(os.path.join(KH, 'orig-Commentarii-in-Joannem_.pdf.txt'))))
marcas, ant = [], 0
for m in re.finditer(r'(?<![\d.])(\d{1,2})\.(?:\d{1,3}|[tn])\.(?:\d{1,3}|n)(?![\d])', t):
    n = int(m.group(1))
    if n in TOMOS and n > ant:
        marcas.append((m.start(), n))
        ant = n
marcas[0] = (0, marcas[0][1])
por = {}
for i, (p, n) in enumerate(marcas):
    seg = t[p:marcas[i + 1][0] if i + 1 < len(marcas) else len(t)].strip()
    por.setdefault(TOMOS[n][0], []).append((n, seg))
prob = []
for c, l in sorted(por.items()):
    corpo = '\n\n'.join(f'## Tomo {n} (Jo {TOMOS[n][1]})\n\n{s}' for n, s in l)
    d = G.dominante(c, corpo)
    if d is not True:
        prob.append(f'{c}: {d}')
    C.gravar(c, 'origenes-commentarii-in-joannem', 'Orígenes, Commentarii in evangelium Joannis',
             G.campos(AU, 'Commentarii in evangelium Joannis', f'Jo {c} (tomos {", ".join(str(n) for n, _ in l)})', 'PG 14; texto digitado do khazarzar (cf. GCS 10)',
                      G.kh(PASTA, 'Commentarii in evangelium Joannis.pdf') + ' e ' + G.kh(PASTA, 'Commentarii in evangelium Joannis_.pdf'), 'os tomos do capítulo, inteiros'),
             corpo, 'Heracleão, citado dentro do texto, é gnóstico: as citações dele não são do autor. Edição moderna do texto crítico: citação curta.')
G.registrar('joao-gregos-origenes.py (tomos)', 'Orígenes, Commentarii in Joannem', list(por), len(por), f'tomos {[n for _, n in marcas]}; ' + '; '.join(prob))
print(sorted(por), [n for _, n in marcas], prob)

# fragmentos
t = '\n'.join(G.limpar(C.ler(os.path.join(KH, 'orig-Fragmenta-in-Joannem.pdf.txt')))[1:])
ms, ant = [], 0
for m in re.finditer(r'(?<![\d.,])(\d{1,3}) (?=[^\d\s])', t):
    n = int(m.group(1))
    if ant < n <= ant + (3 if not ant else 12):
        ms.append((m.start(), n))
        ant = n
frs = [(n, t[p:ms[i + 1][0] if i + 1 < len(ms) else len(t)].strip()) for i, (p, n) in enumerate(ms)]
kw, S = [], []
for n, s in frs:
    q = G.versiculo(s[:400])
    pt = C.pontuar(s)
    v = [min(pt.get(c, 0), 10) for c in range(1, 22)]
    if q:
        v[min(q)[0] - 1] += 12
    S.append(v)
NEG = -10 ** 9
dp, bp = [[S[0][0]] + [NEG] * 20], [[0] * 21]
for i in range(1, len(S)):
    linha, volta, best, arg = [], [], NEG, 0
    for c in range(21):
        if dp[i - 1][c] > best:
            best, arg = dp[i - 1][c], c
        linha.append(best + S[i][c])
        volta.append(arg)
    dp.append(linha)
    bp.append(volta)
c = max(range(21), key=dp[-1].__getitem__)
cad = [0] * len(S)
for i in range(len(S) - 1, -1, -1):
    cad[i] = c + 1
    c = bp[i][c]
por = {}
for (n, s), c in zip(frs, cad):
    por.setdefault(c, []).append((n, s))
for c, l in sorted(por.items()):
    C.gravar(c, 'origenes-fragmenta-in-joannem', 'Orígenes, fragmentos das catenas sobre João',
             G.campos(AU + ' (fragmentos de catenas; autenticidade desigual)', 'Fragmenta in evangelium Joannis', f'Jo {c} (fragmentos {l[0][0]}–{l[-1][0]})',
                      'GCS 10 (Preuschen, 1903), texto digitado', G.kh(PASTA, 'Fragmenta in evangelium Joannis.pdf'), 'os fragmentos do capítulo'),
             '\n\n'.join(s for _, s in l), 'Capítulo de cada fragmento dado por script (citação inicial; ordem nunca recua). Edição moderna: citação curta.')
C.finalizar()
G.registrar('joao-gregos-origenes.py (fragmentos)', 'Orígenes, Fragmenta in Joannem', list(por), len(por), f'{len(frs)} fragmentos, até o n.º {ant}; capítulo por script')
print(len(frs), ant, {c: (len(l), l[0][0], l[-1][0]) for c, l in sorted(por.items())})
