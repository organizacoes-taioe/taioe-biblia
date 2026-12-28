"""Funções dos scripts dz-lat-*.py (comentários latinos dos Doze Profetas). Não se roda sozinho.

Uma chave é (i, cap): i = índice do livro em NOMES (ordem da Vulgata), cap = capítulo NOSSO (Nova Vulgata)."""
import collections, importlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

PASTAS = ('oseias', 'joel', 'amos', 'abdias', 'jonas', 'miqueias', 'naum', 'habacuc', 'sofonias', 'ageu', 'zacarias', 'malaquias')
NOMES = ('Oseias', 'Joel', 'Amós', 'Abdias', 'Jonas', 'Miqueias', 'Naum', 'Habacuc', 'Sofonias', 'Ageu', 'Zacarias', 'Malaquias')
SIGLA = ('Os', 'Jl', 'Am', 'Ab', 'Jn', 'Mq', 'Na', 'Hab', 'Sf', 'Ag', 'Zc', 'Ml')
NCAP = (14, 4, 9, 1, 4, 7, 3, 3, 3, 2, 14, 3)
M = [importlib.import_module(f'_{p}_comum') for p in PASTAS]
C = M[0]  # funções genéricas (baixar, cortar, ler, cc_linhas, romano…)
CHAVES = [(i, c) for i in range(12) for c in range(1, NCAP[i] + 1)]
REL = os.path.join(C.RAIZ, 'cache', 'doze', 'relatorios')
DOZE = os.path.join(C.RAIZ, 'cache', 'doze')


def rot(k):
    return f'{SIGLA[k[0]]} {k[1]}' if k else '-'


def achar(nome):
    return next(os.path.join(d, nome) for d in [DOZE, C.CACHE] + C.CACHES_OUTROS if os.path.exists(os.path.join(d, nome)))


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
    """{chave: n.º de trigramas distintos do texto exclusivos desse livro e capítulo na Nova Vulgata}."""
    if not _IX:
        d = collections.defaultdict(set)
        for i, m in enumerate(M):
            for c, t in m.vulgata_antiga().items():
                w = pal(t)
                for j in range(len(w) - 2):
                    d[tuple(w[j:j + 3])].add((i, c))
        _IX.update({g: next(iter(s)) for g, s in d.items() if len(s) == 1})
    w = pal(texto)
    return collections.Counter(_IX[g] for g in {tuple(w[j:j + 3]) for j in range(len(w) - 2)} if g in _IX)


def medir(texto, k):
    p = pontos(texto)
    if not p:
        return None, 0, 0
    dom = max(p, key=lambda x: (p[x], x == k))
    return dom, p[dom], p.get(k, 0)


ROM_OCR = str.maketrans({'l': 'I', '1': 'I', 'i': 'I', 'x': 'X', 'v': 'V', 'T': 'I', 'u': 'V', 'U': 'V'})
CAP_RE = re.compile(r'^\W*(?:C ?A ?P ?[VU]T|C ?A ?P)\W{0,4}([IVXLTivxlu1][IVXLTivxlu1 ]{0,10})\W{0,6}\w{0,4}\W{0,3}$')


def num_ocr(s):
    s = s.strip()
    if s.isdigit():
        return int(s)
    s = s.replace(' ', '').translate(ROM_OCR).upper()
    try:
        return C.romano(s)
    except KeyError:
        return None


def nv_de_vg(i, c):
    if NOMES[i] == 'Joel' and c == 3:
        return 4
    if NOMES[i] == 'Malaquias' and c == 4:
        return 3
    return c


def livro_de(s):
    s = (s or '').upper()
    for i, p in enumerate((r'OS', r'[IJ]O[EF]L', r'AM', r'ABD', r'[IJ]ON', r'MIC', r'NA', r'HAB|ABAC', r'SOPH', r'AGG', r'Z', r'MAL')):
        if re.match(p, s):
            return i
    return None


LIV_RX = r'(OSE|IOEL|JOEL|AMOS|ABD|ION|JON|MICH|MICII|NAH|HAB|ABAC|SOPH|AGG|ZACH|MAL)'
TIT_OCR = re.compile(r'^.{0,14}?(?:C ?[AÁ] ?[PF] ?(?:V ?T|U ?T|V ?[.,]|[.,])?)\W{1,4}([IVXLTl1 ]{1,8}?)\W{1,4}(?:IN )?' + LIV_RX, re.I)


