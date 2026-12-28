"""Ruperto de Deutz, De Trinitate et operibus eius, «In Ezechielem prophetam» (Corpus Corporum 10873, PL 167).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ez-lat-ruperto.py [ver]"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ez-lat-comum')
C = T.C
L = C.cc_linhas(10873)
a = next(i for i, l in enumerate(L) if l.strip() == 'IN EZECHIELEM PROPHETAM COMMENTARIORUM')
b = next(i for i in range(a + 50, len(L)) if re.search(r'IN DANIEL', L[i]) or re.search(r'CAPUT PRIMUM\. 581 De visionibus Daniel', L[i]))
ini = [i for i in range(a, b) if re.match(r'^ +CAPUT |^ +\d* ?IN EZECHIELEM LIBER', L[i])]
ini = [i for i in ini if 'CAPUT' in L[i]]
if 'ver' in sys.argv:
    for n, i in enumerate(ini):
        t = ' '.join(C.cortar(L, i, ini[n + 1] if n + 1 < len(ini) else b).split())
        d = C.cap_vg(t, palavras=None)
        print(n + 1, L[i].strip()[:90], sorted(d.items(), key=lambda x: -x[1])[:4])
    raise SystemExit
# à mão: os capítulos sem citação dominante (pelo título); os demais, pelo dominante da Vulgata
FIXOS = {1: 1, 2: 1, 7: 1, 17: 2, 23: 4, 29: 8, 33: 10, 35: 11, 36: 40, 53: 43, 54: 40, 55: 41}
por = {}
for n, i in enumerate(ini):
    t = C.cortar(L, i, ini[n + 1] if n + 1 < len(ini) else b)
    d = C.cap_vg(t, palavras=None)
    c = FIXOS.get(n + 1) or max(d, key=d.get)
    por.setdefault(c, []).append((t, 'as perícopes do capítulo que Ruperto escolhe (não é comentário corrido)'))
for c in range(1, 49):
    if c not in por:
        C.ausente(c, 'lat', 'Ruperto, De Trinitate, In Ezechielem: não trata do capítulo (salvo citação solta).')
T.gravar('ruperto-de-trinitate', 'Ruperto de Deutz (c. 1075–1129)', 'De Trinitate et operibus eius, In Ezechielem prophetam', por,
         'PL 167 (ver as marcas de coluna)', 'https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrEtO',
         'Capítulos de Ruperto distribuídos pelo capítulo de Ezequiel que mais citam (alguns à mão, pelo título).', bordas=False)
T.extras()
