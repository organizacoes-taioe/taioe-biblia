"""Eutímio Zigabeno sobre João, ed. Matthaei (Leipzig 1792, t. 2; archive.org, OCR em cache/mateus/). O grego saiu ilegível no OCR:
grava-se a versão latina (Hentenius) das páginas latinas. Capítulo por página (títulos correntes e citações da Vulgata).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/joao-gregos-eutimio.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _joao_comum as C
G = importlib.import_module('joao-gregos-comum')

L = C.ler(os.path.join(C.RAIZ, 'cache', 'mateus', 'commentariusinqu02euth.txt')).split('\n')
# primeira linha do primeiro título corrente «CAPVT n» de cada capítulo (lidos à mão no OCR)
INI = [44900, 49404, 50133, 52735, 55312, 58031, 60677, 62600, 65599, 67187, 69027, 70697, 72869, 74873, 76341, 77630, 79470, 81272, 82146, 83706, 85100]
fim = 86600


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
for c in range(1, 22):
    prox = INI[c] if c < 21 else fim
    # a primeira página do capítulo seguinte entra também (o fim do capítulo costuma estar nela)
    alem = next((i for i in range(prox + 1, fim) if re.match(r'^.{0,8}CAPV[TV]', L[i])), fim) if c < 21 else fim
    por[c] = [latim(INI[c - 1], alem)]
for c, ps in sorted(por.items()):
    C.gravar(c, 'eutimio-in-joannem', 'Eutímio Zigabeno, Commentarius in Joannem (versão latina)',
             G.campos('Eutímio Zigabeno (séc. XII); versão latina de J. Henten (séc. XVI)', 'Commentarius in quatuor Evangelia, t. II', f'Jo {c}',
                      'ed. C. F. Matthaei, Leipzig, 1792 (grego em PG 129)', 'https://archive.org/details/commentariusinqu02euth', 'as páginas latinas do capítulo', 'lat'),
             '\n\n'.join(ps),
             'OCR não revisto, com ſ lido como f e restos de notas. O original grego saiu ilegível no OCR: conferir em PG 129. Corte pelos títulos correntes; a primeira página do capítulo seguinte vem junto.')
C.finalizar()
G.registrar('joao-gregos-eutimio.py', 'Eutímio Zigabeno, in Joannem (latim de Henten)', list(por), len(por), 'só a versão latina (grego ilegível no OCR); corte por página (títulos correntes), aproximado')
print({c: sum(map(len, p)) for c, p in sorted(por.items())})
