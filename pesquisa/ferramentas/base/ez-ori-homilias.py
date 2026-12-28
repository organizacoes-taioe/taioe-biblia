"""Orígenes, XIV homilias sobre Ezequiel no latim de São Jerônimo (Corpus Corporum 7182, no cache) e os fragmentos gregos delas
(GCS 8, texto do khazarzar no cache). Cada homilia inteira nos capítulos que o lema abre (conferido por C.cap_vg).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ez-ori-homilias.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ezequiel_comum as C
G = importlib.import_module('ez-gregos-comum')

L = C.cc_linhas(7182)
s = next(i for i, l in enumerate(L) if 'INCIPIUNT HOMILIAE XIV IN EZECHIELEM' in l)
T = [i for i, l in enumerate(L) if i > s and re.match(r'\s*HOMILIA ', l)]
assert len(T) == 14
CAPS = {1: [1], 2: [13], 3: [13, 14], 4: [14], 5: [14, 15], 6: [16], 7: [16], 8: [16], 9: [16], 10: [16], 11: [17], 12: [17], 13: [28], 14: [44]}
por, prob = {}, []
for k, a in enumerate(T):
    h = C.cortar(L, a, T[k + 1] if k + 1 < len(T) else len(L))
    p = C.cap_vg(h, palavras=None)
    if max(p, key=p.get) not in CAPS[k + 1]:
        prob.append(f'hom. {k+1} mede {max(p, key=p.get)}')
    for c in CAPS[k + 1]:
        por.setdefault(c, []).append((k + 1, h))
for c, hs in por.items():
    nums = ', '.join(str(n) for n, _ in hs)
    corpo = '\n\n'.join(f'[Homilia {n}]\n\n{h}' for n, h in hs)
    C.gravar(c, 'origenes-homiliae-in-ezechielem', 'Orígenes, Homiliae in Ezechielem (tradução de São Jerônimo)',
             G.campos('Orígenes (c. 185–c. 253); tradução latina de São Jerônimo', 'Homiliae XIV in Ezechielem', f'Ez {c} (homilia {nums})',
                      C.edicao_pl(25, corpo), C.cc_url(7182), f'homilia(s) {nums} inteira(s)', 'la (do grego)'), corpo,
             'As homilias só existem inteiras em latim; os fragmentos gregos vão em arquivo à parte. Notas e marcas de coluna do Corpus Corporum ficam no texto.')

# fragmentos gregos: cortados pelos números de página da GCS que abrem cada bloco
t = ' '.join(G.do_cache('esdras/orig-Homiliae-in-Ezechielem.pdf.txt'))
t = t[t.index('319 '):]
cortes = [('319 ', 1), ('354.30 ', 14), ('378 «', 13), ('390 «', 16), ('426 ', 17), ('450 ', 44)]
pos = [(t.index(a), c) for a, c in cortes]
for k, (a, c) in enumerate(pos):
    seg = t[a:pos[k + 1][0] if k + 1 < len(pos) else len(t)].strip()
    C.gravar(c, 'origenes-homiliae-in-ezechielem-fragmenta-graeca', 'Orígenes, Homiliae in Ezechielem (fragmentos gregos)',
             G.campos('Orígenes (c. 185–c. 253)', 'Homiliae in Ezechielem, fragmentos gregos de catenas', f'Ez {c}', 'GCS 8 (Baehrens, 1925), pp. 319–452, pelo texto do khazarzar',
                      G.fonte('Origenes_PG 11-17', 'Homiliae in Ezechielem.pdf'), 'os fragmentos sobre o capítulo'), seg,
             'O número solto no texto é a página da GCS. Edição moderna: citação curta. Cortado à mão pelos lemas.')
C.finalizar()
G.registrar('ez-ori-homilias.py', 'Orígenes, 14 homilias (latim de Jerônimo) e fragmentos gregos', list(por) + [44], len(por) + len(pos), '; '.join(prob))
print(sorted(por), prob)
