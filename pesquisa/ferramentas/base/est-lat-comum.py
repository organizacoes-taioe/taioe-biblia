"""Corte de comentários latinos corridos por capítulo de Ester (grupo lat; N=16). Módulo comum, não se roda sozinho:

    import importlib.util; spec = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tb-lat-comum.py'))
    G = importlib.util.module_from_spec(spec); spec.loader.exec_module(G)

cortar_por_lema(C, L, a0, a1, N=16, ...) -> (cadeia, blocos, n_ancoras): o mesmo método de _juizes_lat.cortar_por_lema (blocos de ~6 linhas, pontuados por 4-gramas da
Nova Vulgata de Ester + palavras-chave KW_LAT + notas «(IV Reg. N)» de Migne; o capítulo nunca recua, programação dinâmica), adaptado a 2 Cr.
`limites` = [(linha global do começo, cap. mínimo, cap. máximo)], em ordem. `capmin`: capítulo do primeiro bloco no mínimo.
"""
import bisect, re, time

SEP = re.compile(r'^_{20,}\s*$')
COL = re.compile(r'^\[col\. \w+\]$')
NOTA = re.compile(r'^\s+\d+: \(')
REF = re.compile(r"\s*(?:Esther|Hester|Est|Esth)\.?\s*,?\s*([IVXL]+)\b")


def cortar_por_lema(C, L, a0, a1, N=16, tam=6, bonus=30, limites=None, usar_kw=True, ref_re=None, capmin=1, ref_direto=False):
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


def cortar_ocr(C, L, a0, a1, N=16, tam=70, limites=None):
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
    """Em I Crônicas as KW_LAT já seguem a NV; nada a corrigir (mantida só por simetria com tb-lat-comum)."""
    return None


def dividir(C, L, a, b, c1, c2):
    """Ponto de corte (linha) entre os capítulos c1 e c2 dentro de L[a:b] (programação dinâmica); a (tudo em c2) ou b (tudo em c1) se um deles ficar vazio."""
    cad, bl, _ = cortar_por_lema(C, L, a, b, N=16, limites=[(a, c1, c2)], usar_kw=True)
    sub = por_capitulo(bl, cad)
    if c1 in sub and c2 in sub:
        return sub[c1][1]
    return b if c1 in sub else a


def dividir_n(C, L, a, b, lo, hi):
    """Divide L[a:b] entre os capítulos lo..hi (programação dinâmica, mesma pontuação). Devolve {cap: (linha inicial, linha final)} só dos capítulos que
    receberam algum bloco (os vazios ficam de fora; o capítulo nunca recua)."""
    if lo == hi:
        return {lo: (a, b)}
    cad, bl, _ = cortar_por_lema(C, L, a, b, N=16, limites=[(a, lo, hi)], usar_kw=True)
    return por_capitulo(bl, cad)


def registrar(C, script, obra, arquivos, problemas=''):
    """Registro de achados do grupo latinos: pesquisa/cache/ester/relatorios/achados-latinos.json (lista; um objeto por script, regravado)."""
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


# ---- Ester: os capítulos 11–16 da Vulgata de Jerônimo (acréscimos gregos) vão para os NOSSOS capítulos, em arquivos com sufixo -vgNN
VG_DEST = {11: (1, 10), 12: (1,), 13: (3, 4), 14: (4,), 15: (4, 5), 16: (8,)}
VG_DESC = {
    11: 'Vg 11 = 11,1 (colofão da tradução, nosso 10,3a-k) e 11,2–12 (o sonho de Mardoqueu, acréscimo A = nosso 1,1a-1k); o texto é o mesmo nos dois capítulos',
    12: 'Vg 12 = 12,1-6 (Mardoqueu revela a conspiração dos eunucos; acréscimo A = nosso 1,1a-1k, e cf. 2,21-23)',
    13: 'Vg 13 = 13,1-7 (o edito de Amã, acréscimo B = nosso 3,13a-h) e 13,8-18 (a oração de Mardoqueu, acréscimo C = nosso 4,17a-17kk); o texto é o mesmo nos caps. 3 e 4 (cortar pelo versículo ao usar)',
    14: 'Vg 14 = 14,1-19 (a oração de Ester, acréscimo C = nosso 4,17k-17kk)',
    15: 'Vg 15 = 15,1-3 (ordem de Mardoqueu a Ester, ≈ nosso 4,8a) e 15,4-19 (Ester diante do rei, acréscimo D = nosso 5,2a-2p); o texto é o mesmo nos caps. 4 e 5 (cortar pelo versículo ao usar)',
    16: 'Vg 16 = 16,1-24 (o edito de Artaxerxes a favor dos judeus, acréscimo E = nosso 8,12a-12cc)',
}


def gravar_vg(C, vg, corpo, base_arquivo, titulo, autor, obra, edicao, fonte, nota, lingua='la', cobre=None):
    """Grava o comentário ao «CAPUT vg» (11–16) da Vulgata nos capítulos nossos de VG_DEST, no arquivo <base_arquivo>-vgNN.md."""
    for cap in VG_DEST[vg]:
        campos = {
            'Autor': autor, 'Obra': obra,
            'Passagem': f'Est {cap}: o «CAPUT {vg}» da Vulgata de Jerônimo ({VG_DESC[vg]})',
            'Edição': edicao, 'Fonte': fonte,
            'Cobre': cobre or f'o comentário ao capítulo {vg} da Vulgata, inteiro (acréscimos gregos)',
            'Oriental': 'não', 'Língua': lingua,
        }
        C.gravar(cap, f'{base_arquivo}-vg{vg}', f'{titulo} (CAPUT {vg} da Vulgata)', campos, corpo, nota)
