"""Funções dos scripts mc-lat-*.py (comentários latinos de Marcos). Não se roda sozinho."""
import collections, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _marcos_comum as C

REL = os.path.join(C.CACHE, 'relatorios')
CAPS = C.CAPS


def achar(nome):
    return next(os.path.join(d, nome) for d in [C.CACHE] + C.CACHES_OUTROS if os.path.exists(os.path.join(d, nome)))


_L = {}


def linhas(nome):
    if nome not in _L:
        _L[nome] = C.ler(achar(nome)).split('\n')
    return _L[nome]


def cc(idno):
    """Linhas limpas (com [col. N]) e URL do texto do Corpus Corporum que está no cache."""
    t = C.ler(achar(f'cc_{idno}.txt'))
    m = re.search(r'permalink: (\S+)', t)
    return C.cc_limpo(t).split('\n'), m.group(1) if m else f'https://mlat.uzh.ch/browser?text={idno}'


def pal(t):
    t = re.sub(r'[-¬]\s*\n\s*', '', t).replace('ſ', 's')
    return [x.replace('f', 's') for x in C.norm(re.sub(r'[()]', ' ', t))]


_IX = {}


def pontos(texto):
    """{cap: n.º de trigramas distintos do texto exclusivos desse capítulo na Vulgata antiga}."""
    if not _IX:
        d = collections.defaultdict(set)
        for c, t in C.vulgata_antiga().items():
            w = pal(t)
            for i in range(len(w) - 2):
                d[tuple(w[i:i + 3])].add(c)
        _IX.update({g: next(iter(s)) for g, s in d.items() if len(s) == 1})
    w = pal(texto)
    return collections.Counter(_IX[g] for g in {tuple(w[i:i + 3]) for i in range(len(w) - 2)} if g in _IX)


def medir(texto, cap):
    p = pontos(texto)
    if not p:
        return None, 0, 0
    dom = max(p, key=lambda c: (p[c], c == cap))
    return dom, p[dom], p.get(cap, 0)


