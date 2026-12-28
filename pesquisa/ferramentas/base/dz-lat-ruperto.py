"""Ruperto de Deutz, Commentaria in duodecim prophetas minores (Corpus Corporum 10877, PL 168): dez profetas (até Malaquias), cortados por capítulo pelas citações.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dz-lat-ruperto.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('dz-lat-comum')
C = T.C
L = C.cc_linhas(10877)
NOMES_LAT = ('OSEE', 'JOELEM', 'AMOS', 'ABDIAM', 'JONAM', 'MICHAEAM', 'NAHUM', 'HABACUC', 'SOPHONIAM', 'AGGAEUM', 'ZACHARIAM', 'MALACHIAM')
prol = {}
for i, n in enumerate(NOMES_LAT):
    k = next((k for k, l in enumerate(L) if k > 100 and re.match(rf'^\s+(PROLOGUS( D\.)? RUPERTI IN {n}\b|IN {n} PROPHETAM COMMENTARIORUM)', l)), None)
    if k is not None:
        prol[i] = k
print('livros', [T.SIGLA[i] for i in prol], 'sem', [T.SIGLA[i] for i in range(12) if i not in prol])
# o livro de Miqueias abre em «PROLOGUS … IN MICHAEAM»; o de Naum (se houver) vai do «LIBER PRIMUS» depois dele
if 6 not in prol and 5 in prol and 7 in prol:
    lp = [k for k in range(prol[5] + 200, prol[7]) if re.match(r'^\s+LIBER PRIMUS', L[k])]
    if lp:
        prol[6] = lp[-1]
ks = sorted(prol)
por = {}
for n, i in enumerate(ks):
    a, b = prol[i], prol[ks[n + 1]] if n + 1 < len(ks) else len(L)
    chs = [(i, c) for c in range(1, T.NCAP[i] + 1)]
    r = T.segmentar(L, a, b, 25, chs, titulo=None) if len(chs) > 1 else {chs[0]: a}
    r[min(r, key=r.get)] = a
    o = sorted(r, key=r.get)
    for m, k in enumerate(o):
        fim = r[o[m + 1]] if m + 1 < len(o) else b
        por[k] = [(C.cortar(L, r[k], fim), 'o capítulo (fronteiras pelos trigramas, aproximadas)')]
    print(T.SIGLA[i], [(c[1], r[c]) for c in o])
for i in range(12):
    if i not in prol:
        for c in range(1, T.NCAP[i] + 1):
            T.M[i].ausente(c, 'lat', f'Ruperto, In duodecim prophetas: o texto do Corpus Corporum (10877) não traz {T.NOMES[i]}.')
T.gravar('ruperto-in-prophetas-minores', 'Ruperto de Deutz (c. 1075–1129)', 'Commentaria in duodecim prophetas minores', por, 'PL 168', C.cc_url(10877),
         'O comentário vem em livros, não em capítulos: corte pelas citações (trigramas da Vulgata), aproximado.')
T.extras()
