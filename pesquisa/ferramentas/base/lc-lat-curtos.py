"""Ambrósio, Beda, Agostinho (Quaestiones II), Bruno de Segni, Haimo (homilias sobre perícopes de Lucas), Comestor (Corpus Corporum do cache) e Glosa ordinaria
(PL 114, OCR), por capítulo de Lucas. Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lc-lat-curtos.py"""
import collections, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('lc-lat-comum')
C = T.C
CORTE = 'Cortado pelo texto do Corpus Corporum; [col. N] = coluna da PL.'


def corrido(L, a, b, passo, **kw):
    r = T.segmentar(L, a, b, passo, C.CAPS, **kw)
    ks = sorted(r, key=r.get)
    return r, T.fatiar(L, [(r[c], c) for c in ks], fim=b, cobre='o capítulo (fronteiras por citações, aproximadas)'), [f'sem corte: caps {f}' for f in [sorted(set(C.CAPS) - set(r))] if f]


# Ambrósio: dez livros na ordem de Lucas
L, url = T.cc(6965)
a = next(i for i, l in enumerate(L) if 'LIBER PRIMUS.' in l)
r, por, pr = corrido(L, a, len(L), 10)
print('ambrosio', {c: r[c] for c in sorted(r)})
T.gravar('ambrosio-expositio-in-lucam', 'Santo Ambrósio (c. 339–397)', 'Expositio Evangelii secundum Lucam, libri X', por, 'PL 15', url, CORTE + ' Sem divisão por capítulo no texto: fronteiras por citações (±1 parágrafo).', pr)

# Beda: títulos CAPUT (III = «CAPUT XXVIII [sic]» é o 7)
L, url = T.cc(8470)
ms = []
for i, l in enumerate(L):
    m = re.match(r'^\s+CAPUT (PRIMUM|[IVXL]+)\b', l)
    if m:
        c = 1 if m.group(1) == 'PRIMUM' else C.romano(m.group(1))
        ms.append((i, 7 if c == 28 else c))
if 5 not in {c for _, c in ms}:
    i4 = next(i for i, c in ms if c == 4)
    i6 = next(i for i, c in ms if c == 6)
    r5 = T.segmentar(L, i4, i6, 8, [4, 5])
    if 5 in r5:
        ms.append((r5[5], 5))
    ms.sort()
print('beda', [c for _, c in ms])
T.gravar('beda-in-lucae-evangelium-expositio', 'São Beda (c. 672–735)', 'In Lucae Evangelium expositio, libri VI', T.fatiar(L, ms), 'PL 92', url, CORTE + ' Cortado pelos títulos CAPUT (o 5 por citações).')

# Agostinho, Quaestiones evangeliorum II
L, url = T.cc(7324)
a = next(i for i, l in enumerate(L) if 'LIBER SECUNDUS. Quaestiones in Evangelium secundum Lucam' in l)
R = re.compile(r'^\s+(?:QUAEST\. )?([IVXL]+)\. ?\[ ?(?:LUC|Ib|Luc)\.?,? (?:c(?:ap)?\. )?([IVXL]+)')
ms = [(i, R.match(L[i])) for i in range(a, len(L)) if R.match(L[i])]
por = collections.defaultdict(list)
for k, (i, m) in enumerate(ms):
    por[C.romano(m.group(2))].append((C.cortar(L, i, ms[k + 1][0] if k + 1 < len(ms) else len(L)), f'quaestio {m.group(1)}'))
print('agostinho', len(ms))
T.gravar('agostinho-quaestiones-evangeliorum', 'Santo Agostinho (354–430)', 'Quaestiones evangeliorum, liber II (sobre Lucas)', por, 'PL 35', url, CORTE, passagens=True)

# Bruno de Segni
L, url = T.cc(10809)
a = next(i for i, l in enumerate(L) if '######' in l) + 1 if any('######' in l for l in L) else 0
r, por, pr = corrido(L, a, len(L), 8)
T.gravar('bruno-de-segni-commentaria-in-lucam', 'São Bruno de Segni (c. 1045–1123)', 'Commentaria in Lucam', por, 'PL 165', url, CORTE + ' Fronteiras por citações.', pr)

# Haimo de Halberstadt (Remígio/Haimo de Auxerre): homilias cujo Evangelho é de Lucas
OUTROS = [importlib.import_module(m) for m in ('_mateus_comum', '_marcos_comum', '_joao_comum')]
for O in OUTROS:
    O.vulgata_antiga()
L, url = T.cc(9086)
ms = [i for i, l in enumerate(L) if re.match(r'^\s+HOMILIA ', l)]
por = collections.defaultdict(list)
for k, i in enumerate(ms):
    fim = ms[k + 1] if k + 1 < len(ms) else len(L)
    ab = '\n'.join(L[i + 1:i + 9])
    lc = C.cap_vg(ab, n=3, palavras=60, minimo=3)
    if not lc:
        continue
    q = C.cap_vg(ab, n=4, palavras=60, minimo=1)
    pl = sum(C.cap_vg(ab, n=4, palavras=None).values())
    outro = max(sum(O.cap_vg(ab, n=4, palavras=None).values()) for O in OUTROS)
    if pl > outro:
        por[lc].append((pl, C.cortar(L, i, fim), L[i].split('.')[0].strip()))
for c, ls in por.items():
    ls = ls[:12]
    por[c] = [(t, rot) for _, t, rot in ls]
T.gravar('haimo-homiliae', 'Haimo (de Halberstadt na PL; atribuído a Haimo de Auxerre, séc. IX)', 'Homiliae de tempore', dict(por), 'PL 118', url,
         'Homilias inteiras cujo Evangelho do dia é de Lucas (pela abertura; quando o texto é igual ao de outro Evangelho, pode ter ficado de fora).', passagens=True)

# Comestor, Historia evangelica
L, url = T.cc(11575)
a = next(i for i, l in enumerate(L) if l.strip() == 'HISTORIA EVANGELICA.')
ms = [i for i in range(a, len(L)) if re.match(r'^\s+CAP\. [IVXL]+\.', L[i])]
achou = collections.defaultdict(list)
for k, i in enumerate(ms):
    j = ms[k + 1] if k + 1 < len(ms) else min(len(L), i + 200)
    t = C.cortar(L, i, j)
    if re.search(r'^\s+HISTORIA ACT', t, re.M):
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
         'Harmonia dos quatro Evangelhos: entraram os capítulos cujo texto citado é sobretudo de Lucas (podem tratar também dos paralelos).', passagens=True)

# Glosa ordinaria, PL 114
N = 'pl114_djvu.txt'
r = T.segmentar(T.linhas(N), 19984, 29120, 25, C.CAPS, titulo=T.CAP_RE, bonus=30)
print('glosa', {c: r[c] + 1 for c in sorted(r)})
T.gravar('glosa-ordinaria-lucam', 'Glosa ordinaria (escola de Anselmo de Laon, séc. XII; na PL sob Valafrido Estrabão)', 'Glossa ordinaria, Evangelium secundum Lucam',
         T.trechos(N, r, 29120, folga=(20, 20), A=19984, cobre='o capítulo (fronteiras aproximadas, com folga)', nota_linha='; fronteiras aproximadas'),
         'PL 114', 'https://archive.org/details/patrologiaecursu0114mign', 'OCR sem correção, duas colunas. Corte pelos títulos CAPUT e trigramas.',
         [f'sem corte: caps {f}' for f in [sorted(set(C.CAPS) - set(r))] if f])
T.extras()
