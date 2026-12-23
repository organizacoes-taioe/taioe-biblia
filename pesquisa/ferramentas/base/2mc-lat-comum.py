"""Corte de comentários latinos corridos por capítulo de II Macabeus (grupo lat; N=15). Módulo comum, não se roda sozinho:

    import importlib.util; spec = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2mc-lat-comum.py'))
    G = importlib.util.module_from_spec(spec); spec.loader.exec_module(G)

cortar_por_lema(C, L, a0, a1, N=15, ...) -> (cadeia, blocos, n_ancoras): o mesmo método de _juizes_lat.cortar_por_lema (blocos de ~6 linhas, pontuados por 4-gramas da
Nova Vulgata de II Macabeus + palavras-chave KW_LAT + notas «(II Machab. N)» de Migne; o capítulo nunca recua, programação dinâmica), adaptado a II Mac.
`limites` = [(linha global do começo, cap. mínimo, cap. máximo)], em ordem. `capmin`: capítulo do primeiro bloco no mínimo.
"""
import bisect, re, time

SEP = re.compile(r'^_{20,}\s*$')
COL = re.compile(r'^\[col\. \w+\]$')
NOTA = re.compile(r'^\s+\d+: \(')
REF = re.compile(r"\s*(?:Machabaeorum|Machab|Mach|Mac|Mc)\.?\s*,?\s*([IVXL]+)\b")


def cortar_por_lema(C, L, a0, a1, N=15, tam=6, bonus=30, limites=None, usar_kw=True, ref_re=None, capmin=1, ref_direto=False):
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
                        if c <= N:
                            sc[c] += 1
        if usar_kw:
            nt = C.norm_lat('\n'.join(seg[a:b]))
            for c, ks in C.KW_LAT.items():
                if c <= N:
                    sc[c] += sum(2 * min(nt.count(C.norm_lat(k)), 3) for k in ks)
        S.append(sc)
    n_ref = 0
    if ref_re:
        off, pos_lin = 0, []
        for l in seg:
            pos_lin.append(off)
            off += len(l) + 1
        for m in re.finditer(r'\[(\d+)\]', TXT):
            t = NOTAS.get(int(m.group(1)), '')
            r = re.match(ref_re, t)
            if not r:
                continue
            try:
                refc = C.romano(r.group(1))
            except Exception:
                continue
            if ref_direto:
                if not 1 <= refc <= N:
                    continue
                li = bisect.bisect_right(pos_lin, m.start()) - 1
                bi = next(k for k, (x, y) in enumerate(blocos) if x <= li < y)
                S[bi][refc] += bonus
                n_ref += 1
                continue
            antes = re.sub(r'_{10,}.*?\n\n', '', TXT[max(0, m.start() - 500):m.start()], flags=re.S)
            lm = C.lema(' '.join(C.norm(antes)[-40:]), minimo=2)
            if not lm or abs(lm[0] - refc) > 1:
                continue
            li = bisect.bisect_right(pos_lin, m.start()) - 1
            bi = next(k for k, (x, y) in enumerate(blocos) if x <= li < y)
            S[bi][lm[0]] += bonus
            n_ref += 1
    if limites:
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
        dp[0][c] = S[0][c] if c >= capmin else NEG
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


def por_capitulo(blocos, cadeia):
    por = {}
    for (a, b), c in zip(blocos, cadeia):
        por[c] = (a, b) if c not in por else (por[c][0], b)
    return por


