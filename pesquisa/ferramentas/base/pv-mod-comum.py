"""Módulo comum do grupo `mod` de Provérbios (não se roda sozinho): passagens de obras latinas do Corpus Corporum que citam ou comentam Provérbios.

    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import _proverbios_comum as C
    import importlib.util; _sp = importlib.util.spec_from_file_location('M', '.../pv-mod-comum.py'); M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)

- M.rodar(grupo, arquivo, titulo, autor, curto, obras, por_obra, ...): corta os parágrafos que citam Provérbios, por capítulo (1–42), em `base/<arquivo>.md`.
  Dois sinais: (1) citação de Migne «(Prov. VI, 9 et seq.)» (nota «N: (Prov. …)» ou entre parênteses no texto); (2) frase da Nova Vulgata de Provérbios
  (o parágrafo traz 7 palavras seguidas que só ocorrem num capítulo; C.indice). Sem palavras-chave.
  Numeração de Migne = Vulgata de Jerônimo = hebraico até 40,19; depois a Vulgata difere (hebr. 40,25–41,26 = Vg 40,20–41,25): o aviso vai na nota.
- M.registrar(...): grava achados-mod.json e progresso-mod.md em pesquisa/cache/jo/relatorios/.
"""
import glob, json, os, re, shutil, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C

OUTROS = os.path.join(C.RAIZ, 'cache')
CIT = re.compile(r'(?<![\w.])(?:Proverb|Prov|Parab)\.?\s*,?\s*(?:cap\.\s*)?([IVXL]+\b|\d+)\s*\.?\s*(?:,\s*(\d+))?')
NOTA_RE = re.compile(r'^\s*(_{5,}|\d+: \()')
NOTALIN = re.compile(r'^\s+(\d+): \(')
SEMCAPS = []


def garantir(idno):
    nome = f'cc_{idno}.txt'
    if not os.path.exists(C.caminho(nome)):
        for f in glob.glob(os.path.join(OUTROS, '*', nome)) + glob.glob(os.path.join(OUTROS, '*', '*', nome)):
            os.makedirs(C.CACHE, exist_ok=True)
            shutil.copy(f, C.caminho(nome))
            break
    if os.environ.get('PV_OFFLINE') and not (os.path.exists(C.caminho(nome)) and os.path.getsize(C.caminho(nome)) >= 500):
        raise RuntimeError('fora do cache e Corpus Corporum fora do ar')
    return C.cc_linhas(idno)


def num(s):
    s = s.strip()
    return int(s) if s.isdigit() else C.romano(s)


def chunk(L, i):
    a = i
    while a > 0 and L[a - 1].strip():
        a -= 1
    b = i
    while b + 1 < len(L) and L[b + 1].strip():
        b += 1
    j = b + 1
    while j < len(L) and not L[j].strip():
        j += 1
    if j < len(L) and NOTA_RE.match(L[j]):
        k = j
        while k + 1 < len(L) and L[k + 1].strip():
            k += 1
        b = k
    return a, b


def recorte(L, a, b, i, limite=3500):
    tam = sum(len(x) + 1 for x in L[a:b + 1])
    if tam <= limite:
        return a, b
    x, y, soma = i, i, len(L[i])
    while soma < limite and (x > a or y < b):
        if x > a:
            x -= 1
            soma += len(L[x]) + 1
        if y < b and soma < limite:
            y += 1
            soma += len(L[y]) + 1
    return x, y


