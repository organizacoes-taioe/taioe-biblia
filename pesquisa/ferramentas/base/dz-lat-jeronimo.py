"""São Jerônimo, os comentários aos doze Profetas Menores (Corpus Corporum, PL 25), livro por livro e capítulo por capítulo.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dz-lat-jeronimo.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('dz-lat-comum')
C = T.C
# (idno, livro, título) na ordem da Vulgata
OBRAS = [(21350, 0, 'In Osee'), (7177, 1, 'In Joelem'), (21345, 2, 'In Amos'), (7175, 3, 'In Abdiam'), (21348, 4, 'In Jonam'), (21349, 5, 'In Michaeam'),
         (7179, 6, 'In Naum'), (7174, 7, 'In Abacuc'), (7180, 8, 'In Sophoniam'), (7176, 9, 'In Aggaeum'), (7181, 10, 'In Zachariam'), (7178, 11, 'In Malachiam')]
NVG = (14, 3, 9, 1, 4, 7, 3, 3, 3, 2, 14, 4)
for idno, i, titulo in OBRAS:
    L = C.cc_linhas(idno)
    ini = {}
    for l in L:
        m = re.match(r'^\s+(\d+): \((?:Cap\.|CAP\.) ([IVXL]+)\.?(?=\)|\s*--?\s*.{0,3}Ver|\s*Vers)', l)
        if not m:
            continue
        c = C.romano(m.group(2))
        if c > NVG[i] or c in ini:
            continue
        n = m.group(1)
        j = next((k for k, x in enumerate(L) if f'[{n}]' in x and not re.match(r'^\s+\d+:', x)), None)
        if j is not None:
            ini[c] = j
    ini.setdefault(1, next(k for k, x in enumerate(L) if x.strip()))
    # fora de ordem (nota de remissão): tirar
    ant = -1
    for c in sorted(ini):
        if ini[c] <= ant:
            del ini[c]
        else:
            ant = ini[c]
    pelos = []
    faltam = [c for c in range(1, NVG[i] + 1) if c not in ini]
    if faltam:
        ks = sorted(ini)
        for a, b in zip(ks, ks[1:] + [NVG[i] + 1]):
            gap = [c for c in faltam if a < c < b]
            if not gap:
                continue
            chs = [(i, T.nv_de_vg(i, c)) for c in [a] + gap]
            if len(set(chs)) != len(chs):
                continue
            r = T.segmentar(L, ini[a] + 30, ini.get(b, len(L)), 12, chs, titulo=None)
            for c in gap:
                if (i, T.nv_de_vg(i, c)) in r:
                    ini[c] = r[(i, T.nv_de_vg(i, c))]
                    pelos.append(c)
    ks = sorted(ini)
    vg = {}
    for k, c in enumerate(ks):
        a, b = ini[c], ini[ks[k + 1]] if k + 1 < len(ks) else len(L)
        a = 0 if k == 0 else a
        vg[(i, c)] = [(C.cortar(L, a, b), 'o capítulo inteiro' + (' (começo achado pelos trigramas, aproximado)' if c in pelos else ''))]
    por, probs = T.com_bordas(vg)
    probs += [f'{T.SIGLA[i]} (Vg) {c}: começo não achado, vai no anterior' for c in range(1, NVG[i] + 1) if c not in ini]
    probs += [f'{T.SIGLA[i]} (Vg) {c}: começo pelos trigramas' for c in pelos]
    T.gravar('jeronimo-commentaria-in-prophetas', 'São Jerônimo (c. 347–420)', f'Commentaria {titulo}', por, 'PL 25', C.cc_url(idno),
             'Cortado pelas chamadas das notas «(Cap. N)»; a fronteira pode cair poucas linhas depois do 1.º lema. O prólogo vai no cap. 1. Os lemas trazem também a LXX em latim.',
             problemas=probs)
