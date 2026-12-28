"""São Gregório Magno, Homiliae in Hiezechielem prophetam (Corpus Corporum 21412, PL 76): livro I (12 homilias, Ez 1,1–4,3) e II (10, Ez 40), por homilia.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ez-lat-gregorio.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ez-lat-comum')
C = T.C
L = C.cc_linhas(21412)
ini = [i for i, l in enumerate(L) if re.match(r'^\s+HOMILIA (PRIMA|[IVX]+)\b', l)]
assert len(ini) == 22, len(ini)
CAPS = [(1,)] * 8 + [(2,), (3,), (3,), (3, 4)] + [(40,)] * 10  # pelo argumento de cada homilia
por = {}
for n, i in enumerate(ini):
    liv, h = (1, n + 1) if n < 12 else (2, n - 11)
    b = ini[n + 1] if n + 1 < len(ini) else len(L)
    for c in CAPS[n]:
        por.setdefault(c, []).append((f'===== Livro {"I" * liv}, homilia {h} =====\n\n' + C.cortar(L, i, b), f'livro {"I" * liv}, hom. {h}'))
for c in range(1, 49):
    if c not in por:
        C.ausente(c, 'lat', 'São Gregório Magno, Homiliae in Hiezechielem: só tratam de Ez 1,1–4,3 e do 40.')
T.gravar('gregorio-magno-homiliae-in-hiezechielem', 'São Gregório Magno (c. 540–604)', 'Homiliae in Hiezechielem prophetam, libri II', por,
         'PL 76', C.cc_url(21412), 'Cortado por homilia; a homilia I,12 vai no 3 e no 4.', bordas=False)
T.extras()
