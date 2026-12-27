"""Três textos que percorrem o Cântico, cortados por capítulo: Ambrósio, De Isaac vel anima (inteiro); Jerônimo, Adv. Iovinianum I, 30–31; Jerônimo, Ep. 22 (parágrafos).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ct-mod-inteiras.py

A divisão dos dois primeiros é por programação dinâmica (o capítulo não recua; pontos = citações e sequências da Vulgata): APROXIMADA.
"""
import collections, glob, importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _cantico_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'ct-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)


def linhas(i):
    return C.cc_limpo(C.ler(sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '*', '**', f'cc_{i}.txt'), recursive=True))[0])).split('\n')


def blocos(L):
    out, b, col, c0 = [], [], None, None
    for x in L + ['']:
        m = C.COL_RE.match(x.strip())
        if m:
            col = m.group(1)
        if x.strip() and not m:
            if not b:
                c0 = col
            b.append(x.strip())
        elif b and not x.strip():
            out.append((c0, ' '.join(b))); b = []
    return [(c, t) for c, t in out if not re.match(r'(_{5,}|\d+: \()', t)]


def pontos(t):
    s = [0] * 8
    for c, v, *_ in M.citacoes(t):
        s[c - 1] += 4
    for c, v, r in M.RFRASES:
        if r.search(t.lower()):
            s[c - 1] += 3
    for c, n in (C.cap_vg(t, palavras=None) or {}).items():
        s[c - 1] += n
    return s


def dp(S):
    n, N = len(S), 8
    V = [S[0][:]]; B = []
    for b in range(1, n):
        lin, bp, melhor, arg = [], [], -1, 0
        for c in range(N):
            if V[-1][c] > melhor:
                melhor, arg = V[-1][c], c
            lin.append(melhor + S[b][c]); bp.append(arg)
        V.append(lin); B.append(bp)
    c = max(range(N), key=lambda x: (V[-1][x], -x))
    cad = [c]
    for b in range(n - 2, -1, -1):
        c = B[b][c]; cad.append(c)
    return [x + 1 for x in cad[::-1]]


def gravar(arq, autor, obra, ed, idno, itens, cobre, nota):
    caps = sorted(itens)
    for c in caps:
        corpo = '\n\n'.join((f'[col. {k}]\n' if k else '') + t for k, t in itens[c])
        C.gravar(c, arq, f'{autor}: {obra} (Ct {c})', {'Autor': autor, 'Obra': obra, 'Passagem': f'Ct {c}', 'Edição': ed, 'Fonte': f'https://mlat.uzh.ch/browser?text={idno}',
                                                     'Cobre': cobre, 'Oriental': 'não', 'Língua': 'la'}, corpo, nota=nota)
    M.registrar(f'ct-mod-inteiras:{arq}', f'{autor}, {obra}', caps, f'{sum(map(len, itens.values()))} parágrafos; {cobre}')
    print(arq, {c: len(v) for c, v in sorted(itens.items())})


# De Isaac vel anima
P = blocos(linhas(6949))
it = collections.defaultdict(list)
for c, p in zip(dp([pontos(t) for _, t in P]), P):
    it[c].append(p)
gravar('ambrosio-de-isaac-vel-anima', 'Santo Ambrósio (c. 340–397)', 'De Isaac vel anima', 'PL 14', 6949, it, 'a obra INTEIRA, repartida pelos capítulos (divisão APROXIMADA)',
       'A obra é em boa parte um comentário à alma-esposa seguindo o Cântico; vai inteira, repartida por máquina (o capítulo não recua, embora Ambrósio volte atrás às vezes). O começo (Isaac e Rebeca) caiu no primeiro capítulo.')
# Adv. Iovinianum I, 30–31
L = linhas(7149)
a = next(i for i, x in enumerate(L) if i > 1900 and re.match(r'\s*30\.', x))
b = next(i for i, x in enumerate(L) if i > a and re.match(r'\s*32\.', x))
P = blocos(L[a:b])
it = collections.defaultdict(list)
for c, p in zip(dp([pontos(t) for _, t in P]), P):
    it[c].append(p)
gravar('jeronimo-adversus-iovinianum', 'São Jerônimo (c. 347–420)', 'Adversus Iovinianum I, 30–31', 'PL 23', 7149, it, 'I, 30–31 inteiros, repartidos pelos capítulos (divisão APROXIMADA)',
       'Jerônimo percorre o Cântico em favor da virgindade. Divisão por máquina; conferir as bordas.')
# Ep. 22
L = linhas(7132)
a = next(i for i, x in enumerate(L) if re.match(r'\s*EPISTOLA XXII\b', x) and 'EUSTOCH' in x)
b = next(i for i, x in enumerate(L) if i > a and re.match(r'\s*EPISTOLA XXIII\b', x))
it = collections.defaultdict(list)
for col, t in blocos(L[a:b]):
    s = pontos(t)
    for c in C.CAPS:
        if s[c - 1] >= 2:
            it[c].append((col, t[:3500] + (' […]' if len(t) > 3500 else '')))
gravar('jeronimo-epistola-22', 'São Jerônimo (c. 347–420)', 'Epistola 22 ad Eustochium', 'PL 22', 7132, it, 'os parágrafos da Ep. 22 que citam o capítulo', 'Parágrafos achados por máquina (citação, frase ou sequência da Vulgata).')
# De civitate Dei XVII, 20
for f in sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '*', '**', 'cc_*.txt'), recursive=True)):
    h = C.ler(f)[:900].split('\n')
    if len(h) > 4 and h[3].startswith('Augustinus') and h[4].startswith('De civitate'):
        t = C.cc_limpo(C.ler(f))
        i = t.find('Canticum canticorum')
        while i >= 0 and 'spiritualis' not in t[i:i + 400]:
            i = t.find('Canticum canticorum', i + 10)
        if i > 0:
            a = t.rfind('CAPUT', 0, i); b = t.find('CAPUT', i)
            C.gravar(1, 'agostinho-de-civitate-dei-17-20', 'Santo Agostinho: De civitate Dei XVII, 20 (os livros de Salomão)', {'Autor': 'Santo Agostinho (354–430)', 'Obra': 'De civitate Dei XVII, 20', 'Passagem': 'Ct (o livro)', 'Edição': 'PL 41',
                     'Fonte': 'https://mlat.uzh.ch/browser?text=' + re.search(r'cc_(\d+)', f).group(1), 'Cobre': 'o capítulo inteiro (os livros de Salomão; o parágrafo sobre o Cântico)', 'Oriental': 'não', 'Língua': 'la'}, t[a:b])
            M.registrar('ct-mod-inteiras:civ', 'Agostinho, De civitate Dei XVII, 20', [1], 'capítulo inteiro')
            print('civ ok', b - a)
        break
