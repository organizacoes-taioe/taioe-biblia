"""Cornélio a Lápide, Commentaria in duodecim prophetas minores (Vivès, t. XIII e XIV; OCR do archive.org).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dz-lat-lapide.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('dz-lat-comum')
C = T.C
T13, T14 = 'lapide_commentariainscr13lapi_djvu.txt', 'lapide_commentariainscr14lapi_djvu.txt'
# (livro, arquivo, começo, fim), pelas linhas «Argumentum in … prophetam»
LIVROS = [(0, T13, 40959, 70860), (1, T13, 70860, 79205), (2, T13, 79205, None), (3, T14, 215, 3364), (4, T14, 3364, 9145), (5, T14, 9145, 22843),
          (6, T14, 22843, 29667), (7, T14, 29667, 40855), (8, T14, 40855, 47742), (9, T14, 47742, 54863), (10, T14, 54863, 86485), (11, T14, 86485, None)]
UNI = dict(PRIM=1, SECUND=2, TERTI=3, QUART=4, QUINT=5, OUINT=5, SEXT=6, SEPTIM=7, OCTAV=8, NON=9, UNDECIM=11, DUODECIM=12)


def ordinal(l):
    ps = l.upper().split('CAPUT', 1)[1].split()
    n = 0
    for w in ps[:2]:
        if w.startswith('DECIM'):
            n += 10
        else:
            n += next((v for k, v in sorted(UNI.items(), key=lambda x: -len(x[0])) if w.startswith(k)), 0)
    return n


por, probs = {}, []
for i, nome, a, b in LIVROS:
    L = T.linhas(nome)
    if b is None:
        b = next((k for k in range(a + 3000, len(L)) if re.match(r'^\W*INDEX', L[k])), len(L))
    ini = [k for k in range(a, b) if re.match(r'^\W*(?:[nE] )?CAPUT [A-Z]', L[k])]
    vg = {}
    if len(ini) == (1, 3, 9, 1, 4, 7, 3, 3, 3, 2, 14, 4)[i] or i == 3:
        ini = ini or [a]
        for c, k in enumerate(ini, 1):
            fim = ini[c] if c < len(ini) else b
            vg[(i, c)] = [(f'[linhas {(a if c == 1 else k) + 1}–{fim} de {nome}]\n' + '\n'.join(L[a if c == 1 else k:fim]), 'o capítulo inteiro')]
        p, pr = T.com_bordas(vg)
    else:
        nv = (14, 3, 9, 1, 4, 7, 3, 3, 3, 2, 14, 4)[i]
        fixos = {}
        ant = 0
        for k in ini:
            c = ordinal(L[k])
            if ant < c <= nv:
                fixos[c], ant = k, c
        fixos.setdefault(1, a)
        ks = sorted(fixos)
        achados = []
        for x, y in zip(ks, ks[1:] + [nv + 1]):
            gap = list(range(x + 1, y))
            if gap:
                chs = [(i, T.nv_de_vg(i, c)) for c in [x] + gap]
                r = T.segmentar(L, fixos[x] + 40, fixos.get(y, b), 10, chs, titulo=None)
                for c in gap:
                    if (i, T.nv_de_vg(i, c)) in r:
                        fixos[c] = r[(i, T.nv_de_vg(i, c))]
                        achados.append(c)
        probs.append(f'{T.SIGLA[i]}: títulos CAPUT ilegíveis; {achados} (Vg) pelos trigramas, faltam {[c for c in range(1, nv + 1) if c not in fixos]}')
        ks = sorted(fixos)
        vg = {(i, c): [(f'[linhas {fixos[c] + 1}–{fixos[ks[n + 1]] if n + 1 < len(ks) else b} de {nome}]\n' + '\n'.join(L[fixos[c]:fixos[ks[n + 1]] if n + 1 < len(ks) else b]), 'o capítulo')]
              for n, c in enumerate(ks)}
        p, pr = T.com_bordas(vg)
    por.update(p)
    probs += pr
T.gravar('lapide-commentaria-in-prophetas-minores', 'Cornélio a Lápide (1567–1637)', 'Commentaria in duodecim prophetas minores', por,
         'Paris, Vivès, t. XIII–XIV', 'https://archive.org/details/commentariainscr13lapi e …14lapi',
         'OCR sem correção (grego e hebraico ilegíveis). Cortado pelos títulos CAPUT (numeração da Vulgata, com as bordas passadas para a nossa). Arquivos longos: ler por lema.',
         problemas=probs)
