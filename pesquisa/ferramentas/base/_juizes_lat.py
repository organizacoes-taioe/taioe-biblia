"""Corte de comentários latinos corridos por capítulo de Juízes (usado por jz-lat-rabano.py e jz-lat-ruperto.py): ver o cabeçalho de ex-lat-rabano.py.

cortar_por_lema(L, a0, a1, N=27, tam=6, bonus=30, limites=None) -> (cadeia, blocos, n_ancoras): L é a lista de linhas do Corpus Corporum; a0..a1 o trecho;
`blocos` = [(a, b)] linhas, `cadeia` = capítulo (1..N) de cada bloco, monótono (empate: fica no capítulo anterior).
"""
import bisect, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as C

SEP = re.compile(r'^_{20,}\s*$')
COL = re.compile(r'^\[col\. \w+\]$')
NOTA = re.compile(r'^\s+\d+: \(')


def cortar_por_lema(L, a0, a1, N=27, tam=6, bonus=30, limites=None, usar_kw=False):
    IDX = C.indice(4)
    seg = L[a0:a1]
    TXT = '\n'.join(seg)
    NOTAS = {int(m.group(1)): m.group(2) for m in re.finditer(r'^\s+(\d+): \(([^)\n]*)\)', TXT, flags=re.M)}
    blocos, a, em_nota, n_lin = [], 0, False, 0
    for i, l in enumerate(seg):
        s = l.strip()
        if SEP.match(s):
            em_nota = True
        elif em_nota and COL.match(s):
            em_nota = False
        if s and not SEP.match(s) and not COL.match(s) and not em_nota:
            n_lin += 1
        if n_lin >= tam and not em_nota and (i + 1 >= len(seg) or not NOTA.match(seg[i + 1])):
            blocos.append((a, i + 1))
            a, n_lin = i + 1, 0
    if a < len(seg):
        blocos.append((a, len(seg)))
    NB = len(blocos)
    S = []
    for a, b in blocos:
        w = C.norm('\n'.join(l for l in seg[a:b] if not NOTA.match(l)))
        seen, sc = set(), [0] * (N + 1)
        for k in range(len(w) - 3):
            g = tuple(w[k:k + 4])
            if g in seen:
                continue
            seen.add(g)
            cvs = IDX.get(g)
            if cvs:
                caps = {c for c, v in cvs}
                if len(caps) <= 3:
                    for c in caps:
                        sc[c] += 1
        if usar_kw:  # palavras-chave por capítulo (KW_LAT): 2 pontos por palavra presente (até 3 ocorrências)
            nt = C.norm_lat('\n'.join(seg[a:b]))
            for c, ks in C.KW_LAT.items():
                if c <= N:
                    sc[c] += sum(2 * min(nt.count(C.norm_lat(k)), 3) for k in ks)
        S.append(sc)
    off, pos_lin = 0, []
    for l in seg:
        pos_lin.append(off)
        off += len(l) + 1
    n_ref = 0
    for m in re.finditer(r'\[(\d+)\]', TXT):
        t = NOTAS.get(int(m.group(1)), '')
        r = re.match(r'\s*Judic\.? (?:cap\. )?([IVXL]+)', t)
        if not r:
            continue
        refc = C.romano(r.group(1))
        antes = re.sub(r'_{10,}.*?\n\n', '', TXT[max(0, m.start() - 500):m.start()], flags=re.S)
        lm = C.lema(' '.join(C.norm(antes)[-40:]), minimo=2)
        if not lm or abs(lm[0] - refc) > 1:
            continue
        li = bisect.bisect_right(pos_lin, m.start()) - 1
        bi = next(k for k, (x, y) in enumerate(blocos) if x <= li < y)
        S[bi][lm[0]] += bonus
        n_ref += 1
    if limites:  # [(linha global do começo, capítulo mínimo, capítulo máximo)], em ordem
        for bi, (x, y) in enumerate(blocos):
            ap = [t for t in limites if t[0] <= x + a0]
            if ap:
                _, lo, hi = ap[-1]
                for c in range(1, N + 1):
                    if not lo <= c <= hi:
                        S[bi][c] -= 10 ** 6
    NEG = -10 ** 9
    dp = [[NEG] * (N + 1) for _ in range(NB)]
    bp = [[0] * (N + 1) for _ in range(NB)]
    for c in range(1, N + 1):
        dp[0][c] = S[0][c] if c == 1 else NEG
    for b in range(1, NB):
        melhor, arg = NEG, 0
        for c in range(1, N + 1):
            if dp[b - 1][c] > melhor:
                melhor, arg = dp[b - 1][c], c
            dp[b][c] = melhor + S[b][c]
            bp[b][c] = arg
    c = max(range(1, N + 1), key=lambda x: dp[NB - 1][x])
    cadeia = [0] * NB
    for b in range(NB - 1, -1, -1):
        cadeia[b] = c
        c = bp[b][c]
    blocos = [(a + a0, b + a0) for a, b in blocos]
    return cadeia, blocos, n_ref
