"""Funções dos scripts ez-lat-*.py (comentários latinos de Ezequiel). Não se roda sozinho."""
import collections, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ezequiel_comum as C

REL = os.path.join(C.CACHE, 'relatorios')


def achar(nome):
    return next(os.path.join(d, nome) for d in [C.CACHE] + C.CACHES_OUTROS if os.path.exists(os.path.join(d, nome)))


_L = {}


def linhas(nome):
    if nome not in _L:
        _L[nome] = C.ler(achar(nome)).split('\n')
    return _L[nome]


def pal(t):
    t = re.sub(r'[-¬]\s*\n\s*', '', t).replace('ſ', 's')
    return [x.replace('f', 's') for x in C.norm(re.sub(r'[()]', ' ', t))]


_IX = {}


def pontos(texto):
    """{cap: n.º de trigramas distintos do texto exclusivos desse capítulo na Vulgata antiga} (mesma medida da auditoria)."""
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


def parte_v1(texto, v1, v2, teto=15000):
    """Começo do trecho de Vg 9 ou 64 até o lema do v. 3 (os comentadores juntam os vv. 1–2)."""
    a = re.search(v1, texto, flags=re.I)
    m = re.compile(v2, flags=re.I).search(texto, a.end() if a else 0)
    if m and 900 <= m.start() <= 40000:  # menos que isso é o sumário do capítulo, não o comentário
        return texto[:m.start()].rstrip(), True
    return texto[:teto], False


BORDA = r'(faciem|vultum)\W+tu(am|um)\W+(contra|ad|super)\W+(viam\W+austri|Theman)'


def com_bordas(por):
    """Vg 20,45-49 = nosso 21,1-5: o trecho do comentário ao 20 a partir desse lema vai também no 21."""
    if 20 in por:
        txt = '\n\n'.join(t for t, _ in por[20])
        m = re.search(BORDA, txt, flags=re.I)
        if m and len(txt) - m.start() < 60000:
            i = txt.rfind('\n', 0, max(0, m.start() - 200)) + 1
            por.setdefault(21, []).insert(0, ('===== Vg 20,45-49 = nosso 21,1-5 (do comentário ao cap. 20; o mesmo trecho está no arquivo do 20) =====\n\n' + txt[i:] + '\n\n===== fim do trecho de Vg 20,45-49 =====',
                                             'Vg 20,45-49 (= 21,1-5)'))
        else:
            print('  borda Vg 20,45: lema não achado no comentário ao 20')
    return por


def gravar(slug, autor, obra, por, edicao, fonte, nota=None, problemas=(), bordas=True, registro=True):
    """por: {cap: [(corpo, cobre)]}. Mede o miolo de cada corte e anota quando o dominante é outro ou não há medida."""
    if bordas:
        por = com_bordas(por)
    arqs, caps, probs = [], [], list(problemas)
    for cap in sorted(por):
        corpo = re.sub(r'\n{3,}', '\n\n', '\n\n'.join(t for t, _ in por[cap]))
        cob = '; '.join(dict.fromkeys(c for _, c in por[cap]))
        dom, qd, qc = medir(corpo.split('===== fim do trecho de Vg 20,45-49 =====')[-1], cap)
        if qc < 3:
            probs.append(f'cap {cap}: sem medida ({qc} trigramas; dominante {dom} com {qd})')
        elif dom != cap:
            probs.append(f'cap {cap}: dominante medido {dom} ({qd} × {qc})')
        C.gravar(cap, slug, f'{autor}, {obra}', {
            'Autor': autor, 'Obra': obra, 'Passagem': f'Ez {cap} (nossa numeração)', 'Edição': edicao, 'Fonte': fonte,
            'Cobre': cob, 'Oriental': 'não', 'Língua': 'la'}, corpo, nota=C.NUMERACAO + (('\n' + nota) if nota else ''))
        arqs.append(f'{cap:03d}/base/{slug}.md ({len(corpo)}; {qc} trigramas)')
        caps.append(cap)
    if registro:
        C.finalizar()
    if registro:
        registrar(obra, autor, caps, arqs, probs)
    return caps, arqs, probs


