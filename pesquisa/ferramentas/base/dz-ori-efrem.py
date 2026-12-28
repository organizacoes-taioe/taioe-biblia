"""Santo Efrém sobre os Profetas Menores (Assemani, Opera syr.-lat., t. II, Roma 1740): a coluna latina do OCR (cache
jo/efrem2_djvu.txt) de Oseias, Joel, Amós, Abdias, Miqueias, Zacarias e Malaquias, cortada pelos títulos CAP. e pelas sequências
de 3 palavras em comum com a Vulgata («f» = «s»). APROXIMADO. Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dz-ori-efrem.py [ver]"""
import collections, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
G = importlib.import_module('dz-gregos-comum')
C = G.C
ID = 'assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-2'
L = C.ler(C.baixar('', 'efrem2_djvu.txt', minimo=100000)).split('\n')
LIM = [('oseias', 56911), ('joel', 60123), ('amos', 61410), ('abdias', 64190), ('miqueias', 64581), ('zacarias', 67291), ('malaquias', 72435), (None, 73198)]
assert 'HOSEAM' in L[56911] and 'SERMONES' in L[73198]


def latino(l):
    s = re.sub(r'\s', '', l)
    if not s or sum(c.isascii() and c.isalpha() for c in s) / len(s) < 0.85:
        return False
    w = l.split()
    ruim = sum(1 for x in w if re.search('[a-z][A-Z]', x) or len(x) == 1 and x not in 'aàeè&')
    return ruim / len(w) < 0.3 and sum(map(len, w)) / len(w) >= 2.4 and not re.search(r'IN [A-Z]{4}|PROPHETA', l)


font = f'https://archive.org/details/{ID} (OCR _djvu.txt)'
feitos, prob = [], []
for k, (p, a) in enumerate(LIM[:-1]):
    M = G.LIVROS[p]
    linhas = [L[i].rstrip() for i in range(a, LIM[k + 1][1]) if latino(L[i]) or re.search(r'\bCA[PD]', L[i])]
    f = lambda w: [x.replace('f', 's') for x in w]
    IX = collections.defaultdict(set)
    for c, t in M.vulgata_antiga().items():
        w = f(M.norm(t))
        for i in range(len(w) - 2):
            IX[tuple(w[i:i + 3])].add(c)
    n = len(M.CAPS)
    if n == 1:
        partes = {1: linhas}
    else:
        S = [collections.Counter() for _ in linhas]
        W = [(x, i) for i, l in enumerate(linhas) for x in f(M.norm(l))]
        for j in range(len(W) - 2):
            s = IX.get((W[j][0], W[j + 1][0], W[j + 2][0]))
            if s and len(s) == 1:
                S[W[j][1]][next(iter(s))] += 1
        for i, l in enumerate(linhas):
            m = re.search(r'\bCA[PD][.,]? *([IVXL]+)\b', l)
            if m and M.romano(m.group(1)) <= n:
                S[i][M.romano(m.group(1))] += 6
        dp = [S[0][c + 1] - 1000 * c for c in range(n)]
        bp = []
        for i in range(1, len(linhas)):
            best, arg, novo, b = -10 ** 9, 0, [], []
            for c in range(n):
                if dp[c] > best:
                    best, arg = dp[c], c
                novo.append(best + S[i][c + 1])
                b.append(arg)
            dp = novo
            bp.append(b)
        c = max(range(n), key=lambda x: (dp[x], -x))
        caps = [c]
        for b in reversed(bp):
            c = b[c]
            caps.append(c)
        partes = {}
        for l, c in zip(linhas, caps[::-1]):
            partes.setdefault(c + 1, []).append(l)
    for c, ls in sorted(partes.items()):
        seg = '\n'.join(ls)
        w = f(M.norm(seg))
        pont = collections.Counter(next(iter(IX[g])) for g in {tuple(w[i:i + 3]) for i in range(len(w) - 2)} if len(IX.get(g, ())) == 1)
        fraco = not pont or pont[c] < max(pont.values())
        if fraco:
            prob.append(f'{G.SIGLA[p]} {c} fraco')
        if 'ver' in sys.argv:
            print(p, c, len(ls), dict(pont.most_common(2)), ls[0][:60])
            continue
        G.gravar(p, c, f'efrem-in-{p}', f'Santo Efrém, o Sírio, comentário a {G.NOME[p]}',
                 G.campos('Santo Efrém, o Sírio (c. 306–373; atribuído)', f'Explanatio in {G.NOME[p]} (tradução latina)', G.passagem(p, c),
                          'J. S. Assemani, Opera omnia syr. et lat., t. II, Roma 1740 (páginas a conferir)', font, 'o capítulo (ou o que há dele)', 'la (do siríaco)'),
                 seg, 'OCR da coluna latina (s longo lido como f; siríaco cortado; pode haver restos de margem). Corte por script, APROXIMADO. '
                 'Comenta a Peshitta; a margem pode trazer excertos de cadeias (conferir a autoria na imagem).')
        feitos.append((p, c))
    falta = [c for c in M.CAPS if c not in partes]
    for c in falta:
        M.pista(c, 'ori-efrem', f'Santo Efrém sobre {G.NOME[p]} (Assemani II): sem corte próprio para o cap. {c}; se o comenta, está no arquivo anterior (não conferido na imagem).')
    if falta:
        prob.append(f'{G.SIGLA[p]} sem {falta}')
for p in ('jonas', 'naum', 'habacuc', 'sofonias', 'ageu'):
    for c in G.LIVROS[p].CAPS:
        G.LIVROS[p].pista(c, 'ori-efrem', f'Santo Efrém: o t. II de Assemani não traz comentário a {G.NOME[p]} (só Oseias, Joel, Amós, Abdias, Miqueias, Zacarias e Malaquias, pelos títulos do OCR).' +
                          (' Há o sermão métrico sobre Jonas e a penitência de Nínive (em siríaco, ed. Beck, CSCO; dado de memória: conferir): não cortado.' if p == 'jonas' else ''))
if 'ver' not in sys.argv:
    G.gravar_extras('ori-efrem')
    G.finalizar()
    G.registrar('dz-ori-efrem.py', 'Efrém, Profetas Menores (Assemani II, latim do OCR)', feitos, len(feitos), '; '.join(prob))
print(len(feitos), prob)
