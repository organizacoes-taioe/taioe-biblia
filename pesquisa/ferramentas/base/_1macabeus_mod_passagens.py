"""Auxiliar do grupo `mod` (I Macabeus): passagens de obras latinas que citam ou narram I Macabeus, cortadas por parágrafo, por capítulo (1–16).

Adaptado de _judite_mod_passagens.py. Três sinais, do mais ao menos seguro:
(1) citações de Migne «(I Machab. IV, 36)» (nota «N: (I Mach. …)», que aponta o parágrafo da chamada [N], ou entre parênteses no texto). «II/III Mach.» não entram (2 Mc, 3 Mc);
(2) frase da Vulgata: o parágrafo traz ao menos 4 sequências de 4 palavras que só ocorrem num capítulo da Nova Vulgata de I Macabeus (C.vulgata; APROXIMADO);
(3) palavras-chave por capítulo (REGRAS): cada regra exige DOIS sinais (nome distintivo + palavra do contexto); o que resume o livro inteiro vai ao cap. 1.
Falsos positivos: os «Macabeus» dos Padres são quase sempre os sete irmãos mártires e Eleazar (2 Mc 6–7): EXCL2 descarta o parágrafo (e o conta como pista «é de 2 Mc»),
a menos que traga também um sinal inconfundível de 1 Mc (FORTE). Numeração de Migne = Vulgata (os capítulos coincidem). Corte: o parágrafo, até ~3500 caracteres em volta do achado.
"""
import glob, json, os, re, shutil
import _1macabeus_comum as C

CIT = re.compile(r'(?<![\w.])(?:I|1|Primo|Prim\.?)\s*\.?\s*(?:Machabaeorum|Machabaeor|Machab|Mach|Macch|Macc|Mac)\.?\s*,?\s*(?:lib\.\s*)?(?:cap\.\s*)?([IVXL]+\b|\d+)\s*\.?\s*(?:,\s*(\d+))?')
CIT2 = re.compile(r'(?<![\w.])(?:II|III|IV|2|3|4)\s*\.?\s*(?:Machabaeorum|Machab|Mach|Macch|Macc|Mac)\b')
NOTA_RE = re.compile(r'^\s*(_{5,}|\d+: \()')
NOTALIN = re.compile(r'^\s+(\d+): \(')
OUTROS = os.path.join(C.RAIZ, 'cache')
DESC2 = []  # (nome, vol, col) parágrafos descartados por serem de 2 Mc
DESC2N = [0]
SEMCAPS = []  # citações «I Mach.» sem capítulo legível


def garantir(idno):
    """Põe cc_<idno>.txt no cache (copia de outro cache, se houver; senão baixa) e devolve as linhas."""
    nome = f'cc_{idno}.txt'
    if not os.path.exists(C.caminho(nome)):
        for f in glob.glob(os.path.join(OUTROS, '*', nome)) + glob.glob(os.path.join(OUTROS, '*', '*', nome)):
            os.makedirs(C.CACHE, exist_ok=True)
            shutil.copy(f, C.caminho(nome))
            break
    return C.cc_linhas(idno)


def num(s):
    s = s.strip()
    return int(s) if s.isdigit() else C.romano(s)


def N(s):
    """Texto normalizado para as regras: sem acento, minúsculo, j→i, v→u, ligaduras."""
    s = s.replace('æ', 'ae').replace('Æ', 'Ae').replace('œ', 'oe').replace('ǽ', 'ae')
    return C.norm_lat(s)


# sinais inconfundíveis de I Macabeus (salvam o parágrafo da EXCL2)
CANON = re.compile(r'libr\w+ machabae\w+|machabae\w+ (?:primum |primus |secundus )?libr|primus? (?:liber )?machab|machab\w+ primus')
ESTRITO2 = re.compile(r'razi[aeo]s?|raxi[ao]|pro mortuis|sacrificium .{0,50}mortu|septem (?:fratr|filii|machab|martyr)|mater machab|machabaeorum mater|heliodor|nonagenar|porcin|suill')
FORTE = re.compile(r'elephant|mathathi|mattathi|matathi|asmonae|alcim\w+|bacchid|sidetes|tryphon|epiphanes|antioch\w+ epiphan|iudas machab|iudae machab|simon\w* machab|ionath\w* machab|'
                   r'bethsur|emmaus|ammaus|gorgias')
