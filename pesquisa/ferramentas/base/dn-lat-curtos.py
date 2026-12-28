"""Textos curtos do Corpus Corporum (cache): Patério (8106, seção de Daniel), Isidoro (De fide catholica 8206; Prooemia 8215; Allegoriae 8202; De ortu et obitu 8209).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dn-lat-curtos.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('dn-lat-comum')
C = T.C


def notas_de(L, a, b):
    """{n: texto} das notas de rodapé definidas no intervalo."""
    d = {}
    for l in L[a:b]:
        m = re.match(r'^\s+(\d+): \((.*)', l)
        if m:
            d.setdefault(m.group(1), m.group(2))
    return d


REF = re.compile(r'\b(?:Daniel|Dan)\.?\s+([IVXL]+)\s*,')

# Patério
L = C.cc_linhas(8106)
a = next(i for i, l in enumerate(L) if 'De Testimoniis in Danielem prophetam' in l)
b = next(i for i in range(a, len(L)) if 'De Testimoniis in Oseam' in L[i])
ini = [i for i in range(a, b) if re.match(r'\s*CAP(\.|UT)\s+([IVXL]+|PRIMUM)', L[i])]
notas = notas_de(L, a, b + 100)
por, semref, ult = {}, 0, 1
for n, i in enumerate(ini):
    seg = C.cortar(L, i, ini[n + 1] if n + 1 < len(ini) else b)
    cab = seg[:400]
    refs = [notas[x] for x in re.findall(r'\[(\d{3,4})\]', cab) if x in notas]
    m = next((REF.search(r) for r in refs if REF.search(r)), None)
    if m:
        ult = C.romano(m.group(1))
    else:
        c = C.cap_vg(seg, palavras=30)
        semref += 1
        ult = c or ult
    p = T.pontos(seg)
    if p and p.get(ult, 0) == 0 and max(p.values()) >= 10:  # nota errada 
        ult = max(p, key=p.get)
    por.setdefault(ult, []).append(seg)
print('patério sem nota', semref, 'de', len(ini), sorted(por))
T.gravar('paterio-de-testimoniis', 'Patério (séc. VI–VII)', 'Liber de expositione Veteris ac Novi Testamenti, De testimoniis in Danielem prophetam',
         {c: [(t, 'as sentenças do capítulo que Patério comenta (excertos de São Gregório)') for t in v] for c, v in por.items()},
         'PL 79', C.cc_url(8106), 'Excertos de São Gregório Magno (as notas dão o lugar). Capítulo pela nota de rodapé de cada seção.', bordas=False)

# Isidoro, De fide catholica: trechos (itens numerados) que citam o capítulo, no máximo 8 por capítulo
L = C.cc_linhas(8206)
ini = [i for i, l in enumerate(L) if re.match(r'^\s+(\d+\.)(\s|$)', l) or re.match(r'^\s+CAPUT ', l)]
por, sobra = {}, {}
for n, i in enumerate(ini):
    j = ini[n + 1] if n + 1 < len(ini) else len(L)
    seg = C.cortar(L, i, j)
    notas = notas_de(L, i, j + 80)
    caps = {}
    for x in re.findall(r'\[(\d{1,4})\]', seg):
        m = REF.search(notas.get(x, ''))
        if m:
            caps[C.romano(m.group(1))] = caps.get(C.romano(m.group(1)), 0) + 1
    for c, k in caps.items():
        por.setdefault(c, []).append((k / (len(seg) + 600), i, seg))
esc = {}
for c, v in por.items():
    v.sort(reverse=True)
    esc[c] = [(s, 'trechos que citam o capítulo') for _, _, s in sorted(v[:8], key=lambda x: x[1])]
    if len(v) > 8:
        C.pista(c, 'lat', f'Isidoro, De fide catholica: mais {len(v) - 8} trechos citam o capítulo (Corpus Corporum 8206).')
T.gravar('isidoro-de-fide-passagens', 'Santo Isidoro de Sevilha (c. 560–636)', 'De fide catholica contra Iudaeos (passagens)', esc,
         'PL 83', C.cc_url(8206), 'Passagens (argumento contra os judeus): citam o versículo mais do que o comentam.', bordas=False)

# Isidoro: notícias sobre o profeta (vão no cap. 1)
for slug, idno, obra, rx, fim in (('isidoro-prooemia', 8215, 'In libros Veteris ac Novi Testamenti prooemia, De Daniele', r'^\s+De Daniele?\w*\.?\s*$', r'^\s+De [A-Z]'),
                                  ('isidoro-allegoriae', 8202, 'Allegoriae quaedam Scripturae Sacrae', r'^\s+Daniel\b', r'^\s*(\d+\.\s*$|(\d+\.\s+)?Os)'),
                                  ('isidoro-de-ortu', 8209, 'De ortu et obitu Patrum', r'^\s+Daniel (ex|de|qui|propheta|vir)', r'^\s*(CAPUT|[IVXL]+\.)')):
    L = C.cc_linhas(idno)
    i = next((i for i, l in enumerate(L) if re.search(rx, l)), None)
    if i is None:
        C.ausente(1, 'lat', f'Isidoro, {obra}: entrada de Daniel não localizada (idno {idno}).')
        continue
    j = i + 1
    while j < len(L) and not re.match(fim, L[j]) and j < i + 40:
        j += 1
    T.gravar(slug, 'Santo Isidoro de Sevilha (c. 560–636)', obra, {1: [(C.cortar(L, i, j), 'a figura do profeta')]}, 'PL 83', C.cc_url(idno), bordas=False)
    print(slug, C.cortar(L, i, j)[:300])
T.extras()