def por_vulgata(blk):
    """(capítulo, linha) se o parágrafo traz 7 palavras seguidas (4 quadrigramas seguidos) só deste capítulo da NV de Provérbios."""
    idx = C.indice(4)
    palavras = []
    for k, x in enumerate(blk):
        if C.COL_RE.match(x.strip()):
            continue
        for w in C.norm(x):
            palavras.append((w, k))
    if len(palavras) < 7:
        return None
    ws = [w for w, _ in palavras]
    corrida, melhor, primeiro, cont = {}, {}, {}, {}
    for i in range(len(ws) - 3):
        cvs = idx.get(tuple(ws[i:i + 4]))
        caps = {c for c, v in cvs} if cvs else set()
        c = next(iter(caps)) if len(caps) == 1 else None
        for k in list(corrida):
            if k != c:
                corrida[k] = 0
        if c is not None:
            corrida[c] = corrida.get(c, 0) + 1
            melhor[c] = max(melhor.get(c, 0), corrida[c])
            cont[c] = cont.get(c, 0) + 1
            primeiro.setdefault(c, palavras[i][1])
    ok = [c for c in melhor if melhor[c] >= 4]
    if not ok:
        return None
    c = max(ok, key=lambda x: cont[x])
    return c, primeiro[c]


def achar(obras, por_obra=6, so_citacoes=False):
    """obras: {idno: (nome, vol)}. Devolve {cap: [(idno, a, b, via)]}."""
    out = {}
    for idno, (nome, vol) in obras.items():
        try:
            L = garantir(idno)
        except Exception as e:  # noqa
            print('  indisponível', idno, nome, str(e)[:60])
            continue
        achados = {}

        def add(cap, via, anc, pri):
            if cap not in C.CAPS:
                return
            a, b = chunk(L, anc)
            a, b = recorte(L, a, b, anc)
            achados.setdefault(cap, []).append((pri, a, b, via))

        for i, l in enumerate(L):
            nota = NOTALIN.match(l)
            if not nota:
                continue
            m = CIT.search(l)
            if not m:
                continue
            try:
                cap = num(m.group(1))
            except (KeyError, ValueError):
                continue
            k = nota.group(1)
            anc = next((j for j in range(i, max(0, i - 80), -1) if f'[{k}]' in L[j] and not NOTA_RE.match(L[j])), None)
            if anc is not None:
                add(cap, 'nota de Migne', anc, 0)
        i = 0
        while i < len(L):
            if not L[i].strip():
                i += 1
                continue
            j = i
            while j + 1 < len(L) and L[j + 1].strip():
                j += 1
            blk = L[i:j + 1]
            if not (NOTA_RE.match(blk[0]) or NOTALIN.match(blk[0])):
                txt = re.sub(r'\s+', ' ', re.sub(r'\[col\. \w+\]', ' ', ' '.join(x.strip() for x in blk)))
                got = False
                for m in CIT.finditer(txt):
                    try:
                        cap = num(m.group(1))
                    except (KeyError, ValueError):
                        SEMCAPS.append((nome, vol, C.ultima_col(L, i)))
                        continue
                    if cap in C.CAPS:
                        k = next((n for n, x in enumerate(blk) if CIT.search(x)), 0)
                        add(cap, 'citação no texto', i + k, 0)
                        got = True
                if not got and not so_citacoes:
                    r = por_vulgata(blk)
                    if r:
                        add(r[0], 'frase da Vulgata', i + r[1], 1)
            i = j + 1
        for cap, lst in achados.items():
            vistos, escolhidos = [], []
            for pri, a, b, via in sorted(lst):
                if any(not (b < x or a > y) for x, y in vistos):
                    continue
                vistos.append((a, b))
                escolhidos.append((a, b, via))
                if len(escolhidos) >= por_obra:
                    break
            for a, b, via in sorted(escolhidos):
                out.setdefault(cap, []).append((idno, a, b, via))
    return out


def rotulo_vol(v):
    if not v:
        return 'PL (volume no Corpus Corporum)'
    return f'PL {v}' if re.fullmatch(r'[\d–-]+', str(v)) else str(v)


