"""Textos curtos do Corpus Corporum (cache): Gerhoh (11481, Is 12; 11479, Is 38), Ricardo de São Vítor (11529, Is 7), Patério (8106, seção de
Isaías), Isidoro (De fide catholica 8206; Prooemia 8215; Allegoriae 8202; De ortu et obitu 8209).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/is-lat-curtos.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('is-lat-comum')
C = T.C

for slug, idno, autor, obra, cap, ed, cobre in (
        ('gerhoh-canticum-isaiae', 11481, 'Gerhoh de Reichersberg (1093–1169)', 'Expositio in canticum Isaiae', 12, 'PL 194', 'o cântico (Is 12)'),
        ('gerhoh-canticum-ezechiae', 11479, 'Gerhoh de Reichersberg (1093–1169)', 'Expositio in canticum Ezechiae', 38, 'PL 194', 'o cântico de Ezequias (Is 38,10-20)'),
        ('ricardo-de-emmanuele', 11529, 'Ricardo de São Vítor († 1173)', 'De Emmanuele libri II', 7, 'PL 196', 'Is 7,14 (tratado polêmico inteiro)')):
    T.gravar(slug, autor, obra, {cap: [('\n'.join(C.cc_linhas(idno)), cobre)]}, ed, C.cc_url(idno), 'Texto inteiro da obra.')


def notas_de(L, a, b):
    """{n: texto} das notas de rodapé definidas no intervalo."""
    d = {}
    for l in L[a:b]:
        m = re.match(r'^\s+(\d+): \((.*)', l)
        if m:
            d.setdefault(m.group(1), m.group(2))
    return d


REF = re.compile(r'\b(?:Isai|Isa|Is|Esai)\.\s+([IVXL]+)\s*,')

# Patério
L = C.cc_linhas(8106)
a = next(i for i, l in enumerate(L) if 'De Testimoniis in Isaiam prophetam' in l)
b = next(i for i in range(a, len(L)) if 'De Testimoniis in Jeremiam' in L[i])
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
    if p and p.get(ult, 0) == 0 and max(p.values()) >= 10:  # nota errada (ex.: LXII por LXIII)
        ult = max(p, key=p.get)
    por.setdefault(ult, []).append(seg)
print('patério sem nota', semref, 'de', len(ini), sorted(por))
T.gravar('paterio-de-testimoniis', 'Patério (séc. VI–VII)', 'Liber de expositione Veteris ac Novi Testamenti, De testimoniis in Isaiam prophetam',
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
L = C.cc_linhas(8215)
a = next(i for i, l in enumerate(L) if l.strip() == 'De Isaia.')
b = next((i for i in range(a + 1, len(L)) if re.match(r'\s+De Jeremia', L[i])), a + 20)
T.gravar('isidoro-prooemia', 'Santo Isidoro de Sevilha (c. 560–636)', 'In libros Veteris ac Novi Testamenti prooemia, De Isaia',
         {1: [(C.cortar(L, a, b), 'prólogo ao livro inteiro')]}, 'PL 83', C.cc_url(8215), bordas=False)
for slug, idno, obra, rx in (('isidoro-allegoriae', 8202, 'Allegoriae quaedam Scripturae Sacrae', r'\b107\. Isaias'),
                             ('isidoro-de-ortu', 8209, 'De ortu et obitu Patrum', r'^\s*(?:\d+\.\s+)?Isaias\b')):
    L = C.cc_linhas(idno)
    i = next((i for i, l in enumerate(L) if re.search(rx, l)), None)
    if i is None:
        C.ausente(1, 'lat', f'Isidoro, {obra}: entrada de Isaías não localizada (idno {idno}).')
        continue
    j = i + 1
    while j < len(L) and not re.match(r'^\s*(\d{2,3}\.\s+[A-Z]|CAPUT)', L[j]) and j < i + 40:
        j += 1
    T.gravar(slug, 'Santo Isidoro de Sevilha (c. 560–636)', obra, {1: [(C.cortar(L, i, j), 'a figura do profeta')]}, 'PL 83', C.cc_url(idno), bordas=False)
    print(C.cortar(L, i, j)[:1500])
T.extras()