def cortar_ocr(C, L, a0, a1, N=15, tam=70, limites=None):
    """Como cortar_por_lema, para OCR ruim de impressos do séc. XVI (s longo lido como «f»): blocos de `tam` linhas; dobra f→s e v→u na Nova Vulgata e no texto,
    pontua por 4-gramas dobrados (só os de até 3 capítulos) e por KW_LAT dobradas; monotônico (programação dinâmica)."""
    def dob(ws):
        return [w.replace('f', 's') for w in ws]
    idx = {}
    for cap, vs in C.vulgata().items():
        for v, txt in vs.items():
            w = dob(C.norm(txt))
            for i in range(len(w) - 3):
                idx.setdefault(tuple(w[i:i + 4]), set()).add(cap)
    kw = {c: [C.norm_lat(k, True) for k in ks] for c, ks in C.KW_LAT.items()}
    blocos = [(a, min(a + tam, a1)) for a in range(a0, a1, tam)]
    S = []
    for a, b in blocos:
        txt = '\n'.join(L[a:b])
        w = dob(C.norm(txt))
        seen, sc = set(), [0] * (N + 1)
        for k in range(len(w) - 3):
            g = tuple(w[k:k + 4])
            if g in seen:
                continue
            seen.add(g)
            caps = idx.get(g)
            if caps and len(caps) <= 3:
                for c in caps:
                    if c <= N:
                        sc[c] += 2
        nt = C.norm_lat(txt, True)
        for c, ks in kw.items():
            if c <= N:
                sc[c] += sum(2 * min(nt.count(k), 3) for k in ks)
        S.append(sc)
    if limites:
        for bi, (x, y) in enumerate(blocos):
            ap = [t for t in limites if t[0] <= x]
            if ap:
                _, lo, hi = ap[-1]
                for c in range(1, N + 1):
                    if not lo <= c <= hi:
                        S[bi][c] -= 10 ** 6
    NEG, NB = -10 ** 9, len(blocos)
    dp = [[NEG] * (N + 1) for _ in range(NB)]
    bp = [[0] * (N + 1) for _ in range(NB)]
    for c in range(1, N + 1):
        dp[0][c] = S[0][c]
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
    return cadeia, blocos, 0


def corrigir_kw(C):
    """Em I Crônicas as KW_LAT já seguem a NV; nada a corrigir (mantida só por simetria com 2mc-lat-comum)."""
    return None


def dividir(C, L, a, b, c1, c2):
    """Ponto de corte (linha) entre os capítulos c1 e c2 dentro de L[a:b] (programação dinâmica); a (tudo em c2) ou b (tudo em c1) se um deles ficar vazio."""
    cad, bl, _ = cortar_por_lema(C, L, a, b, N=15, limites=[(a, c1, c2)], usar_kw=True)
    sub = por_capitulo(bl, cad)
    if c1 in sub and c2 in sub:
        return sub[c1][1]
    return b if c1 in sub else a


def dividir_n(C, L, a, b, lo, hi):
    """Divide L[a:b] entre os capítulos lo..hi (programação dinâmica, mesma pontuação). Devolve {cap: (linha inicial, linha final)} só dos capítulos que
    receberam algum bloco (os vazios ficam de fora; o capítulo nunca recua)."""
    if lo == hi:
        return {lo: (a, b)}
    cad, bl, _ = cortar_por_lema(C, L, a, b, N=15, limites=[(a, lo, hi)], usar_kw=True)
    return por_capitulo(bl, cad)


def registrar(C, script, obra, arquivos, problemas=''):
    """Registro de achados do grupo latinos: pesquisa/cache/2macabeus/relatorios/achados-latinos.json (lista; um objeto por script, regravado)."""
    import json, os
    caminho = os.path.join(C.CACHE, 'relatorios', 'achados-latinos.json')
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    try:
        dados = json.load(open(caminho, encoding='utf-8'))
    except Exception:
        dados = []
    caps = {}
    for a in arquivos:
        nome = a if a.endswith('.md') else a + '.md'
        caps[nome] = [c for c in C.CAPS if os.path.exists(os.path.join(C.JOS, f'{c:03d}', 'base', nome))]
    todos = sorted({c for v in caps.values() for c in v})
    obj = {'script': script, 'obra': obra, 'caps': todos, 'arquivos': caps, 'problemas': problemas}
    dados = [d for d in dados if d.get('script') != script] + [obj]
    with open(caminho, 'w', encoding='utf-8') as f:
        json.dump(dados, f, ensure_ascii=False, indent=1)
    with open(os.path.join(os.path.dirname(caminho), 'progresso-latinos.md'), 'a', encoding='utf-8') as f:
        f.write(f"- {time.strftime('%H:%M')} {script}: {obra}; caps {todos}; {problemas}\n")