def segmentar(L, a, b, passo, chaves, titulo=CAP_RE, bonus=25):
    """{chave: linha onde começa} em L[a:b] por programação dinâmica: a chave nunca recua (ordem da Vulgata);
    soma dos trigramas exclusivos, com bônus nos títulos CAP legíveis (número da Vulgata antiga)."""
    ini = list(range(a, b, passo))
    S, tit = [], {}
    for k, i in enumerate(ini):
        p = {c: min(v, 15) for c, v in pontos('\n'.join(L[i:min(i + passo, b)])).items()}
        if titulo:
            for j in range(i, min(i + passo, b)):
                m = titulo.match(L[j])
                n = num_ocr(m.group(1)) if m else None
                liv = livro_de(m.group(2)) if m and m.re.groups > 1 else None
                if n:
                    for ch in chaves:
                        if ch[1] == nv_de_vg(ch[0], n) and liv in (None, ch[0]):
                            p[ch] = p.get(ch, 0) + bonus
                            tit.setdefault((k, ch), j)
        S.append(p)
    n, m = len(S), len(chaves)
    dp = [S[0].get(c, 0) if j == 0 else -10 ** 9 for j, c in enumerate(chaves)]
    bp = []
    for k in range(1, n):
        novo, volta, best, arg = [], [], -10 ** 9, 0
        Sk = S[k]
        for j, c in enumerate(chaves):
            if dp[j] > best:
                best, arg = dp[j], j
            novo.append(best + Sk.get(c, 0))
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
        c = chaves[j]
        r.setdefault(c, tit.get((k, c), ini[k]))
    return r


def fatias(nome, r, A, B, folga=(20, 15), rotulo='o capítulo (fronteiras aproximadas, com folga)'):
    """{chave: [(texto, cobre)]} a partir de {chave: linha}; imprime os duvidosos."""
    L = linhas(nome)
    ks = sorted(r, key=lambda k: (r[k], k))
    por = {}
    for n, k in enumerate(ks):
        a, b = r[k], r[ks[n + 1]] if n + 1 < len(ks) else B
        a2, b2 = max(A, a - folga[0]), min(B, b + folga[1])
        por[k] = [(f'[linhas {a2 + 1}–{b2} de {nome}; fronteiras aproximadas]\n' + '\n'.join(L[a2:b2]), rotulo)]
        d = medir('\n'.join(L[a:b]), k)
        if d[0] != k or d[2] < 3:
            print(f'[{rot(k)}: l.{a}, {b - a} linhas, {rot(d[0])} {d[1]}×{d[2]}]', end=' ')
    print()
    return por


def fatias_fixas(por, nome, limites):
    L = linhas(nome)
    for k, (a, b) in limites.items():
        por[k] = [(f'[linhas {a + 1}–{b} de {nome}; fronteiras acertadas à mão]\n' + '\n'.join(L[a:b]), 'o capítulo (fronteiras pelos títulos no OCR)')]


def por_ocr(nome, A, B, titulo=CAP_RE, bonus=25, passo=25, folga=(20, 15), chaves=None):
    L = linhas(nome)
    chaves = chaves or CHAVES
    r = segmentar(L, A, B, passo, chaves, titulo=titulo, bonus=bonus)
    print('sem', [rot(k) for k in chaves if k not in r])
    return fatias(nome, r, A, B, folga)


# bordas Vulgata antiga → nossa numeração: (livro, cap da Vulgata) → (lema, nosso capítulo do que vem do lema em diante)
BORDAS = {
    (0, 1): (r'et\W+erit\W+numerus\W+filiorum', 2, 'Vg 1,10-11 = nosso 2,1-2'),
    (0, 11): (r'circumdedit\W+me\b', 12, 'Vg 11,12 = nosso 12,1'),
    (0, 13): (r'pere?at\W+samaria', 14, 'Vg 13,16 = nosso 14,1'),
    (1, 2): (r'effundam\W+(de\W+)?spiritu', 3, 'Vg 2,28-32 = nosso 3,1-5'),
    (4, 1): (r'pr(a|æ|e)paravit\W+dominus\W+piscem', 2, 'Vg 1,17 = nosso 2,1'),
    (6, 1): (r'ecce\W+super\W+montes\W+pedes', 2, 'Vg 1,15 = nosso 2,1'),
    (10, 1): (r'ecce\W+quat+uor\W+cornua|quat+uor\W+cornua\.\W+[—-]', 2, 'Vg 1,18-21 = nosso 2,1-4'),
}


