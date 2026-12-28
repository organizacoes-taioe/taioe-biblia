"""Agostinho (124 Tractatus), Alcuíno, Pseudo-Beda, Ruperto, Comestor (Corpus Corporum do cache) e Glosa ordinaria (PL 114, OCR), por capítulo de João.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/joao-lat-curtos.py"""
import collections, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('joao-lat-comum')
C = T.C
CORTE = 'Cortado pelo texto do Corpus Corporum; [col. N] = coluna da PL.'
ROM = r'([IVXL]+)\b'

# Agostinho: o cabeçalho de cada tractatus diz «Cap. N, ℣ …»
L, url = T.cc(7323)
ms = [i for i, l in enumerate(L) if re.match(r'^\s+TRACTATUS [IVXLC]+\b', l)]
por, probs, ant = collections.defaultdict(list), [], 1
for k, i in enumerate(ms):
    fim = ms[k + 1] if k + 1 < len(ms) else len(L)
    num = re.match(r'^\s+TRACTATUS ([IVXLC]+)', L[i]).group(1)
    cab = []
    for l in L[i:i + 14]:
        if not l.strip() and len(cab) > 1:
            break
        cab.append(l)
    cab = ' '.join(cab)
    caps = [C.romano(x) for x in re.findall(r'Cap(?:ut|\.)?,? ' + ROM, cab) if C.romano(x) <= 21]
    fix = {'L': [11, 12], 'LVII': [13]}
    caps = fix.get(num, caps)
    p = T.pontos('\n'.join(L[i:fim]))
    dom = max(p, key=p.get) if p else ant
    if not caps:
        caps = [dom]
        probs.append(f'tract. {num}: sem «Cap.» no cabeçalho; capítulo por citação ({dom})')
    elif dom not in caps and p[dom] > 3 * p.get(caps[0], 0) + 5:
        probs.append(f'tract. {num}: cabeçalho diz {caps}, citações apontam {dom}; ficou o cabeçalho')
    ant = caps[-1]
    for c in dict.fromkeys(caps):
        por[c].append((C.cortar(L, i, fim), f'tractatus {num}'))
print(len(ms), 'tractatus')
T.gravar('agostinho-tractatus-in-ioannem', 'Santo Agostinho (354–430)', 'In Iohannis evangelium tractatus CXXIV', dict(por), 'PL 35', url,
         CORTE + ' Cada tractatus inteiro, no capítulo do seu cabeçalho.', probs)

# Pseudo-Beda: CAPUT = capítulo de João
L, url = T.cc(8469)
ms = [(i, 1 if m.group(1) == 'PRIMUM' else C.romano(m.group(1))) for i, l in enumerate(L) for m in [re.match(r'^\s+CAPUT (PRIMUM|[IVXL]+)\b', l)] if m]
T.gravar('beda-in-ioannis-evangelium-expositio', 'Pseudo-Beda (atribuído a São Beda, † 735)', 'In S. Joannis Evangelium expositio', T.fatiar(L, ms), 'PL 92', url, CORTE + ' Autoria de Beda contestada.')

# Alcuíno: capita próprios (44); cada um no capítulo de João pelas citações
L, url = T.cc(8680)
a = next(i for i, l in enumerate(L) if re.match(r'^\s+CAPUT PRIMUM', l))
r = T.segmentar(L, a, len(L), 12, C.CAPS)
por = T.fatiar(L, [(r[c], c) for c in sorted(r, key=r.get)], cobre='o capítulo (fronteiras por citações, aproximadas)')
T.gravar('alcuino-commentaria-in-ioannem', 'Alcuíno de York (c. 735–804)', 'Commentaria in S. Joannis Evangelium, libri VII', por, 'PL 100', url,
         CORTE + ' Os CAPUT são a divisão do autor; o corte por capítulo de João foi feito pelas citações (±1 parágrafo).')

# Ruperto: CAP. N no texto quando há; o resto por citações
L, url = T.cc(10883)
a = next(i for i, l in enumerate(L) if 'LIBER PRIMUS' in l)
r = T.segmentar(L, a, len(L), 25, C.CAPS, titulo=re.compile(r'^\s*CAP\. ([IVXL]+)\.'), bonus=60)
ks = sorted(r, key=r.get)
T.gravar('ruperto-commentaria-in-ioannem', 'Ruperto de Deutz (c. 1075–1129)', 'Commentaria in Evangelium S. Joannis, libri XIV', T.fatiar(L, [(r[c], c) for c in ks]), 'PL 169', url,
         CORTE + ' Fronteiras pelos títulos CAP. e, onde faltam, por citações (aproximadas).', [f'sem corte: caps {f}' for f in [sorted(set(C.CAPS) - set(r))] if f])

# Comestor, Historia evangelica: capítulos cujo texto citado é sobretudo de João
L, url = T.cc(11575)
a = next(i for i, l in enumerate(L) if l.strip() == 'HISTORIA EVANGELICA.')
ms = [i for i in range(a, len(L)) if re.match(r'^\s+CAP\. [IVXL]+\.', L[i])]
achou = collections.defaultdict(list)
for k, i in enumerate(ms):
    j = ms[k + 1] if k + 1 < len(ms) else min(len(L), i + 200)
    t = C.cortar(L, i, j)
    if 'ACT' in L[i] or re.search(r'^\s+HISTORIA ACT', t, re.M):
        break
    p = T.pontos(t)
    if p:
        c = max(p, key=p.get)
        if p[c] >= 4:
            achou[c].append((p[c], i, t, L[i].strip()))
por = {}
for c, ls in achou.items():
    ls.sort(reverse=True)
    for q, i, t, tit in ls[12:]:
        C.pista(c, 'lat', f'Comestor, Historia evangelica, {tit} (cc_11575, linha {i + 1})')
    por[c] = [(t, tit) for q, i, t, tit in sorted(ls[:12], key=lambda x: x[1])]
T.gravar('comestor-historia-evangelica', 'Pedro Comestor († c. 1178)', 'Historia scholastica, Historia evangelica', por, 'PL 198', url,
         'Harmonia dos quatro Evangelhos: entraram os capítulos cujo texto citado é sobretudo de João (podem tratar também dos paralelos).', passagens=True)

# Glosa ordinaria, PL 114
N = 'pl114_djvu.txt'
r = T.segmentar(T.linhas(N), 29121, 34979, 20, C.CAPS, titulo=T.CAP_RE, bonus=30)
print('glosa', {c: r[c] + 1 for c in sorted(r)})
T.gravar('glosa-ordinaria-ioannem', 'Glosa ordinaria (escola de Anselmo de Laon, séc. XII; na PL sob Valafrido Estrabão)', 'Glossa ordinaria, Evangelium secundum Joannem',
         T.trechos(N, r, 34979, folga=(20, 20), A=29121, cobre='o capítulo (fronteiras aproximadas, com folga)', nota_linha='; fronteiras aproximadas'),
         'PL 114', 'https://archive.org/details/patrologiaecursu0114mign', 'OCR sem correção, duas colunas. Corte pelos títulos CAPUT e trigramas.',
         [f'sem corte: caps {f}' for f in [sorted(set(C.CAPS) - set(r))] if f])
T.extras()