def gravar_cap(cap, arquivo, titulo, autor, obras, trechos, nota_extra='', curto=None):
    partes, vols = [], set()
    for idno, a, b, via in sorted(trechos, key=lambda t: (t[0], t[1])):
        nome, vol = obras[idno]
        L = C.cc_linhas(idno)
        col = C.ultima_col(L, a)
        rot = f'{nome}, ' + rotulo_vol(vol) + (f', col. {col}' if col else '')
        vols.add(vol)
        partes.append(f'**[{curto or autor}, {rot}; achado por {via}]**\n\n' + C.cortar(L, a, b + 1))
    corpo = '\n\n'.join(partes)
    campos = {
        'Autor': autor,
        'Obra': 'passagens sobre Provérbios em: ' + '; '.join(sorted({obras[t[0]][0] for t in trechos})),
        'Passagem': f'Pr {cap}; {len(trechos)} trecho(s) (colunas da PL no rótulo de cada um)',
        'Edição': ' e '.join(rotulo_vol(v) for v in sorted(vols, key=str)) + ' (Migne, Patrologia Latina; texto do Corpus Corporum; as colunas estão no rótulo de cada trecho)',
        'Fonte': 'https://mlat.uzh.ch/ (Corpus Corporum, PL): idno ' + ', '.join(str(i) for i in sorted({t[0] for t in trechos})),
        'Cobre': f'Pr {cap}: só os parágrafos de outras obras em que cita ou comenta este capítulo (corte por citação de Migne ou frase da Vulgata: aproximado)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte APROXIMADO: cada trecho é o parágrafo em que o autor cita Provérbios (citação «(Prov. N, v)» de Migne ou frase da Vulgata), com as notas de Migne; '
            'o parágrafo pode tratar também de outros assuntos e a atribuição do capítulo pode errar. '
            'Numeração de Migne = Vulgata de Jerônimo = hebraico = nossa (Provérbios não difere). ' + nota_extra)
    C.gravar(cap, arquivo, titulo, campos, corpo, nota)
    return len(corpo)


def rodar(grupo, arquivo, titulo, autor, curto, obras, por_obra=4, nota_extra='', cap_pistas=None, so_citacoes=False):
    res = achar(obras, por_obra=por_obra, so_citacoes=so_citacoes)
    obras = {k: v for k, v in obras.items()}
    n, tot = 0, 0
    for cap in C.CAPS:
        tr = res.get(cap)
        if not tr:
            C.ausente(cap, grupo, f'{curto}: nenhuma passagem localizada sobre Pr {cap} nas obras varridas (citação de Migne ou frase da Vulgata).')
            continue
        kb = gravar_cap(cap, arquivo, titulo, autor, obras, tr, curto=curto, nota_extra=nota_extra)
        n += 1
        tot += len(tr)
        print(f'Pr {cap:2d}: {len(tr)} trecho(s) {kb // 1024} KB')
    if SEMCAPS:
        vistos = list(dict.fromkeys(SEMCAPS))
        C.pista(1, grupo, f'{curto}: citações «Prov.» SEM capítulo legível (conferir): ' + '; '.join(f'{x}, PL {v}' + (f', col. {c}' if c else '') for x, v, c in vistos[:12]) + (f' (+{len(vistos) - 12})' if len(vistos) > 12 else ''))
    for cap, linha in (cap_pistas or {}).items():
        C.pista(cap, grupo, linha)
    C.gravar_extras(grupo)
    C.finalizar()
    print(n, 'arquivos;', tot, 'trechos')
    registrar(grupo, titulo, [c for c in C.CAPS if res.get(c)], f'{n} arquivos em {n} caps; {tot} trechos; corte APROXIMADO (citação de Migne e frase da Vulgata), ruído provável')
    return n


def registrar(script, obra, caps, problemas, arquivos=None):
    d = os.path.join(C.CACHE, 'relatorios')
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, 'achados-mod.json')
    L = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []
    L = [x for x in L if x.get('script') != script]
    L.append({'script': script, 'obra': obra, 'caps': caps, 'arquivos': arquivos if arquivos is not None else len(caps), 'problemas': problemas})
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(L, f, ensure_ascii=False, indent=1)
    q = os.path.join(d, 'progresso-mod.md')
    ls = open(q, encoding='utf-8').read().split('\n') if os.path.exists(q) else []
    ls = [x for x in ls if x and not x.startswith(f'- {script}:')]
    ls.append(f'- {script}: caps {caps}; {problemas}')
    with open(q, 'w', encoding='utf-8') as f:
        f.write('\n'.join(ls) + '\n')