def por_caput(L, a=0, b=None, roman=r'[IVXL]+'):
    """Linhas dos títulos CAPUT N do Corpus Corporum: [(linha, cap)]."""
    r = []
    for i in range(a, b or len(L)):
        m = re.match(r'^\s+CAP(?:UT|\.)\s+(PRIMUM|' + roman + r')\b\.?\s*$', L[i])
        if m:
            r.append((i, 1 if m.group(1) == 'PRIMUM' else C.romano(m.group(1))))
    return r


def fatiar(L, marcas, fim=None, cobre='o capítulo inteiro'):
    """{cap: [(texto, cobre)]} a partir de [(linha, cap)]; o que vem antes da 1.ª marca fica de fora."""
    por = {}
    for k, (i, c) in enumerate(marcas):
        j = marcas[k + 1][0] if k + 1 < len(marcas) else (fim or len(L))
        por.setdefault(c, []).append((C.cortar(L, i, j), cobre))
    return por


ROM_OCR = str.maketrans({'l': 'I', '1': 'I', 'i': 'I', 'x': 'X', 'v': 'V', 'T': 'I', 'u': 'V', 'U': 'V'})
CAP_RE = re.compile(r'^\W*(?:C ?A ?P ?[VU]T|C ?A ?P)\W{0,4}([IVXLTivxlu1][IVXLTivxlu1 ]{0,10})\W{0,6}\w{0,4}\W{0,3}$')


def num_ocr(s):
    if s.strip().isdigit():
        return int(s)
    s = s.replace(' ', '').translate(ROM_OCR).upper().replace('L1', 'LI')
    try:
        return C.romano(s)
    except KeyError:
        return None


def segmentar(L, a, b, passo, caps, titulo=CAP_RE, bonus=25):
    """{cap: linha 0-based onde começa} em L[a:b], por programação dinâmica: o capítulo nunca recua; a soma dos trigramas exclusivos da
    Vulgata (mais um bônus nos títulos CAP legíveis) é a maior possível."""
    ini = list(range(a, b, passo))
    S, tit = [], {}
    for k, i in enumerate(ini):
        p = {c: min(v, 15) for c, v in pontos('\n'.join(L[i:min(i + passo, b)])).items()}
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


def por_ocr(nome, A, B, titulo=None, bonus=40, passo=30, fixos=None, folga=(40, 30)):
    """Obra em OCR: {cap: [(texto, cobre)]} dos 48 capítulos (ou dos que houver em L[A:B]). Com `fixos` ({cap: linha 0-based})
    usa os títulos vistos e só procura por trigramas os que faltam; sem ele, segmentar() no trecho todo. Imprime os duvidosos."""
    L = linhas(nome)
    if fixos:
        r = dict(fixos)
        ks = sorted(r)
        faltam = [c for c in range(1, 49) if c not in r]
        for ant, prox in zip(ks, ks[1:] + [49]):
            gap = [c for c in faltam if ant < c < prox]
            if gap:
                s = segmentar(L, r[ant] + 20, r.get(prox, B), 10, [ant] + gap, titulo=titulo, bonus=bonus)
                r.update({c: s[c] for c in gap if c in s})
    else:
        r = segmentar(L, A, B, passo, list(range(1, 49)), titulo=titulo, bonus=bonus)
    print('sem', sorted(set(range(1, 49)) - set(r)))
    ks = sorted(r)
    assert [r[c] for c in ks] == sorted(r[c] for c in ks), 'fora de ordem'
    por = {}
    for k, c in enumerate(ks):
        a, b = r[c], r[ks[k + 1]] if k + 1 < len(ks) else B
        a2, b2 = max(A, a - folga[0]), min(B, b + folga[1])
        por[c] = [(f'[linhas {a2 + 1}–{b2} de {nome}; fronteiras aproximadas]\n' + '\n'.join(L[a2:b2]), 'o capítulo (fronteiras aproximadas, com folga)')]
        d = medir('\n'.join(L[a:b]), c)
        if d[0] != c or d[2] < 6:
            print(f'[{c}: linha {a}, {b - a} linhas, {d}]', end=' ')
    print()
    return por


def acertar(por, nome, limites):
    """Troca o corte dos capítulos de `limites` ({cap: [(a, b), …]}, índices 0-based) por blocos vistos no OCR."""
    L = linhas(nome)
    for c, blocos in limites.items():
        por[c] = [(f'[linhas {a + 1}–{b} de {nome}; bloco escolhido pelos títulos no OCR]\n' + '\n'.join(L[a:b]), 'o capítulo (pelos títulos de página)') for a, b in blocos]
    return por
