"""Orígenes sobre Lucas: as 39 homilias (latim de São Jerônimo, Corpus Corporum 7192), com os fragmentos gregos de cada uma (khazarzar),
os Scholia in Lucam (PG 17) e os fragmentos avulsos. Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lc-gregos-origenes.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _lucas_comum as C
G = importlib.import_module('lc-gregos-comum')
AU = 'Orígenes (c. 185–c. 253)'
PASTA = 'Origenes_PG 11-17'
# homilia -> capítulos de Lucas (pelo título de cada uma)
CAPS = {n: [1] for n in range(1, 11)}
CAPS.update({11: [1, 2], **{n: [2] for n in range(12, 21)}, **{n: [3] for n in range(21, 29)}, **{n: [4] for n in range(29, 34)},
             34: [10], 35: [12], 36: [17], 37: [19], 38: [19], 39: [20]})

L = C.cc_linhas(7192)
hs = [i for i, l in enumerate(L) if re.match(r'\s*(?:\d{3}-\d{3}\s+)?HOMILIA [IVXL]+\.', l)]
assert len(hs) == 39, len(hs)
lat = {n: C.cortar(L, a, hs[n] if n < 39 else len(L)) for n, a in enumerate(hs, 1)}
t = '\n'.join(G.do_cache('esdras/orig-Homiliae-in-Lucam.pdf.txt')[1:])
ms = []
ant = 1
for m in re.finditer(r'(?<![\d.])(\d{1,2})\.(\d{1,3})(?![\d.])', t):
    n = int(m.group(1))
    if ant <= n <= ant + 3 and n <= 39:
        ms.append((m.start(), n))
        ant = n
gr = {}
for i, (p, n) in enumerate(ms):
    gr[n] = gr.get(n, '') + ('\n' if n in gr else '') + t[p:ms[i + 1][0] if i + 1 < len(ms) else len(t)].strip()
por, porg = {}, {}
for n in range(1, 40):
    for c in CAPS[n]:
        por.setdefault(c, []).append(n)
for c, hs_ in sorted(por.items()):
    corpo = '\n\n'.join(f'## Homilia {n}\n\n{lat[n]}' for n in hs_)
    C.gravar(c, 'origenes-homiliae-in-lucam', 'Orígenes, Homiliae in Lucam (latim de São Jerônimo)',
             G.campos(AU + '; tradução latina de São Jerônimo', 'Homiliae XXXIX in Lucam', f'Lc {c} (homilias {G.faixa(hs_)})', C.edicao_pl(26, corpo), C.cc_url(7192), 'as homilias do capítulo, inteiras', 'lat'), corpo)
    g = [f'## Homilia {n}\n\n{gr[n]}' for n in hs_ if n in gr]
    if g:
        porg[c] = 1
        C.gravar(c, 'origenes-homiliae-in-lucam-grego', 'Orígenes, Homiliae in Lucam: fragmentos gregos',
                 G.campos(AU, 'Homiliae in Lucam (restos gregos)', f'Lc {c}', 'texto digitado do khazarzar (cf. GCS 49, Rauer)', G.kh(PASTA, 'Homiliae in Lucam.pdf'), 'os fragmentos das homilias do capítulo'),
                 '\n\n'.join(g), 'Numeração homilia.fragmento. Edição moderna: citação curta.')
G.registrar('lc-gregos-origenes.py (homilias)', 'Orígenes, 39 homilias (latim) e fragmentos gregos', list(por), len(por) + len(porg), f'grego em {len(porg)} capítulos')

# Scholia (PG 17), pelos cabeçalhos ΚΕΦ.
t = '\n'.join(G.limpar(C.ler(os.path.join(C.CACHE, 'kh', 'orig-Scholia-in-Lucam.pdf.txt'))))
GN = {'Α': 1, 'Β': 2, 'Γ': 3, 'Δ': 4, 'Ε': 5, 'Ϛ': 6, 'S': 6, 'Ζ': 7, 'Η': 8, 'Θ': 9, 'Ι': 10, 'Κ': 20}
por, ant, ini = {}, 0, []
for m in re.finditer(r'ΚΕΦ\.\s*([^.]{1,5})\.', t):
    g = m.group(1).rstrip('ʹ΄\'')
    n = 16 if g.strip() == 'Ι' and g != 'Ι' else sum(GN.get(x, 0) for x in g)   # «Ι ʹ»: o stigma perdido
    if 0 < n <= 24:
        ini.append((m.start(), n))
for i, (p, n) in enumerate(ini):
    por.setdefault(n, []).append(t[0 if i == 0 else p:ini[i + 1][0] if i + 1 < len(ini) else len(t)].strip())
prob = []
for c, l in sorted(por.items()):
    corpo = '\n\n'.join(l)
    d = G.dominante(c, corpo)
    if d not in (True, None):
        prob.append(f'{c}: mede mais {d[0]} ({d[1]}×{d[2]})')
    C.gravar(c, 'origenes-scholia-in-lucam', 'Orígenes (atrib.), Scholia in Lucam',
             G.campos(AU + ' (atribuição discutida)', 'Scholia in Lucam', f'Lc {c}', 'PG 17, 311 ss.', G.kh(PASTA, 'Scholia in Lucam.pdf'), 'os escólios do capítulo'), corpo, 'Corte pelos cabeçalhos ΚΕΦ.')
G.registrar('lc-gregos-origenes.py (scholia)', 'Orígenes, Scholia in Lucam', list(por), len(por), '; '.join(prob))
C.finalizar()
print(len(gr), sorted(porg), sorted(por), prob)