def com_bordas(vg):
    """vg: {(i, capVg): [(texto, cobre)]} → ({(i, cap NV): [...]}, problemas). Parte o texto no lema da borda."""
    por, probs = {}, []
    for (i, c), v in sorted(vg.items()):
        b = BORDAS.get((i, c))
        if b:
            txt = '\n\n'.join(t for t, _ in v)
            cob = v[0][1]
            ms = [m for m in re.finditer(b[0], txt, flags=re.I) if m.start() > 0.25 * len(txt)]
            if ms:
                j = txt.rfind('\n', 0, ms[0].start()) + 1
                por.setdefault((i, c), []).append((txt[:j].rstrip(), cob + f' (sem {b[2]}, que vai no {b[1]})'))
                por.setdefault((i, b[1]), []).insert(0, (f'===== {b[2]} (do comentário ao cap. {c} da Vulgata) =====\n\n' + txt[j:].strip(), b[2]))
                continue
            probs.append(f'{SIGLA[i]} {c}: borda {b[2]} não achada; o trecho fica no {c}')
        por.setdefault((i, nv_de_vg(i, c)), []).extend(v)
    # Mq: Vg 5,1 («Nunc vastaberis») = NV 4,14; NV 5,1 = «Et tu Bethlehem»
    if (5, 5) in por:
        txt = '\n\n'.join(t for t, _ in por[(5, 5)])
        m = re.search(r'et\W+tu\W+beth?leh?em', txt, flags=re.I)
        if m and re.search(r'vastaberis', txt[:m.start()], flags=re.I):
            j = txt.rfind('\n', 0, m.start()) + 1
            por.setdefault((5, 4), []).append(('===== Vg 5,1 = nosso 4,14 (do comentário ao cap. 5 da Vulgata) =====\n\n' + txt[:j].rstrip(), 'Vg 5,1 = nosso 4,14'))
            por[(5, 5)] = [(txt[j:], por[(5, 5)][0][1])]
    return por, probs


def registrar(obra, autor, chaves, problemas):
    script = os.path.basename(sys.argv[0])
    os.makedirs(REL, exist_ok=True)
    pj = os.path.join(REL, 'achados-lat.json')
    d = json.load(open(pj, encoding='utf-8')) if os.path.exists(pj) else []
    d = [x for x in d if not (x['script'] == script and x['obra'] == f'{autor}, {obra}')]
    d.append({'script': script, 'obra': f'{autor}, {obra}', 'caps': [rot(k) for k in chaves],
              'arquivos': len(chaves), 'problemas': problemas})
    json.dump(d, open(pj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(os.path.join(REL, 'progresso-lat.md'), 'a', encoding='utf-8') as f:
        f.write(f'- {script}: {autor}, {len(chaves)} arquivos' + (f'; {"; ".join(problemas[:20])}' if problemas else '') + '\n')
    print(script, autor, f'{len(chaves)} caps', *problemas[:25], sep='\n  ')


def gravar(slug, autor, obra, por, edicao, fonte, nota=None, problemas=(), registro=True):
    """por: {(i, cap): [(corpo, cobre)]}."""
    probs, feitas = list(problemas), []
    for k in sorted(por):
        i, cap = k
        corpo = re.sub(r'\n{3,}', '\n\n', '\n\n'.join(t for t, _ in por[k] if t.strip()))
        if not corpo.strip():
            continue
        cob = '; '.join(dict.fromkeys(c for _, c in por[k]))
        dom, qd, qc = medir(corpo, k)
        if qc < 3:
            probs.append(f'{rot(k)}: sem medida ({qc}; dominante {rot(dom)} {qd})')
        elif dom != k:
            probs.append(f'{rot(k)}: dominante {rot(dom)} ({qd}×{qc})')
        m = M[i]
        m.gravar(cap, slug, f'{autor}, {obra}', {
            'Autor': autor, 'Obra': obra, 'Passagem': f'{NOMES[i]} {cap} (nossa numeração)', 'Edição': edicao, 'Fonte': fonte,
            'Cobre': cob, 'Oriental': 'não', 'Língua': 'la'}, corpo, nota=m.NUMERACAO + (('\n' + nota) if nota else ''))
        feitas.append(k)
    for m in M:
        m.finalizar()
    if registro:
        registrar(obra, autor, feitas, probs)
    return feitas, probs


def extras():
    """Junta pistas e ausentes deste script aos dos outros e regrava base/_pistas-lat.md e _ausentes-lat.md nos doze."""
    pj = os.path.join(REL, 'extras-lat.json')
    d = json.load(open(pj, encoding='utf-8')) if os.path.exists(pj) else {}
    d[os.path.basename(sys.argv[0])] = [[i, t, c, l] for i, m in enumerate(M) for (t, c, g), ls in m._extras.items() for l in ls]
    json.dump(d, open(pj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for i, m in enumerate(M):
        m._extras.clear()
        for ls in d.values():
            for j, t, c, l in ls:
                if j == i:
                    m._extras.setdefault((t, c, 'lat'), []).append(l)
        if m._extras:
            m.gravar_extras('lat')
