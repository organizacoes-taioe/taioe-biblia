"""J. Knabenbauer SJ, Commentarius in Isaiam prophetam (Cursus Scripturae Sacrae, Paris 1887, 2 tomos; OCR do archive.org).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/is-lat-knabenbauer.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('is-lat-comum')
C = T.C
# título corrente: «40 Is. 1, 10-14»
TIT = re.compile(r'^\W{0,3}(?:\d{1,4}\W{1,5})?I[sS]\.? *(\d{1,2}), *\d')
por = {}
for n, (ini, fim, caps) in enumerate((('INICIO', 31285, range(1, 38)), ('INICIO', 26105, range(38, 67))), 1):
    nome = f'knab_{n}_djvu.txt'
    C.baixar(f'https://archive.org/download/knabenbauer-commentarius-in-isaiam-prophetam-{n}/Knabenbauer%20Commentarius%20in%20Isaiam%20prophetam%20{n}_djvu.txt', nome, minimo=1000000)
    L = T.linhas(nome)
    # começa no 1.º título corrente do 1.º capítulo do tomo (um pouco antes)
    A = next(i for i, l in enumerate(L) if (m := TIT.match(l)) and int(m.group(1)) == caps[0]) - 120
    r = T.segmentar(L, A, fim, 30, list(caps), titulo=TIT, bonus=30)
    print('sem', sorted(set(caps) - set(r)))
    ks = sorted(r)
    for k, c in enumerate(ks):
        a, b = r[c], r[ks[k + 1]] if k + 1 < len(ks) else fim
        a2, b2 = max(A, a - 60), min(fim, b + 30)
        por[c] = [(f'[linhas {a2 + 1}–{b2} de {nome}, t. {n}; fronteiras aproximadas]\n' + '\n'.join(L[a2:b2]), f'o capítulo (t. {n}; fronteiras aproximadas, com folga)')]
        d = T.medir('\n'.join(L[a:b]), c)
        if d[0] != c or d[1] < 6:
            print(c, a, b - a, d, '!!', end='; ')
T.gravar('knabenbauer-commentarius-in-isaiam', 'Joseph Knabenbauer SJ (1839–1911)', 'Commentarius in Isaiam prophetam', por,
         'Cursus Scripturae Sacrae, Paris, Lethielleux, 1887, t. 1 (caps. 1–37) e t. 2 (38–66)',
         'https://archive.org/details/knabenbauer-commentarius-in-isaiam-prophetam-1 e …-2',
         'OCR sem correção (hebraico e grego ilegíveis). Corte pelos títulos correntes «Is. N, v» e pelos trigramas da Vulgata, com folga.')
