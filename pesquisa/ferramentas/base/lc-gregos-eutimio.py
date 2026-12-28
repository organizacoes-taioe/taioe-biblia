"""Eutímio Zigabeno sobre Lucas, ed. Matthaei (Leipzig 1792, t. 2; archive.org, OCR em cache/mateus/). O grego saiu ilegível no OCR:
grava-se a versão latina (Hentenius) das páginas latinas. Capítulo por página (títulos correntes e citações da Vulgata).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/lc-gregos-eutimio.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _lucas_comum as C
G = importlib.import_module('lc-gregos-comum')

L = C.ler(os.path.join(C.RAIZ, 'cache', 'mateus', 'commentariusinqu02euth.txt')).split('\n')
# primeira linha do primeiro título corrente «CAPVT n» de cada capítulo de Lucas (lidos à mão no OCR)
INI = [12500, 16532, 18742, 20087, 21117, 21844, 22916, 23845, 25234, 26549, 28230, 29726, 31380, 32631, 33749, 35306, 36691, 37581, 38365, 39742, 40400, 40809, 42626, 43136]
fim = 44500


def latim(a, b):
    linhas = []
    for l in L[a:b]:
        s = l.strip()
        pal = re.findall(r'[A-Za-zſ]+', s)
        if len(pal) < 3 and not s.endswith(('.', '-')):
            continue
        if len(re.findall(r'[^A-Za-zſ ,.;:\'\-?!()0-9]', s)) > 2 or sum(len(p) <= 2 for p in pal) > len(pal) * 0.5:
            continue
        lat = sum(bool(re.search(r'(us|um|is|it|at|ur|unt|nt|em|am|ae|est|et|in|non|ad|que|quod|tur)$', p)) for p in pal)
        if lat * 4 >= len(pal):
            linhas.append(s)
    return '\n'.join(linhas)


por = {}
for c in range(1, 25):
    prox = INI[c] if c < 24 else fim
    # a primeira página do capítulo seguinte entra também (o fim do capítulo costuma estar nela)
    alem = next((i for i in range(prox + 1, fim) if re.match(r'^.{0,8}CAPV[TV]', L[i])), fim) if c < 24 else fim
    por[c] = [latim(INI[c - 1], alem)]
for c, ps in sorted(por.items()):
    C.gravar(c, 'eutimio-in-lucam', 'Eutímio Zigabeno, Commentarius in Lucam (versão latina)',
             G.campos('Eutímio Zigabeno (séc. XII); versão latina de J. Henten (séc. XVI)', 'Commentarius in quatuor Evangelia, t. II', f'Lc {c}',
                      'ed. C. F. Matthaei, Leipzig, 1792 (grego em PG 129)', 'https://archive.org/details/commentariusinqu02euth', 'as páginas latinas do capítulo', 'lat'),
             '\n\n'.join(ps),
             'OCR não revisto, com ſ lido como f e restos de notas. O original grego saiu ilegível no OCR: conferir em PG 129. Corte pelos títulos correntes; a primeira página do capítulo seguinte vem junto.')
C.finalizar()
G.registrar('lc-gregos-eutimio.py', 'Eutímio Zigabeno, in Lucam (latim de Henten)', list(por), len(por), 'só a versão latina (grego ilegível no OCR); corte por página (títulos correntes), aproximado')
print({c: sum(map(len, p)) for c, p in sorted(por.items())})
