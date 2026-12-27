"""Módulo comum do grupo lat de Eclesiastes (não se roda sozinho): registrar() grava achados-lat.json e progresso-lat.md em
pesquisa/cache/eclesiastes/relatorios/; marcas_lema() acha, por lema da Nova Vulgata, onde cada capítulo começa num OCR latino."""
import json, os, re, time


def registrar(C, script, obra, arquivos, problemas=''):
    caminho = os.path.join(C.CACHE, 'relatorios', 'achados-lat.json')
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
    with open(os.path.join(os.path.dirname(caminho), 'progresso-lat.md'), 'a', encoding='utf-8') as f:
        f.write(f"- {time.strftime('%H:%M')} {script}: {obra}; caps {todos}; {problemas}\n")


def lndss(seq):
    """Maior subsequência não decrescente de pares (cap, v); devolve os índices."""
    n = len(seq)
    if not n:
        return []
    best, prev = [1] * n, [-1] * n
    for i in range(n):
        for j in range(i):
            if seq[j] <= seq[i] and best[j] + 1 > best[i]:
                best[i], prev[i] = best[j] + 1, j
    i = max(range(n), key=lambda k: best[k])
    out = []
    while i >= 0:
        out.append(i)
        i = prev[i]
    return out[::-1]


_IDXF = {}


def lema_fold(C, texto, palavras=24, minimo=2, n=3):
    """Como C.lema, mas com o «s» longo do OCR (ſ lido como f) dobrado: f vale s dos dois lados."""
    def fo(w):
        return [x.replace('f', 's') for x in w]
    if not _IDXF:
        for cap, vs in C.vulgata().items():
            for v, txt in vs.items():
                w = fo(C.norm(txt))
                for i in range(len(w) - n + 1):
                    _IDXF.setdefault(tuple(w[i:i + n]), set()).add((cap, v))
    w = fo(C.norm(texto))[:palavras]
    conta = {}
    for i in range(len(w) - n + 1):
        for cv in _IDXF.get(tuple(w[i:i + n]), ()):
            conta[cv] = conta.get(cv, 0) + 1
    if not conta:
        return None
    melhor = max(conta.items(), key=lambda x: (x[1], -x[0][0], -x[0][1]))
    return melhor[0] if melhor[1] >= minimo else None


def marcas_lema(C, L, a0, a1, janela=4, minimo=3, passo=1, fold=False):
    """Percorre as linhas L[a0:a1]; em cada linha não vazia toma as próximas `janela` linhas e tenta C.lema (n=3).
    Devolve a lista [(linha, cap, v)] já filtrada pela maior subsequência não decrescente (capítulo, versículo)."""
    idx = [i for i in range(a0, a1) if L[i].strip()]
    brutos = []
    for k in range(0, len(idx), passo):
        i = idx[k]
        txt = ' '.join(L[j] for j in idx[k:k + janela])
        r = lema_fold(C, txt, minimo=minimo) if fold else C.lema(txt, n=3, palavras=24, minimo=minimo)
        if r:
            brutos.append((i, r[0], r[1]))
    keep = lndss([(c, v) for _, c, v in brutos])
    return [brutos[k] for k in keep]


def inicios(marcas, caps=range(1, 13)):
    """{cap: primeira linha} a partir das marcas."""
    ini = {}
    for i, c, v in marcas:
        ini.setdefault(c, i)
    return ini


def cortes(ini, a0, a1, caps=range(1, 13)):
    """{cap: (a, b)}: cada capítulo vai do seu início ao início do próximo capítulo com início; o primeiro começa em a0."""
    cs = sorted(ini)
    out = {}
    for k, c in enumerate(cs):
        a = a0 if k == 0 else ini[c]
        b = ini[cs[k + 1]] if k + 1 < len(cs) else a1
        out[c] = (a, b)
    return out


def romano_ocr(s):
    s = re.sub(r'[^A-Za-z]', '', s).upper().replace('L', 'I').replace('N', 'II').replace('0', 'O')
    if not s or any(ch not in 'IVX' for ch in s):
        return None
    try:
        v = C_ROM(s)
    except Exception:
        return None
    return v if 1 <= v <= 12 else None


def C_ROM(s):
    R = {'I': 1, 'V': 5, 'X': 10}
    n = 0
    for i, c in enumerate(s):
        v = R[c]
        n += -v if i + 1 < len(s) and R[s[i + 1]] > v else v
    return n


def cabecalhos(L, a0, a1, padrao=r'^\s*CAPUT\s*([IVXLivxlNn]{1,8})\b'):
    """{cap: linha} dos cabeçalhos «CAPUT N» do OCR, com sequência não decrescente."""
    out, ult = {}, 0
    for i in range(a0, a1):
        m = re.match(padrao, L[i])
        if m:
            n = romano_ocr(m.group(1))
            if n and n >= ult and n not in out and n <= ult + 3:
                out[n] = i
                ult = n
    return out


def inicios_comb(C, L, a0, a1, minimo=2, janela=4, padrao=r'^\s*CAPUT\s*([IVXLivxlNn]{1,8})\b', fold=False):
    """Início de cada capítulo: o menor entre a marca do lema (NV) e o cabeçalho «CAPUT N» do OCR; o cap. 1 começa em a0."""
    m = marcas_lema(C, L, a0, a1, janela=janela, minimo=minimo, fold=fold)
    ini = inicios(m)
    for c, i in cabecalhos(L, a0, a1, padrao).items():
        ini[c] = min(ini.get(c, i), i)
    # monotonia
    ult = a0
    for c in sorted(ini):
        if ini[c] < ult:
            ini[c] = ult
        ult = ini[c]
    return ini


def colunas(L, a, b, lo, hi, re_cab):
    """Intervalo de colunas da PL citado nos cabeçalhos de página (linhas que casam re_cab) de L[a:b], entre lo e hi."""
    ns = []
    for i in range(a, b):
        if re.search(re_cab, L[i]):
            ns += [int(x) for x in re.findall(r'(?<!\d)(\d{3,4})(?!\d)', L[i]) if lo <= int(x) <= hi]
    if not ns:
        return None
    return (min(ns), max(ns))


def texto(L, a, b):
    seg = [l.rstrip() for l in L[a:b] if l.strip()]
    return '\n'.join(seg)
