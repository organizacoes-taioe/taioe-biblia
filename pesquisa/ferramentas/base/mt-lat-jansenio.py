"""Jansênio de Gand, Commentariorum in suam Concordiam ac totam historiam evangelicam (1582; OCR do archive.org bub_gb_wo5mgLZBLOcC).
Harmonia em capítulos próprios: cada um vai no capítulo de Mateus que mais cita. Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mt-lat-jansenio.py"""
import collections, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('mt-lat-comum')
C = T.C
NOME = 'jansenio_1582_djvu.txt'
C.baixar('https://archive.org/download/bub_gb_wo5mgLZBLOcC/bub_gb_wo5mgLZBLOcC_djvu.txt', NOME, minimo=1000000)
L = T.linhas(NOME)
H = re.compile(r'(?:C ?A ?P[VU]?T?|E ?V ?A ?N\w*CAM\.?\s*C ?A ?P)\s*\.?\s*([CLXVI][CLXVI1l ]{0,9})(?![A-Za-z])')
hits = []
for i, l in enumerate(L):
    m = H.search(l) if i > 2900 and len(l) < 60 else None
    if m:
        try:
            n = C.romano(m.group(1).replace(' ', '').replace('1', 'I').replace('l', 'I'))
        except KeyError:
            continue
        if 1 <= n <= 149:
            hits.append((i, n))
# maior cadeia não decrescente, com saltos pequenos (os números mal lidos caem fora)
best, prev = [1] * len(hits), [-1] * len(hits)
for k, (i, n) in enumerate(hits):
    for j in range(max(0, k - 80), k):
        if 0 <= n - hits[j][1] <= 6 and best[j] + 1 > best[k]:
            best[k], prev[k] = best[j] + 1, j
k = max(range(len(hits)), key=best.__getitem__)
cad = []
while k >= 0:
    cad.append(hits[k])
    k = prev[k]
ini = {}
for i, n in reversed(cad):
    ini.setdefault(n, i)
ks = sorted(ini, key=ini.get)
print(len(ks), 'capítulos de Jansênio localizados; de', ks[0], 'a', ks[-1])
por = collections.defaultdict(list)
for k, n in enumerate(ks):
    a, b = ini[n], ini[ks[k + 1]] if k + 1 < len(ks) else min(len(L), ini[n] + 1500)
    t = '\n'.join(L[a:b])
    p = T.pontos(t)
    if p:
        c = max(p, key=p.get)
        if p[c] >= 8:
            extra = f' (até o {ks[k + 1] - 1})' if k + 1 < len(ks) and ks[k + 1] > n + 1 else ''
            por[c].append((f'[linhas {a + 1}–{b} de {NOME}; cap. {n}{extra} da Concórdia]\n{t}', f'cap. {n}{extra} da Concórdia'))
for c in C.CAPS:
    if c not in por:
        C.pista(c, 'lat', f'Jansênio, Concordia evangelica: nenhum capítulo atribuído por citação; procurar em cache/mateus/{NOME}.')
T.gravar('jansenio-concordia-evangelica', 'Cornélio Jansênio, bispo de Gand (1510–1576)', 'Commentariorum in suam Concordiam ac totam historiam evangelicam partes IV', por,
         '1582', 'https://archive.org/details/bub_gb_wo5mgLZBLOcC',
         'OCR ruim. Harmonia dos quatro Evangelhos: cada capítulo de Jansênio entrou no capítulo de Mateus que mais cita; trata também dos paralelos. Fronteiras pelos títulos correntes, aproximadas; capítulos sem título lido ficam junto do anterior.', passagens=True)
T.extras()