def registrar(obra, autor, caps, arqs, problemas):
    script = os.path.basename(sys.argv[0])
    os.makedirs(REL, exist_ok=True)
    pj = os.path.join(REL, 'achados-lat.json')
    d = json.load(open(pj, encoding='utf-8')) if os.path.exists(pj) else []
    d = [x for x in d if not (x['script'] == script and x['obra'] == f'{autor}, {obra}')]
    d.append({'script': script, 'obra': f'{autor}, {obra}', 'caps': sorted(set(caps)), 'arquivos': arqs, 'problemas': problemas})
    json.dump(d, open(pj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(os.path.join(REL, 'progresso-lat.md'), 'a', encoding='utf-8') as f:
        f.write(f'- {script}: {autor}, {len(set(caps))} caps, {len(arqs)} arquivos' + (f'; {"; ".join(problemas)}' if problemas else '') + '\n')
    print(script, autor, f'{len(set(caps))} caps', *problemas, sep='\n  ')


def gravar(slug, autor, obra, por, edicao, fonte, nota=None, problemas=(), passagens=False):
    """por: {cap: [(corpo, cobre)]}. Mede o miolo de cada corte e anota quando o dominante é outro ou não há medida."""
    arqs, caps, probs = [], [], list(problemas)
    for cap in sorted(por):
        corpo = re.sub(r'\n{3,}', '\n\n', '\n\n'.join(t for t, _ in por[cap]))
        cob = '; '.join(dict.fromkeys(c for _, c in por[cap]))
        dom, qd, qc = medir(corpo, cap)
        if not passagens:
            if qc < 3:
                probs.append(f'cap {cap}: sem medida ({qc} trigramas; dominante {dom} com {qd})')
            elif dom != cap:
                probs.append(f'cap {cap}: dominante medido {dom} ({qd} × {qc})')
        C.gravar(cap, slug, f'{autor}, {obra}', {
            'Autor': autor, 'Obra': obra, 'Passagem': f'Mc {cap}', 'Edição': edicao, 'Fonte': fonte,
            'Cobre': cob, 'Oriental': 'não', 'Língua': 'la'}, corpo, nota=C.NUMERACAO + (('\n' + nota) if nota else ''))
        arqs.append(f'{cap:03d}/base/{slug}.md ({len(corpo)}; {qc} trigramas)')
        caps.append(cap)
    C.finalizar()
    C._ESCRITOS.clear()
    registrar(obra, autor, caps, arqs, probs)


def fatiar(L, marcas, fim=None, cobre='o capítulo inteiro'):
    """{cap: [(texto, cobre)]} a partir de [(linha, cap)]; o que vem antes da 1.ª marca fica de fora."""
    por = {}
    for k, (i, c) in enumerate(marcas):
        j = marcas[k + 1][0] if k + 1 < len(marcas) else (fim or len(L))
        por.setdefault(c, []).append((C.cortar(L, i, j), cobre))
    return por


def por_notas(L, ate=16, padrao=r'^\s+(\d+): \(C[Aa][Pp](?:UT)?\.? *([IVXL]+)\b'):
    """Jerônimo, Pascásio: as notas «N: (Cap. X…» dão o capítulo; a chamada [N] no texto é o começo. [(linha, cap)]."""
    cham = {}
    for i, l in enumerate(L):
        if re.match(r'^\s+\d+: ', l):
            continue
        for n in re.findall(r'\[(\d+)\]', l):
            cham.setdefault(n, i)
    ini = {}
    for l in L:
        m = re.match(padrao, l)
        if m and m.group(1) in cham:
            c = C.romano(m.group(2))
            if c <= ate and (c not in ini or cham[m.group(1)] < ini[c]):
                ini[c] = cham[m.group(1)]
    return ini


def monotono(marcas):
    """Tira as marcas fora de ordem: fica a maior subsequência crescente em linha e capítulo."""
    ms = sorted((i, c) for c, i in marcas.items())
    melhor = []
    for i, c in ms:
        cand = max((s for s in melhor if s[-1][1] < c), key=len, default=[])
        melhor.append(cand + [(i, c)])
    return max(melhor, key=len)


def segmentar(L, a, b, passo, caps, titulo=None, bonus=25, extra=None):
    """{cap: linha 0-based onde começa} em L[a:b], por programação dinâmica: o capítulo nunca recua; a soma dos trigramas
    exclusivos da Vulgata (mais bônus nos títulos CAP legíveis e o que `extra(trecho)` der) é a maior possível."""
    ini = list(range(a, b, passo))
    S, tit = [], {}
    for k, i in enumerate(ini):
        tr = '\n'.join(L[i:min(i + passo, b)])
        p = {c: min(v, 15) for c, v in pontos(tr).items()}
        if extra:
            for c, v in extra(tr).items():
                p[c] = p.get(c, 0) + v
        for j in range(i, min(i + passo, b)):
            m = titulo.match(L[j]) if titulo else None
            n = num_ocr(m.group(1)) if m else None
            if n in caps:
                p[n] = p.get(n, 0) + bonus
                tit.setdefault((k, n), j)
        S.append(p)
    n, m = len(S), len(caps)
    dp = [S[0].get(c, 0) if j == 0 else -10 ** 9 for j, c in enumerate(caps)]
    bp = []
    for k in range(1, n):
        novo, volta, best, arg = [], [], -10 ** 9, 0
        for j, c in enumerate(caps):
            if dp[j] > best:
                best, arg = dp[j], j
            novo.append(best + S[k].get(c, 0))
            volta.append(arg)
        dp = novo
        bp.append(volta)
    j = max(range(m), key=lambda x: dp[x])
    cad = [j]
    for volta in reversed(bp):
        j = volta[j]
        cad.append(j)
    cad.reverse()
    r = {}
    for k, j in enumerate(cad):
        c = caps[j]
        r.setdefault(c, tit.get((k, c), ini[k]))
    return r


ROM_OCR = str.maketrans({'l': 'I', '1': 'I', 'i': 'I', 'x': 'X', 'v': 'V', 'T': 'I', 'u': 'V', 'U': 'V', 'Y': 'V'})
CAP_RE = re.compile(r'^\W*(?:C ?A ?[PF] ?[VU] ?T|C ?A ?P)\W{0,4}([IVXLTYivxlu1][IVXLTYivxlu1 ]{0,10})\W{0,6}\w{0,4}\W{0,3}$')


def num_ocr(s):
    if s.strip().isdigit():
        return int(s)
    s = s.replace(' ', '').translate(ROM_OCR).upper()
    try:
        return C.romano(s)
    except KeyError:
        return None


def trechos(nome, r, B, folga=(0, 0), A=0, cobre='o capítulo', nota_linha=''):
    """{cap: [(texto, cobre)]} de um OCR a partir de {cap: linha de começo}."""
    L = linhas(nome)
    ks = sorted(r, key=lambda c: r[c])
    por = {}
    for k, c in enumerate(ks):
        a, b = r[c], r[ks[k + 1]] if k + 1 < len(ks) else B
        a2, b2 = max(A, a - folga[0]), min(B, b + folga[1])
        por[c] = [(f'[linhas {a2 + 1}–{b2} de {nome}{nota_linha}]\n' + '\n'.join(L[a2:b2]), cobre)]
    return por


def extras():
    """Junta as pistas e os ausentes deste script aos dos outros (um JSON no cache) e regrava base/_pistas-lat.md e _ausentes-lat.md."""
    pj = os.path.join(REL, 'extras-lat.json')
    d = json.load(open(pj, encoding='utf-8')) if os.path.exists(pj) else {}
    d[os.path.basename(sys.argv[0])] = [[t, c, l] for (t, c, g), ls in C._extras.items() for l in ls]
    json.dump(d, open(pj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    C._extras.clear()
    for ls in d.values():
        for t, c, l in ls:
            C._extras.setdefault((t, c, 'lat'), []).append(l)
    C.gravar_extras('lat')


def por_unidades(unidades, caps=None, minimo=1):
    """[(texto, rótulo)] em ordem de leitura → capítulo de cada unidade (nunca recua; soma máxima dos trigramas da Vulgata)."""
    caps = caps or C.CAPS
    S = [{c: min(v, 40) for c, v in pontos(t).items()} for t, _ in unidades]
    dp = [S[0].get(c, 0) + (1 if c == caps[0] else 0) for c in caps]
    bp = []
    for s in S[1:]:
        novo, volta, best, arg = [], [], -1, 0
        for j, c in enumerate(caps):
            if dp[j] > best:
                best, arg = dp[j], j
            novo.append(best + s.get(c, 0))
            volta.append(arg)
        dp = novo
        bp.append(volta)
    j = max(range(len(caps)), key=lambda x: dp[x])
    cad = [j]
    for volta in reversed(bp):
        j = volta[j]
        cad.append(j)
    return [caps[j] for j in reversed(cad)]
