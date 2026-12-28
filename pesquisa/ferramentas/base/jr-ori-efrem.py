"""Santo Efrém, In Jeremiam explanatio (Assemani, Opera syr.-lat., t. II, Roma 1740): a coluna latina do OCR (cache efrem2_djvu.txt),
cortada pelos títulos CAP. legíveis e pelos lemas (3 palavras em comum com a Vulgata; «f» = «s»). APROXIMADO.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/jr-ori-efrem.py"""
import collections, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jeremias_comum as C
G = importlib.import_module('jr-gregos-comum')
ID = 'assemani-et-alii-1732-1746-ephraem-syri-opera-omnia-syr-2'
L = C.ler(C.baixar('', 'efrem2_djvu.txt', minimo=100000)).split('\n')
A0 = next(i for i in range(27850, 28000) if re.match(r'\s*CAP\.\s*I\.', L[i]))
A1 = next(i for i in range(42000, 43500) if 'THRENOS' in L[i])
def latino(l):
    s = re.sub(r'\s', '', l)
    if not s or sum(c.isascii() and c.isalpha() for c in s) / len(s) < 0.85:
        return False
    w = l.split()
    ruim = sum(1 for x in w if re.search('[a-z][A-Z]', x) or len(x) == 1 and x not in 'aàeè&')
    return ruim / len(w) < 0.3 and sum(map(len, w)) / len(w) >= 2.4 and not re.search('IN JEREMIAM|PROPHETAM', l)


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
    m = re.match(r'\s*CAP\.? *([IVXL]+)\b', l)
    if m and C.romano(m.group(1)) <= 52:
        hits.append((n, C.romano(m.group(1)), 8))
hits.sort()
ch = G.cadeia([(a, b, p) for a, b, p in hits])
porcap = collections.defaultdict(list)
for n, c, p in ch:
    porcap[c].append((n, p))
ini = {}
for c, hs in porcap.items():
    for k, (n, p) in enumerate(hs):
        if p == 8 or sum(1 for q in hs[k:k + 6] if q[0] - n <= 12) >= 3:
            ini[c] = n
            break
    else:
        if len(hs) >= 2:
            ini[c] = hs[0][0]
ini[1] = 0
# conferidos à mão no OCR (linha da coluna latina extraída); Efrém comenta 33 antes de 32
ini.update({10: 1350, 11: 1415, 12: 1475, 15: 1755, 19: 2139, 20: 2161, 21: 2238, 24: 2476, 25: 2520, 33: 2716, 32: 2734,
            43: 2831, 45: 2887, 47: 3028, 48: 3051})
NAO = [26, 27, 28, 29, 36, 37, 38, 39, 40, 41, 42, 44, 52]  # a explicação salta de 25 para 30, de 35 para 43, de 43 para 45 e acaba no 51
for c in NAO:
    ini.pop(c, None)
ordem = sorted(ini, key=lambda c: ini[c])
font = f'https://archive.org/details/{ID} (OCR _djvu.txt)'
prob, med = [], []
for k, c in enumerate(ordem):
    seg = '\n'.join(linhas[ini[c]:ini[ordem[k + 1]] if k + 1 < len(ordem) else len(linhas)])
    pont = collections.Counter(next(iter(IX[g])) for g in {tuple(f(C.norm(seg))[i:i + 3]) for i in range(len(f(C.norm(seg))) - 2)} if len(IX.get(g, ())) == 1)
    if not pont or pont.most_common(1)[0][0] != c and pont.most_common(1)[0][1] > pont[c]:
        med.append(c)
    C.gravar(c, 'efrem-in-jeremiam', 'Santo Efrém, o Sírio, In Jeremiam explanatio',
             G.campos('Santo Efrém, o Sírio (c. 306–373; atribuído)', 'In Jeremiam prophetam explanatio (tradução latina de P. Mobarak)', G.passagem(c),
                      'J. S. Assemani, Opera omnia syr. et lat., t. II, Roma 1740, pp. 98 ss. (conferir)', font, 'o capítulo (ou o que há dele)', 'la (do siríaco)'),
             seg, 'OCR da coluna latina (s longo lido como f; siríaco cortado; pode haver restos de margem). Corte por script, APROXIMADO. '
             'Comenta a Peshitta; a margem traz também excertos da cadeia de Severo de Edessa e, às vezes, de outros (conferir a autoria na imagem).')
faltam = [c for c in range(1, 53) if c not in ini]  
if faltam:
    prob.append(f'sem corte próprio (texto no capítulo anterior ou não comentados): {G.faixa(faltam)}')
    for c in faltam:
        C.ausente(c, 'ori-efrem', f'Santo Efrém, In Jeremiam (Assemani II, latim do OCR): não achado comentário a Jr {c}; a explicação salta o capítulo (conferido por lemas e palavras-chave no OCR, não na imagem).')
if med:
    prob.append(f'capítulo não dominante na medida (curto ou OCR/Peshitta): {G.faixa(med)}')
C.gravar_extras('ori-efrem')
C.finalizar()
G.registrar('jr-ori-efrem.py', 'Efrém, In Jeremiam (Assemani II, latim do OCR)', ordem, len(ordem), '; '.join(prob))
print(len(ordem), prob, len(linhas))
for c in ordem:
    print(c, ini[c], end='; ')