EXCL2 = re.compile(r'septem (?:fratr|filii|machab|martyr)|mater machab|machabaeorum mater|mater septem|eleazar\w* .{0,300}(?:porcin|suill|nonagenar|nonaginta|carnes? porci)|heliodor|'
                   r'(?:sanct\w+|martyr\w+|passio|passionem|festiuit\w+|natalis|natale) .{0,40}machab|machab\w+ .{0,40}(?:martyr|passi|passio|supplici|tormenta|cruciat)|razi[aeo]s?|'
                   r'septem machab|machabaeor\w+ (?:martyr|passio)|machabaeis? .{0,60}(?:martyr|passi)')
CTX = re.compile(r'machab|iudae?\b|iudas|ionath|simon\b|antioch|mathath|mattath|asmon|demetri|alexandr|seleuc|ptolem')

# palavras-chave: (cap, [regex, regex…]) todas devem casar no parágrafo normalizado (minúsculo, i/u). A primeira regra que casar vale; do mais específico ao mais genérico.
REGRAS = [
    (16, [r'hyrcan|cendebae|docus|dochus|ptolemae\w+ .{0,80}(?:abub|abobi|socer|iericho|doch)', r'machab|simon|ioann|ionath|iudas']),
    (15, [r'sidetes|athenobi\w+|antiochus filius demetri', r'antiochus|simon|ionath|iudas|machab|asmon']),
    (15, [r'lucius consul|lucius .{0,20}consul', r'iudas|machab|simon|roman']),
    (14, [r'tabul\w+ aere\w+|sub (?:uite|ficu\w*) .{0,40}(?:sua|suam)|donec surgat propheta', r'simon|machab|asmon|iudas']),
    (13, [r'iugum gentium|ablatum est iugum|gazara|pyramid\w+', r'simon|machab|ionath|iudas|mathath']),
    (13, [r'simon\w*', r'machab|asmon|ionath|mathath', r'sepulcr|arce|arcem|palm|pontific|dux|princeps|frat\w+ eius']),
    (12, [r'lacedaemon\w*|spartiat\w*|areus', r'ionath|onias|stirpe abraham|ex genere abraham']),
    (11, [r'tryphon\w*', r'machab|ionath|demetri|antiochus']),
    (11, [r'duo diademata|ptolemae\w+ .{0,100}cleopatr', r'ionath|machab|balas|demetri']),
    (10, [r'balas', r'alexandr|demetri|ionath|machab|iudas']),
    (10, [r'(?:ionath\w+|machab\w+) .{0,120}(?:summ\w+ sacerdot\w+|purpur\w+|corona\w* aure\w+|pontific\w+ summ\w+)|(?:summ\w+ sacerdot\w+|purpur\w+) .{0,120}(?:ionath\w+|machab\w+)', r'alexandr|demetri|antiochus|regi|rex']),
    (9, [r'laisa|eleasa|bacchid\w+|medaba|iambri|quomodo cecidit potens|absit ut faciamus (?:uerbum|hoc)', r'machab|iudas|ionath|simon']),
    (9, [r'ionath\w+', r'bacchid|iordan\w+ .{0,80}(?:machab|iudas)|machab\w+ .{0,100}ionath|iudas .{0,80}ionath\w+ .{0,80}simon']),
    (8, [r'roman\w+', r'machab|iudas (?:machab|dux)|eupolem', r'foeder\w+|amiciti\w+|societat\w+|pact\w+|curia\w*|senat\w+']),
    (7, [r'alcim\w+|bacchid\w+', r'iudas|machab|demetri|sacerdot|aseid|assid']),
    (7, [r'nicanor\w*', r'machab|iudas (?:machab|dux)|demetri|adasa|adarsa|caphar|manum']),
    (6, [r'eleazar\w*.{0,400}elephant|elephant\w*.{0,400}eleazar', r'.']),
    (6, [r'elephant\w*', r'machab|eupator|bethzachar|sanguin\w+ (?:uuae|moror)|antiochus eupator']),
    (6, [r'eupator|elymaid\w*|elimaid\w*|bethzachar\w*|bethzacar\w*', r'machab|antiochus|iudas|lysias|philipp']),
    (5, [r'galaad|carnaim|ephron|iamnia|gaza\b|timothe\w+', r'machab|iudas (?:machab|dux)|simon\w* .{0,60}galilae']),
    (4, [r'emmaus|ammaus|bethsur\w*|encaeni\w+|enceni\w+|dedicatio\w* altaris|purificati\w+ (?:templi|sanctorum)|mundau\w+ sancta|altare nouum', r'machab|iudas (?:machab|dux|et fratres)|gorgias|lysias|antiochus|asmon']),
    (3, [r'apolloni\w+|seron\b|gorgias|lysias|bethoron', r'machab|iudas (?:machab|dux|et fratres)|antiochus|asmon']),
    (3, [r'similis (?:factus )?(?:est )?(?:leon\w+|catulo)|catulo leonis', r'iudas|machab']),
    (2, [r'mathathi\w*|mattathi\w*|matathi\w*|modin\w*|modim', r'machab|antiochus|zel\w+|sabbat\w*|phinees|gentil\w+|legem|filii? (?:eius|sui)|iudas|simon']),
    (2, [r'zel\w+', r'phinees|phinehes', r'machab|mathathi|mattathi|antiochus']),
    (2, [r'sabbat\w*', r'machab|mathathi|mattathi|asid|assid', r'pugn\w+|bell\w+|occis\w+|mort\w+']),
    (1, [r'epiphanes|antioch\w+ epiphan\w*|epiphan\w+ antioch\w+|antiochus illustris|antiochus .{0,60}(?:persecut|templ\w+ .{0,40}polluit|abominati\w+|idol\w+ .{0,30}(?:in templo|posuit))', r'iudas|machab|templ|ierusalem|hierosolym|abominati|daniel|lege']),
    (1, [r'abominati\w+ desolationis|idolum desolationis', r'antiochus|machab|epiphan']),
    (1, [r'(?:iudas|simon|ionath\w*|mathath\w*)\W{1,4}(?:qui et )?(?:cognomin\w+ )?machab\w+|machabaeus|machabaei (?:duces|principes|frat)|frat\w+ machab\w+|asmonae\w+|libr\w+ machabae\w+|machabae\w+ (?:primum |primus |secundus )?libr\w+|primus? (?:liber )?machab\w+|machab\w+ primus|machab\w+ (?:historia|historiae|gesta|bella)', r'.']),
]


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


