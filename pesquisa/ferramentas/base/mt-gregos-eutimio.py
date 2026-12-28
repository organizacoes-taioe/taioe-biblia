"""Eutímio Zigabeno sobre Mateus, ed. Matthaei (Leipzig 1792, t. 1; archive.org, OCR em cache/mateus/). O grego saiu ilegível no OCR:
grava-se a versão latina (Hentenius) das páginas latinas. Capítulo por página (títulos correntes e citações da Vulgata).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mt-gregos-eutimio.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _mateus_comum as C
G = importlib.import_module('mt-gregos-comum')

L = C.ler(os.path.join(C.CACHE, 'commentariusinqu01euth.txt')).split('\n')
CAB = re.compile(r'^.{0,8}CAPV[TV]\W*(.{1,10}?)\W*VERS')
fim = next((i for i in range(73626, len(L)) if re.search(r'INDEX|VARIAE|ANIMADVERS', L[i])), 75000)
heads = [i for i in range(13000, fim) if CAB.search(L[i])]
lim = [13000] + heads + [fim]
pags = []
for n in range(len(lim) - 1):
    a, b = lim[n], lim[n + 1]
    linhas = []
    for l in L[a:b]:
        s = l.strip()
        pal = re.findall(r'[A-Za-zſ]+', s)
        if len(pal) < 3 and not s.endswith(('.', '-')):
            continue
        # linha latina: poucas marcas de grego mal lido
        if len(re.findall(r'[^A-Za-zſ ,.;:\'\-?!()0-9]', s)) > 2 or sum(len(p) <= 2 for p in pal) > len(pal) * 0.5:
            continue
        lat = sum(bool(re.search(r'(us|um|is|it|at|ur|unt|nt|em|am|ae|est|et|in|non|ad|que|quod|tur)$', p)) for p in pal)
        if lat * 4 >= len(pal):
            linhas.append(s)
    pags.append('\n'.join(linhas))

# capítulo de cada página: nunca recua, avança no máximo 1; pontos = frases da Vulgata + o número romano do título
S = []
for n, p in enumerate(pags):
    v = C.cap_vg(p, n=3, palavras=None) if p else {}
    s = [min(v.get(c, 0), 8) for c in range(1, 29)]
    if n:
        m = CAB.search(L[lim[n]])
        r = re.sub(r'[^IVX]', '', m.group(1).upper().replace('L', 'I').replace('Y', 'V'))
        if r and re.fullmatch(r'X{0,2}(IX|IV|V?I{0,3})', r):
            s[C.romano(r) - 1] += 6
    S.append(s)
NEG = -10 ** 9
dp = [[NEG] * 28 for _ in S]
bp = [[0] * 28 for _ in S]
dp[0][0] = S[0][0]
for i in range(1, len(S)):
    for c in range(28):
        k = max((c, c - 1) if c else (c,), key=lambda x: dp[i - 1][x])
        dp[i][c] = dp[i - 1][k] + S[i][c]
        bp[i][c] = k
c = 27
cad = [0] * len(S)
for i in range(len(S) - 1, -1, -1):
    cad[i] = c
    c = bp[i][c]
por = {}
for p, c in zip(pags, cad):
    if p:
        por.setdefault(c + 1, []).append(p)
for c, ps in sorted(por.items()):
    C.gravar(c, 'eutimio-in-matthaeum', 'Eutímio Zigabeno, Commentarius in Matthaeum (versão latina)',
             G.campos('Eutímio Zigabeno (séc. XII); versão latina de J. Henten (séc. XVI)', 'Commentarius in quatuor Evangelia, t. I', f'Mt {c}',
                      'ed. C. F. Matthaei, Leipzig, 1792 (grego em PG 129)', 'https://archive.org/details/commentariusinqu01euth', 'as páginas latinas do capítulo', 'lat'),
             '\n\n'.join(ps),
             'OCR não revisto, com ſ lido como f e restos de notas. O original grego saiu ilegível no OCR: conferir em PG 129. Corte por página, aproximado.')
C.finalizar()
G.registrar('mt-gregos-eutimio.py', 'Eutímio Zigabeno, in Matthaeum (latim de Henten)', list(por), len(por), 'só a versão latina (grego ilegível no OCR); corte por página, aproximado')
print(len(pags), {c: sum(map(len, p)) for c, p in sorted(por.items())})
