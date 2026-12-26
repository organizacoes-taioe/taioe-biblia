"""Provérbios, grupo gregos: Procópio de Gaza, Commentarii in Proverbia (PG 87/1, 1221–1544; texto grego e, ao lado, o latim de Clauser), a partir do
OCR do archive.org (`patrologiaecurs267unkngoog`, já no cache de 1samuel como proc_lat_djvu.txt; linhas 77717 até o fim do volume).
O OCR confunde κ/χ/x, mistura colunas e traz o latim junto: o corte é por 4-gramas da LXX normalizados (κ=χ=x, latinas parecidas -> gregas),
DP monótona na ordem de leitura da LXX. Aproximado e de OCR ruim: conferir na PG.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pv-gregos-procopio.py

Grava proverbios/<ccc>/base/procopio-comm-prov.md."""
import os, sys, re, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pv-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
problemas = []
p = None
for outro in [C.CACHE] + C.CACHES_OUTROS:
    q = os.path.join(outro, 'proc_lat_djvu.txt')
    if os.path.exists(q):
        p = q; break
if not p:
    print('sem OCR'); sys.exit(1)
L = C.ler(p).split('\n')
ini = next(i for i, l in enumerate(L) if 'COMMENTABRII IN PROVERBIA' in l)
texto = '\n'.join(L[ini:])
URL = 'https://archive.org/details/patrologiaecurs267unkngoog'
LAT = str.maketrans({'χ': 'κ', 'x': 'κ', 'k': 'κ', 'v': 'ν', 'o': 'ο', 'a': 'α', 'e': 'ε', 'i': 'ι', 'p': 'ρ', 'u': 'υ', 'ς': 'σ', 'ᾳ': 'α'})


def nw(s):
    s = C.sem_acento(s).lower().translate(LAT)
    return re.findall(r'[α-ω]+', s)


idx = {}
for (c, v), pal in C.lxx().items():
    w = [x.translate(LAT) for x in pal]
    for k in range(len(w) - 3):
        idx.setdefault(tuple(w[k:k + 4]), set()).add(c)


def pont(b):
    w, vis, out = nw(b), set(), {}
    for k in range(len(w) - 3):
        g = tuple(w[k:k + 4])
        if g in vis:
            continue
        vis.add(g)
        cs = idx.get(g)
        if cs and len(cs) <= 5:
            for c in cs:
                out[c] = out.get(c, 0) + 1
    return out


blocos = G.partir(texto.split('\n'), 1600)
ordem = G.ORDEM_LXX
S = [[pont(b).get(c, 0) for c in ordem] for b in blocos]
n, N, NEG = len(S), len(ordem), -10 ** 9
dp = [[NEG] * N for _ in range(n)]; bp = [[0] * N for _ in range(n)]
for c in range(N):
    dp[0][c] = S[0][c] if c == 0 else NEG
for b in range(1, n):
    m, a = NEG, 0
    for c in range(N):
        if dp[b - 1][c] > m: m, a = dp[b - 1][c], c
        dp[b][c] = m + S[b][c]; bp[b][c] = a
c = max(range(N), key=lambda x: dp[n - 1][x]); cad = [0] * n
for b in range(n - 1, -1, -1):
    cad[b] = c; c = bp[b][c]
caps_b = [ordem[x] for x in cad]
por = G.agrupar(blocos, caps_b)
print({k: len(v) for k, v in sorted(por.items())})
caps = G.gravar_por_cap('procopio-comm-prov', 'Procópio de Gaza, Commentarii in Proverbia (OCR da PG 87/1)', por,
    lambda c: G.campos('Procópio de Gaza (c. 465–528)', 'Commentarii in Proverbia (Ἑρμηνεία εἰς τὰς Παροιμίας; grego com o latim de Clauser ao lado)', f'Pr {c} (pela LXX)', 'PG 87/1, 1221–1544', URL,
                       'comentário a trechos do capítulo'),
    nota='OCR do archive.org (Google Books) da PG 87/1: grego com κ/χ confundidos e colunas misturadas, com o latim de Clauser intercalado; ilegível em pontos. Corte aproximado por 4-gramas da LXX (blocos de ~1600 caracteres, ordem de leitura da LXX); conferir pelo versículo e, se preciso, nas imagens da PG.')
C.gravar_extras('gregos-procopio'); C.finalizar()
G.registrar('pv-gregos-procopio', 'Procópio de Gaza, Commentarii in Proverbia (OCR PG 87/1)', caps, len(caps), 'OCR ruim')