JAN = 1200  # raio (caracteres) em que os sinais de uma regra têm de aparecer juntos


def preparar(blk):
    """(texto normalizado do parágrafo, [início de cada linha no texto]) sem as marcas de coluna."""
    partes, ini, pos = [], [], 0
    for x in blk:
        if C.COL_RE.match(x.strip()):
            ini.append(pos)
            continue
        s = N(x.strip()) + ' '
        ini.append(pos)
        partes.append(s)
        pos += len(s)
    return ''.join(partes), ini


def linha_de(ini, pos):
    k = 0
    for n, s in enumerate(ini):
        if s <= pos:
            k = n
        else:
            break
    return k


def por_vulgata(blk):
    """(capítulo, linha) cujas sequências de 4 palavras (exclusivas de um só capítulo da Nova Vulgata) aparecem em ≥4 no parágrafo, ou None."""
    idx = C.indice(4)
    cont, primeiro = {}, {}
    for k, x in enumerate(blk):
        pass
    palavras = []  # (palavra, linha)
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
    ok = [c for c in melhor if melhor[c] >= 4]  # 7 palavras seguidas só deste capítulo
    if not ok:
        return None
    c = max(ok, key=lambda x: cont[x])
    return c, primeiro[c]


def regra(blk, regras):
    """(capítulo ou '2mc', linha) pela primeira regra cujos sinais aparecem todos numa janela de ±JAN caracteres; None se nada."""
    nt, ini = preparar(blk)
    for cap, pads in regras:
        for m in re.finditer(pads[0], nt):
            lo, hi = max(0, m.start() - JAN), m.end() + JAN
            win = nt[lo:hi]
            if all(re.search(p, win) for p in pads[1:]):
                if EXCL2.search(win) and not (FORTE.search(win) or (CANON.search(win) and not ESTRITO2.search(win))):
                    return '2mc', linha_de(ini, m.start())
                if ESTRITO2.search(win) and not FORTE.search(win) and cap == 1:
                    return '2mc', linha_de(ini, m.start())
                return cap, linha_de(ini, m.start())
    return None


def achar(obras, regras, por_obra=6, so_citacoes=False, vulgata=True):
    """obras: {idno: (nome, vol)}. Devolve {cap: [(idno, a, b, via)]}."""
    out = {}
    for idno, (nome, vol) in obras.items():
        L = garantir(idno)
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
                    r = por_vulgata(blk) if vulgata else None
                    via = 'frase da Vulgata'
                    if r is None:
                        r, via = regra(blk, regras), 'palavra-chave'
                    if r:
                        cap, k = r
                        if cap == '2mc':
                            DESC2N[0] += 1
                            DESC2.append((nome, vol, C.ultima_col(L, i + k)))
                        else:
                            add(cap, via, i + k, 1 if via == 'frase da Vulgata' else 2)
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
    """'PL 25' para volume numérico ou faixa; o texto como está se for edição moderna (CSEL…); 'PL' se o volume não consta."""
    if not v:
        return 'PL (volume no Corpus Corporum)'
    return f'PL {v}' if re.fullmatch(r'[\d–-]+', str(v)) else str(v)


