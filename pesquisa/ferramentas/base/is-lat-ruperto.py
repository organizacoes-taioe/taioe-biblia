"""Ruperto de Deutz, De Trinitate et operibus eius, «In Isaiam prophetam» (dois livros, por perícopes; Corpus Corporum 10873, PL 167).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/is-lat-ruperto.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('is-lat-comum')
C = T.C
L = C.cc_linhas(10873)
a = next(i for i, l in enumerate(L) if l.strip() == 'IN ISAIAM PROPHETAM COMMENTARIORUM')
b = next(i for i in range(a, len(L)) if L[i].strip() == 'IN JEREMIAM PROPHETAM COMMENTARIORUM')
ini = [i for i in range(a, b) if re.match(r'^ +CAPUT ', L[i])]
# capítulos de Isaías de cada um dos 67 capítulos de Ruperto (pela citação e pelo conteúdo)
CAPS = ('1 1 1 1 1 1 1 1 2 2 2,3 3 3 4 4 5 5 5 5 5 5 5 5 5 5 5 5 6 6 6 6,7 7,8 7 8 8 8 9 9 9 9 10 11 11 11 11 11 12 21 51 51 51 52 52 52 '
        '52,53 54,55,56 57 60 60 61 61 61 62 62 63 63,65 66').split()
assert len(CAPS) == len(ini), len(ini)
por = {}
for n, i in enumerate(ini):
    t = C.cortar(L, i, ini[n + 1] if n + 1 < len(ini) else b)
    for c in CAPS[n].split(','):
        por.setdefault(int(c), []).append((t, 'as perícopes do capítulo que Ruperto escolhe (não é comentário corrido)'))
for c in range(1, 67):
    if c not in por:
        C.ausente(c, 'lat', 'Ruperto, De Trinitate, In Isaiam: não trata do capítulo (salvo citação solta).')
T.gravar('ruperto-de-trinitate', 'Ruperto de Deutz (c. 1075–1129)', 'De Trinitate et operibus eius, In Isaiam prophetam, livros I–II', por,
         'PL 167 (ver as marcas de coluna)', 'https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrEtO',
         'Capítulos de Ruperto distribuídos à mão pela passagem citada; um capítulo dele que junta dois de Isaías vai nos dois.')
T.extras()
