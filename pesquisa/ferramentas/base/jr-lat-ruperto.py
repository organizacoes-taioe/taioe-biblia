"""Ruperto de Deutz, De Trinitate et operibus eius, «In Jeremiam prophetam», caps. 1–11 (Corpus Corporum 10873, PL 167; do cap. 12 em diante são Lamentações).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/jr-lat-ruperto.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('jr-lat-comum')
C = T.C
L = C.cc_linhas(10873)
a = next(i for i, l in enumerate(L) if l.strip() == 'IN JEREMIAM PROPHETAM COMMENTARIORUM')
ini = [i for i in range(a, a + 1200) if re.match(r'^ +CAPUT ', L[i])][:12]
assert re.match(r'^ +CAPUT XII\.', L[ini[11]])
CAPS = ((1,), (1,), (1,), (1,), (1,), (2, 3), (7,), (11,), (14, 17), (18,), (21, 22, 23))  # à mão, pela citação
por = {}
for n, caps in enumerate(CAPS):
    t = C.cortar(L, ini[n], ini[n + 1])
    for c in caps:
        por.setdefault(c, []).append((t, 'as perícopes do capítulo que Ruperto escolhe (não é comentário corrido)'))
for c in range(1, 53):
    if c not in por:
        C.ausente(c, 'lat', 'Ruperto, De Trinitate, In Jeremiam: não trata do capítulo (salvo citação solta).')
T.gravar('ruperto-de-trinitate', 'Ruperto de Deutz (c. 1075–1129)', 'De Trinitate et operibus eius, In Jeremiam prophetam', por,
         'PL 167 (ver as marcas de coluna)', 'https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrEtO',
         'Capítulos de Ruperto distribuídos à mão pela passagem citada; um capítulo dele que junta vários de Jeremias vai em todos. Os caps. 1–3 são de introdução.', bordas=False)
T.extras()
