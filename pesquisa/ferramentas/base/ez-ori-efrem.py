"""Santo Efrém, In Ezechielem explanatio (Assemani, Opera syr.-lat., t. II, Roma 1740): a coluna latina do OCR (cache jo/efrem2_djvu.txt),
cortada pelos títulos CAP. legíveis e pelos lemas (3 palavras em comum com a Vulgata; «f» = «s»). APROXIMADO.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ez-ori-efrem.py [ver]"""
import collections, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ezequiel_comum as C
G = importlib.import_module('ez-gregos-comum')
ID = 'assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-2'
L = C.ler(C.baixar('', 'efrem2_djvu.txt', minimo=100000)).split('\n')
A0 = 43169
A1 = next(i for i in range(50500, 51100) if 'DANIEL' in L[i])


def latino(l):
    s = re.sub(r'\s', '', l)
    if not s or sum(c.isascii() and c.isalpha() for c in s) / len(s) < 0.85:
        return False
    w = l.split()
    ruim = sum(1 for x in w if re.search('[a-z][A-Z]', x) or len(x) == 1 and x not in 'aàeè&')
    return ruim / len(w) < 0.3 and sum(map(len, w)) / len(w) >= 2.4 and not re.search('IN EZECH|PROPHETAM', l)


linhas = [L[i].rstrip() for i in range(A0, A1) if latino(L[i])]
f = lambda w: [x.replace('f', 's') for x in w]
IX = collections.defaultdict(set)
for c, t in C.vulgata_antiga().items():
    w = f(C.norm(t))
    for i in range(len(w) - 2):
        IX[tuple(w[i:i + 3])].add(c)
W = []
for n, l in enumerate(linhas):
    W += [(p, n) for p in f(C.norm(l))]
hits = []
for i in range(len(W) - 2):
    s = IX.get((W[i][0], W[i + 1][0], W[i + 2][0]))
    if s and len(s) == 1:
        hits.append((W[i][1], next(iter(s)), 1))
for n, l in enumerate(linhas):
    m = re.search(r'\bCA[PD]\.? *([IVXL]+)\b', l)
    if m and C.romano(m.group(1)) <= 48:
        hits.append((n, C.romano(m.group(1)), 6))
hits.sort()
ch = G.cadeia(hits)
porcap = collections.defaultdict(list)
for n, c, p in ch:
    porcap[c].append((n, p))
ini = {}
for c, hs in porcap.items():
    for k, (n, p) in enumerate(hs):
        if p > 1 or sum(1 for q in hs[k:k + 6] if q[0] - n <= 12) >= 3:
            ini[c] = n
            break
    else:
        if len(hs) >= 2:
            ini[c] = hs[0][0]
ini[1] = 0
# conferidos à mão no OCR (linha da coluna latina extraída)
MANUAL = {17: 802, 18: 870, 22: 1062, 24: 1145, 25: 1178, 28: 1202, 33: 1522, 38: 1728, 40: 1836, 43: 1854, 44: 1874, 45: 1916, 46: 1864, 47: 1924}
NAO = []
ini.update(MANUAL)
for c in NAO:
    ini.pop(c, None)
ordem = sorted(ini, key=lambda c: ini[c])
if 'ver' in sys.argv:
    print(len(linhas))
    for k, c in enumerate(ordem):
        print(c, ini[c], (ini[ordem[k + 1]] if k + 1 < len(ordem) else len(linhas)) - ini[c], len(porcap.get(c, [])), '|', ' '.join(linhas[ini[c]:ini[c] + 3])[:150])
    sys.exit()
font = f'https://archive.org/details/{ID} (OCR _djvu.txt)'
prob, med = [], []
for k, c in enumerate(ordem):
    seg = '\n'.join(linhas[ini[c]:ini[ordem[k + 1]] if k + 1 < len(ordem) else len(linhas)])
    w = f(C.norm(seg))
    pont = collections.Counter(next(iter(IX[g])) for g in {tuple(w[i:i + 3]) for i in range(len(w) - 2)} if len(IX.get(g, ())) == 1)
    if not pont or pont.most_common(1)[0][0] != c and pont.most_common(1)[0][1] > pont[c]:
        med.append(c)
    C.gravar(c, 'efrem-in-ezechielem', 'Santo Efrém, o Sírio, In Ezechielem explanatio',
             G.campos('Santo Efrém, o Sírio (c. 306–373; atribuído)', 'In Ezechielem prophetam explanatio (tradução latina)', G.passagem(c),
                      'J. S. Assemani, Opera omnia syr. et lat., t. II, Roma 1740, pp. 165 ss. (conferir)', font, 'o capítulo (ou o que há dele)', 'la (do siríaco)'),
             seg, 'OCR da coluna latina (s longo lido como f; siríaco cortado; pode haver restos de margem). Corte por script, APROXIMADO. '
             'Comenta a Peshitta; a margem pode trazer excertos de cadeias e de outros autores (conferir a autoria na imagem).')
faltam = [c for c in C.CAPS if c not in ini]
if faltam:
    prob.append(f'sem corte próprio (texto no capítulo anterior ou não comentados): {G.faixa(faltam)}')
    for c in faltam:
        ant = max([x for x in ini if x < c])
        C.pista(c, 'ori-efrem', f'Santo Efrém, In Ezechielem (Assemani II, latim do OCR): sem corte próprio para Ez {c}; se ele o comenta, está no arquivo do cap. {ant} (não conferido na imagem).')
if med:
    prob.append(f'capítulo não dominante na medida (curto ou OCR/Peshitta): {G.faixa(med)}')
C.gravar_extras('ori-efrem')
C.finalizar()
G.registrar('ez-ori-efrem.py', 'Efrém, In Ezechielem (Assemani II, latim do OCR)', ordem, len(ordem), '; '.join(prob))
print(len(ordem), prob, len(linhas))