def gravar_cap(cap, arquivo, titulo, autor, obras, trechos, extra_cob='', nota_extra='', curto=None):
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
        'Obra': 'passagens sobre I Macabeus em: ' + '; '.join(sorted({obras[t[0]][0] for t in trechos})),
        'Passagem': f'1 Mc {cap}; {len(trechos)} trecho(s) (colunas da PL no rótulo de cada um)',
        'Edição': ' e '.join(rotulo_vol(v) for v in sorted(vols, key=str)) + ' (Migne, Patrologia Latina; texto do Corpus Corporum; as colunas estão no rótulo de cada trecho)',
        'Fonte': 'https://mlat.uzh.ch/ (Corpus Corporum, PL): idno ' + ', '.join(str(i) for i in sorted({t[0] for t in trechos})),
        'Cobre': f'1 Mc {cap}: só os parágrafos de outras obras em que cita ou narra este capítulo (corte por citação de Migne, frase da Vulgata ou palavra-chave: aproximado)' + extra_cob,
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte APROXIMADO: cada trecho é o parágrafo em que o autor cita ou narra I Macabeus (citação «(I Machab. N, v)», frase da Vulgata ou palavras-chave com dois sinais), com as notas de Migne; '
            'o parágrafo pode tratar também de outros assuntos e a atribuição do capítulo pode errar (o que resume o livro inteiro vai ao capítulo 1); '
            'os «Macabeus» dos Padres são quase sempre os sete irmãos e Eleazar de 2 Mc 6–7 (descartados quando não há sinal de 1 Mc); '
            'numeração de Migne = Vulgata (os capítulos coincidem; o versículo pode diferir de um ou dois). ' + nota_extra)
    C.gravar(cap, arquivo, titulo, campos, corpo, nota)
    return len(corpo)


def rodar(grupo, arquivo, titulo, autor, curto, obras, por_obra=4, nota_extra='', regras=None, cap_pistas=None, so_citacoes=False):
    """Corta as passagens de `obras` e grava `arquivo` em cada capítulo achado; ausentes nos demais."""
    res = achar(obras, regras or REGRAS, por_obra=por_obra, so_citacoes=so_citacoes)
    n, tot = 0, 0
    for cap in C.CAPS:
        tr = res.get(cap)
        if not tr:
            C.ausente(cap, grupo, f'{curto}: nenhuma passagem localizada sobre 1 Mc {cap} nas obras varridas (citação de Migne, frase da Vulgata ou palavra-chave).')
            continue
        kb = gravar_cap(cap, arquivo, titulo, autor, obras, tr, curto=curto, nota_extra=nota_extra)
        n += 1
        tot += len(tr)
        print(f'1 Mc {cap:2d}: {len(tr)} trecho(s) {kb // 1024} KB')
    if SEMCAPS:
        vistos = list(dict.fromkeys(SEMCAPS))
        C.pista(1, grupo, f'{curto}: citações «I Mach.» SEM capítulo legível (conferir): ' + '; '.join(f'{x}, PL {v}' + (f', col. {c}' if c else '') for x, v, c in vistos[:12]) + (f' (+{len(vistos) - 12})' if len(vistos) > 12 else ''))
    if DESC2:
        vistos = list(dict.fromkeys(DESC2))
        C.pista(1, grupo, f'{curto}: {len(DESC2)} parágrafo(s) sobre «Macabeus» descartados por serem de 2 Mc (os sete irmãos, Eleazar, mãe; NÃO é I Macabeus), p. ex.: ' + '; '.join(f'{x}, PL {v}' + (f', col. {c}' if c else '') for x, v, c in vistos[:8]) + (f' (+{len(vistos) - 8})' if len(vistos) > 8 else ''))
    for cap, linha in (cap_pistas or {}).items():
        C.pista(cap, grupo, linha)
    C.gravar_extras(grupo)
    C.finalizar()
    print(n, 'arquivos;', tot, 'trechos;', DESC2N[0], 'parágrafos de 2 Mc descartados')
    registrar(grupo, titulo, [c for c in C.CAPS if res.get(c)], f'{n} arquivos em {n} caps; {tot} trechos; {DESC2N[0]} de 2 Mc descartados; palavra-chave APROXIMADA, ruído provável')
    return n


def registrar(script, obra, caps, problemas, arquivos=None):
    """Mantém cache/1macabeus/relatorios/achados-mod.json (uma entrada por script, regravada) e uma linha em progresso-mod.md."""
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
