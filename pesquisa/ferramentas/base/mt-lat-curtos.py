"""Hilário, Jerônimo, Cromácio, Agostinho (Sermão do monte, Quaestiones), Pseudo-Beda, Pascásio (Corpus Corporum do cache), por capítulo.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mt-lat-curtos.py"""
import collections, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('mt-lat-comum')
C = T.C
CORTE = 'Cortado pelo texto do Corpus Corporum; [col. N] = coluna da PL.'


def completar(nome, r, L):
    falta = sorted(set(C.CAPS) - set(r))
    if falta:
        print(nome, 'sem', falta)
    return falta


# Jerônimo e Pascásio: pelas notas (Cap. N...)
for idno, slug, autor, obra, pl in ((7191, 'jeronimo-commentarii-in-matthaeum', 'São Jerônimo (c. 347–420)', 'Commentariorum in Evangelium Matthaei libri IV', 26),
                                    (9114, 'pascasio-expositio-in-matthaeum', 'São Pascásio Radberto (c. 790–865)', 'Expositio in Matthaeum, libri XII', 120)):
    L, url = T.cc(idno)
    ini = T.por_notas(L) if idno == 9114 else T.por_notas(L, padrao=r'^\s+(\d+): \(Cap\. *([IVXL]+)\.--Vers')
    if idno == 9114:
        ini[1] = next(i for i, l in enumerate(L) if l.startswith('CAP. I. Liber, inquit Matthaeus'))
    else:
        ini[1] = next(i for i, l in enumerate(L) if 'Liber generationis Jesu Christi. In Isaia' in l)
    marcas = T.monotono(ini)
    probs = [f'sem marca no texto: caps {f} (o trecho está no arquivo do capítulo anterior)' for f in [sorted(set(C.CAPS) - {c for _, c in marcas})] if f]
    T.gravar(slug, autor, obra, T.fatiar(L, marcas), f'PL {pl}', url, CORTE + ' Começo de cada capítulo pela chamada da nota «(Cap. N…)»: a fronteira pode errar por um parágrafo.', probs)

# Pseudo-Beda: títulos CAPUT
L, url = T.cc(8472)
marcas = []
for i, l in enumerate(L):
    m = re.match(r'^\s+CAPUT (PRIMUM|[IVXL]+)\b', l)
    if m:
        marcas.append((i, 1 if m.group(1) == 'PRIMUM' else C.romano(m.group(1))))
marcas.append((next(i for i, l in enumerate(L) if 'Vespere autem sabbati, usque videre' in l), 28))
T.gravar('beda-in-matthaei-evangelium-expositio', 'Pseudo-Beda (atribuído a São Beda, † 735)', 'In Matthaei Evangelium expositio', T.fatiar(L, marcas), 'PL 92', url,
         CORTE + ' Autoria de Beda contestada.')

# Cromácio: cada tractatus no capítulo do título
L, url = T.cc(7084)
R = re.compile(r'TRACTATUS ([IVXL]+)\b.*?In caput ([IVXL]+)(?: et ([IVXL]+))?')
ms = [(i, R.search(l)) for i, l in enumerate(L) if R.search(l)]
por = collections.defaultdict(list)
for k, (i, m) in enumerate(ms):
    t = C.cortar(L, i, ms[k + 1][0] if k + 1 < len(ms) else len(L))
    for g in (m.group(2), m.group(3)):
        if g:
            por[C.romano(g)].append((t, f'tractatus {m.group(1)}'))
T.gravar('cromacio-tractatus-in-matthaeum', 'São Cromácio de Aquileia († c. 408)', 'Tractatus in Evangelium S. Matthaei', por, 'PL 20', url,
         CORTE + ' A PL traz só 17 tractatus (Mt 3; 5–6); a edição moderna (CCSL 9A) tem 59 e sermões: citação curta.')
for c in C.CAPS:
    if c not in por:
        C.pista(c, 'lat', 'Cromácio: a PL 20 só tem Mt 3 e 5–6; os demais tractatus (CCSL 9A, edição moderna) não estão no cache.')

# Agostinho, De sermone Domini in monte
L, url = T.cc(7307)
l2 = next(i for i, l in enumerate(L) if 'LIBER SECUNDUS. In posteriorem' in l)
l7 = next(i for i in range(l2, len(L)) if 'hoc loco subjecit: Nolite judicare' in L[i] or 'Nolite judicare, ne judicetur de vobis' in L[i])
while l7 > l2 and not re.match(r'^\s+(CAPUT|\d+\.)', L[l7]) and L[l7].strip():
    l7 -= 1
por = {5: [(C.cortar(L, 0, l2), 'livro I (Mt 5)')], 6: [(C.cortar(L, l2, l7), 'livro II, primeira parte (Mt 6)')], 7: [(C.cortar(L, l7, len(L)), 'livro II, fim (Mt 7)')]}
T.gravar('agostinho-de-sermone-domini-in-monte', 'Santo Agostinho (354–430)', 'De sermone Domini in monte, libri II', por, 'PL 34', url, CORTE)

# Agostinho, Quaestiones: cada uma traz o capítulo entre colchetes
for idno, slug, obra in ((7324, 'agostinho-quaestiones-evangeliorum', 'Quaestiones evangeliorum, liber I (sobre Mateus)'),
                         (7325, 'agostinho-quaestiones-xvii-in-matthaeum', 'Quaestiones XVII in Matthaeum')):
    L, url = T.cc(idno)
    fim = next((i for i, l in enumerate(L) if 'LIBER SECUNDUS. Quaestiones in Evangelium secundum Lucam' in l), len(L))
    R = re.compile(r'^\s+(?:QUAEST\. )?([IVXL]+)\. ?\[ ?(?:MATTH|Ib|Matth)\.?,? (?:c(?:ap)?\. )?([IVXL]+)')
    ms = [(i, R.match(L[i])) for i in range(fim) if R.match(L[i])]
    por = collections.defaultdict(list)
    for k, (i, m) in enumerate(ms):
        por[C.romano(m.group(2))].append((C.cortar(L, i, ms[k + 1][0] if k + 1 < len(ms) else fim), f'quaestio {m.group(1)}'))
    print(obra, len(ms))
    T.gravar(slug, 'Santo Agostinho (354–430)', obra, por, 'PL 35', url, CORTE, passagens=True)

# Hilário: os capita são do autor; capítulo de Mateus por trigramas da Vulgata e notas «(Matth. N, …)»
L, url = T.cc(6863)


def notas(tr):
    c = collections.Counter()
    for m in re.finditer(r'\(Matth\. ([IVXL]+), \d', tr):
        c[C.romano(m.group(1))] += 2
    return c


a = next(i for i, l in enumerate(L) if 'CAPUT PRIMUM.' in l)
r = T.segmentar(L, a, len(L), 8, C.CAPS, extra=notas)
ks = sorted(r, key=lambda c: r[c])
T.gravar('hilario-commentarius-in-matthaeum', 'Santo Hilário de Poitiers (c. 310–367)', 'Commentarius in Matthaeum', T.fatiar(L, [(r[c], c) for c in ks], cobre='o trecho do capítulo (fronteiras aproximadas)'),
         'PL 9', url, CORTE + ' Os «CAPUT» são a divisão do autor, não a de Mateus: o corte é por citações e notas, fronteiras aproximadas (±1 parágrafo).')
T.extras()
