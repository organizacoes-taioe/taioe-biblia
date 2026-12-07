"""Auxiliar dos scripts gregos do Levítico: corte monotônico por capítulo pela pontuação da LXX (a base LXX segue a numeração NV/hebraico)."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_comum as C


def unidades(texto, alvo=900):
    """Divide o texto em unidades de ~alvo caracteres, cortando em fim de frase. Devolve [(inicio, fim)]."""
    out, i, n = [], 0, len(texto)
    while i < n:
        j = min(n, i + alvo)
        if j < n:
            k = max(texto.rfind('. ', i + alvo // 2, j + alvo // 2), texto.rfind('· ', i + alvo // 2, j + alvo // 2))
            j = k + 2 if k > 0 else j
        out.append((i, j))
        i = j
    return out


def cortar_monotonico(texto, alvo=900, caps=None, troca=6, kw=None):
    """Atribui a cada unidade um capítulo, sem recuar, maximizando a soma de 4-gramas da LXX (pontuar) menos uma penalidade
    por trocar de capítulo. Unidades sem pontos herdam o capítulo anterior. Devolve ([(a, b, cap)], pontuações)."""
    caps = caps or C.CAPS
    U = unidades(texto, alvo)
    S = []
    for a, b in U:
        p = C.pontuar(texto[a:b])
        S.append([p.get(c, 0) for c in caps])
    n, N, NEG = len(U), len(caps), -10 ** 9
    dp = [[NEG] * N for _ in range(n)]
    bp = [[0] * N for _ in range(n)]
    for c in range(N):
        dp[0][c] = S[0][c]
    for i in range(1, n):
        for c in range(N):
            melhor, arg = dp[i - 1][c], c
            for c2 in range(c):
                v = dp[i - 1][c2] - troca
                if v > melhor:
                    melhor, arg = v, c2
            dp[i][c] = melhor + S[i][c]
            bp[i][c] = arg
    c = max(range(N), key=lambda x: dp[n - 1][x])
    cad = [0] * n
    for i in range(n - 1, -1, -1):
        cad[i] = caps[c]
        c = bp[i][c]
    return [(a, b, cap) for (a, b), cap in zip(U, cad)], S


def agrupar(segs):
    """Junta unidades consecutivas do mesmo capítulo: [(a, b, cap)]."""
    out = []
    for a, b, c in segs:
        if out and out[-1][2] == c:
            out[-1] = (out[-1][0], b, c)
        else:
            out.append((a, b, c))
    return out


def principais(pont, minimo=10, rel=0.4, maxn=3):
    """Capítulos (até maxn) com pelo menos `minimo` 4-gramas e `rel` do capítulo mais citado."""
    if not pont:
        return []
    mx = max(pont.values())
    if mx < minimo:
        return []
    cs = [c for c, n in sorted(pont.items(), key=lambda x: -x[1]) if n >= minimo and n >= rel * mx][:maxn]
    return sorted(cs)
