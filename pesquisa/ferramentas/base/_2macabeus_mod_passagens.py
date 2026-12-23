"""Auxiliar do grupo `mod` (II Macabeus): passagens de obras latinas que citam ou narram II Macabeus, cortadas por parágrafo, por capítulo (1–15).

Adaptado de _judite_mod_passagens.py. Três sinais, do mais ao menos seguro:
(1) citações de Migne «(II Machab. IV, 36)» (nota «N: (II Mach. …)», que aponta o parágrafo da chamada [N], ou entre parênteses no texto). «I», «III» e «IV Mach.» não entram;
(2) frase da Vulgata: o parágrafo traz ao menos 4 sequências de 4 palavras que só ocorrem num capítulo da Nova Vulgata de II Macabeus (C.vulgata; APROXIMADO);
(3) palavras-chave por capítulo (REGRAS): cada regra exige DOIS sinais (nome distintivo + palavra do contexto); o que resume o livro inteiro vai ao cap. 1.
Falsos positivos: os «Macabeus» dos Padres são quase sempre os sete irmãos mártires e Eleazar (2 Mc 6–7): aqui são o alvo (cap. 7, ou 6 se Eleazar). O inverso: EXCL1 manda à pista o parágrafo com sinais de 1 Mc (Matatias, elefantes, Báquides…),
a menos que traga também um sinal inconfundível de 2 Mc (ESTRITO2). Numeração de Migne = Vulgata (os capítulos coincidem). Corte: o parágrafo, até ~3500 caracteres em volta do achado.
"""
import glob, json, os, re, shutil
import _2macabeus_comum as C

CIT = re.compile(r'(?<![\w.])(?:II|2|Secundo|Sec\.?)\s*\.?\s*(?:Machabaeorum|Machabaeor|Machab|Mach|Macch|Macc|Mac)\.?\s*,?\s*(?:lib\.\s*)?(?:cap\.\s*)?([IVXL]+\b|\d+)\s*\.?\s*(?:,\s*(\d+))?')
CIT2 = re.compile(r'(?<![\w.])(?:I|1|III|3|IV|4)\s*\.?\s*(?:Machabaeorum|Machab|Mach|Macch|Macc|Mac)\b')
NOTA_RE = re.compile(r'^\s*(_{5,}|\d+: \()')
NOTALIN = re.compile(r'^\s+(\d+): \(')
OUTROS = os.path.join(C.RAIZ, 'cache')
DESC1 = []  # (nome, vol, col) parágrafos descartados por serem de 2 Mc
DESC1N = [0]
GRUPO_REL = 'mod'
SEMCAPS = []  # citações «II Mach.» sem capítulo legível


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


# sinais inconfundíveis de III Macabeus (salvam o parágrafo da EXCL1)
ESTRITO2 = re.compile(r'\brazi[aeo]s?\b|\braxi[ao]|pro mortuis|pro defunctis|sacrificium .{0,50}mortu|septem (?:fratr|filii|machab|martyr)|mater machab|machabaeorum mater|heliodor|nonagenar|porcin|suill|\bonias\b|ieremias .{0,200}arca|arca\w* .{0,200}ieremias|caput nicanoris|ex nihilo|ex non exstantibus')
# sinais de II Macabeus: o parágrafo vai à pista (é de 2 Mc), salvo se tiver também ESTRITO2
EXCL1 = re.compile(r'mathathi|mattathi|matathi|asmonae|elephant|bacchid|tryphon|sidetes|hyrcan|simon\w* machab|ionath\w* machab|alcim\w+ .{0,100}bacchid|cendebae|libr\w+ primus machab|primus liber machab|primo machab')
CTX = re.compile(r'machab|iudae?\b|iudas|nicanor|antioch|lysias|timothe|gorgias|eleazar|\bonias\b|ieremias|razi')

# palavras-chave: (cap, [regex, regex…]) todas devem casar no parágrafo normalizado (minúsculo, i/u). A primeira regra que casar vale; do mais específico ao mais genérico.
REGRAS = [
    (15, [r'caput nicanoris|gladi\w+ aure\w+|\bonias\b .{0,300}ieremias|ieremias .{0,300}\bonias\b|qui multum orat pro populo|fratrum amator', r'.']),
    (15, [r'nicanor\w*', r'sabbat|somnium|iudas|machab|caput|manum|adar|templ']),
    (14, [r'\brazi[aeo]s?\b|\braxi[ao]|pater iudaeorum', r'.']),
    (14, [r'alcim\w+ .{0,300}nicanor|nicanor\w* .{0,300}alcim\w+|demetri\w+ .{0,200}nicanor', r'iudas|machab|sacerdot|pontif']),
    (13, [r'menelau\w+ .{0,300}(?:cinere|turri|beroea|rex|antioch)|(?:cinere|turri).{0,300}menelau\w+', r'.']),
    (12, [r'(?:sacrific\w+|orat\w+|oblation\w+|preces|exorar\w+|offer\w+).{0,150}(?:mortu\w+|defunct\w+)|(?:mortu\w+|defunct\w+).{0,150}(?:sacrific\w+|orat\w+|oblation\w+|preces|exorar\w+)', r'machab|iudas|duodecim milia|donaria|peccat\w+ mortu|purgat|ignis']),
    (12, [r'duodecim milia drachmas|sancta et salubris|exorare pro defunctis|sancta ac salubris', r'.']),
    (11, [r'lysias', r'iudae|iudas|machab|epistol|pax|pace']),
    (10, [r'purificat\w+ .{0,60}templ\w+|encaeni\w+|thyrsos', r'machab|iudas|gorgias|antiochus eupator|timothe']),
    (9, [r'antioch\w+ .{0,300}(?:uermib\w*|uermes|foetor|curru|persepol\w*|ecbatan\w*|dolore uiscerum|ruina)|(?:uermib\w*|uermes|foetor|persepol\w*|ecbatan\w*) .{0,300}antioch\w+', r'.']),
    (9, [r'antioch\w+', r'(?:morte|mortuus|mori|interit\w+|poenit\w+|supplic\w+) .{0,100}(?:miser|dolor|uermib|plag|uiscer|flagell)|plag\w+ .{0,40}insanabil']),
    (8, [r'nicanor\w*|gorgias|timothe\w+', r'mancipia|sabbat|callisthen|bacchid|omnipotens deus|iudas|machab']),
    (7, [r'ex nihilo|ex non exstantibus|ex non existentibus|non ex aliqua materia', r'mater|machab|fili|septem|caelum et terram|coelum et terram|intuere|aspice']),
    (7, [r'(?:caelum|coelum) et terram .{0,200}(?:aspice\w*|intuere|respice\w*)|(?:aspice\w*|intuere|respice\w*) .{0,200}(?:caelum|coelum) et terram', r'mater|machab|fili|fecit|nihilo']),
    (7, [r'septem (?:fratr|filii|machab|martyr|puer|iuuen|germ)\w*|mater machab\w+|machabaeorum mater|mater septem|septem machab\w+|mater .{0,60}septem .{0,40}(?:fili|martyr)', r'.']),
    (7, [r'machab\w+', r'martyr\w*|passi\w*|passio\w*|festiuit\w+|natalis|natale|supplici\w+|tormenta|cruciat\w+|mater|corona|natiuitat\w+|ungul\w+|lingua|flagell\w+|sartagin\w+|caldari\w+|ardent\w+']),
    (7, [r'fratres? .{0,60}(?:martyr|passi|supplici).{0,100}mater|mater .{0,100}(?:filio|filios) .{0,100}(?:cohortat|hortat|exhortat|adhortat|confort)', r'machab|septem|antioch|rex']),
    (6, [r'eleazar\w*', r'porcin|suill|nonagenar|nonaginta|carn\w+ (?:porci|illicit|uetit)|simulat\w+|senex|senect\w+|scrib\w+|tormenta|exemplum|ficti|fictam']),
    (6, [r'senex .{0,100}(?:porcin|suill|carn\w+ (?:porci|illicit)|manducar\w+)', r'.']),
    (5, [r'non propter locum gentem|propter gentem locum|gentem .{0,40}non propter locum|non gentem propter locum', r'.']),
    (5, [r'iason\w* .{0,300}(?:fugi\w+|ierusalem|ephebi\w*|expuls\w+)|equites .{0,80}aere', r'antioch|templ|menelau|ierusalem']),
    (4, [r'iason\w*|menelau\w*|lysimach\w*|andronic\w*', r'gymnasi\w+|petaso|ephebi\w+|sacerdoti\w+ |pontific\w+|\bonias\b|simon|templ|aur\w+ uas\w*']),
    (3, [r'heliodor\w*|apolloni\w+ .{0,200}aerari\w+', r'.']),
    (3, [r'\bonias\b', r'sacerdot|simon|templ|depos\w+|uidu\w+|pupill\w+|seleuc']),
    (2, [r'ieremias|hieremias|ieremiae|hieremiae', r'speluncam|mont\w+ nebo|arcam testamenti|arcam foederis|tabernaculum et arcam|altare incens\w*|ignem (?:sacrum|altaris)']),
    (2, [r'quinque libris|iason\w* cyren\w+|breuiare|breuiat\w+ .{0,80}(?:iason|libros|libris)|epitom\w+', r'machab|iason|iudas|libr']),
    (1, [r'nephthar|nephi\b|scenopegi\w+ .{0,100}(?:mensis casleu|casleu)|(?:ignis|ignem) .{0,100}aqua crassa|aqua crassa', r'.']),
    (1, [r'epistol\w+ .{0,80}(?:fratribus|iudaeis) .{0,80}aegypt\w+|iudaei qui in aegypto', r'machab|iudas|templ|ierusalem']),
    (1, [r'libr\w+ (?:secundus )?machabae\w+ secund\w+|secundus libr\w+ machabae\w+|(?:ii|2) machab\w+ libr\w+|machabaeorum libr\w+ secund\w+|machabaeorum libr\w+', r'canon\w*|receptus|recipit|non recipit|apocryph\w+|autentic\w+|authentic\w+|extra canonem|hebraeos? non|deuterocanon\w+']),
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
    """(capítulo ou '1mc', linha) pela primeira regra cujos sinais aparecem todos numa janela de ±JAN caracteres; None se nada."""
    nt, ini = preparar(blk)
    for cap, pads in regras:
        for m in re.finditer(pads[0], nt):
            lo, hi = max(0, m.start() - JAN), m.end() + JAN
            win = nt[lo:hi]
            if all(re.search(p, win) for p in pads[1:]):
                if EXCL1.search(win) and not ESTRITO2.search(win):
                    return '1mc', linha_de(ini, m.start())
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
                        if cap == '1mc':
                            DESC1N[0] += 1
                            DESC1.append((nome, vol, C.ultima_col(L, i + k)))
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
        'Obra': 'passagens sobre II Macabeus em: ' + '; '.join(sorted({obras[t[0]][0] for t in trechos})),
        'Passagem': f'2 Mc {cap}; {len(trechos)} trecho(s) (colunas da PL no rótulo de cada um)',
        'Edição': ' e '.join(rotulo_vol(v) for v in sorted(vols, key=str)) + ' (Migne, Patrologia Latina; texto do Corpus Corporum; as colunas estão no rótulo de cada trecho)',
        'Fonte': 'https://mlat.uzh.ch/ (Corpus Corporum, PL): idno ' + ', '.join(str(i) for i in sorted({t[0] for t in trechos})),
        'Cobre': f'2 Mc {cap}: só os parágrafos de outras obras em que cita ou narra este capítulo (corte por citação de Migne, frase da Vulgata ou palavra-chave: aproximado)' + extra_cob,
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte APROXIMADO: cada trecho é o parágrafo em que o autor cita ou narra II Macabeus (citação «(II Machab. N, v)», frase da Vulgata ou palavras-chave com dois sinais), com as notas de Migne; '
            'o parágrafo pode tratar também de outros assuntos e a atribuição do capítulo pode errar (o que resume o livro inteiro vai ao capítulo 1); '
            'os «Macabeus» dos Padres são quase sempre os sete irmãos e Eleazar de 2 Mc 6–7 (descartados quando não há sinal de 2 Mc); '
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
            C.ausente(cap, grupo, f'{curto}: nenhuma passagem localizada sobre 2 Mc {cap} nas obras varridas (citação de Migne, frase da Vulgata ou palavra-chave).')
            continue
        kb = gravar_cap(cap, arquivo, titulo, autor, obras, tr, curto=curto, nota_extra=nota_extra)
        n += 1
        tot += len(tr)
        print(f'2 Mc {cap:2d}: {len(tr)} trecho(s) {kb // 1024} KB')
    if SEMCAPS:
        vistos = list(dict.fromkeys(SEMCAPS))
        C.pista(1, grupo, f'{curto}: citações «II Mach.» SEM capítulo legível (conferir): ' + '; '.join(f'{x}, PL {v}' + (f', col. {c}' if c else '') for x, v, c in vistos[:12]) + (f' (+{len(vistos) - 12})' if len(vistos) > 12 else ''))
    if DESC1:
        vistos = list(dict.fromkeys(DESC1))
        C.pista(1, grupo, f'{curto}: {len(DESC1)} parágrafo(s) sobre «Macabeus» descartados por serem de 1 Mc (Matatias, Judas, Jônatas, Simão, elefantes…; NÃO é II Macabeus), p. ex.: ' + '; '.join(f'{x}, PL {v}' + (f', col. {c}' if c else '') for x, v, c in vistos[:8]) + (f' (+{len(vistos) - 8})' if len(vistos) > 8 else ''))
    for cap, linha in (cap_pistas or {}).items():
        C.pista(cap, grupo, linha)
    C.gravar_extras(grupo)
    C.finalizar()
    print(n, 'arquivos;', tot, 'trechos;', DESC1N[0], 'parágrafos de 1 Mc descartados (pista)')
    registrar(grupo, titulo, [c for c in C.CAPS if res.get(c)], f'{n} arquivos em {n} caps; {tot} trechos; {DESC1N[0]} de 1 Mc descartados (pista); palavra-chave APROXIMADA, ruído provável')
    return n


def registrar(script, obra, caps, problemas, arquivos=None):
    """Mantém cache/1macabeus/relatorios/achados-<grupo>.json (uma entrada por script, regravada) e uma linha em progresso-<grupo>.md."""
    d = os.path.join(C.CACHE, 'relatorios')
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, f'achados-{GRUPO_REL}.json')
    L = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []
    L = [x for x in L if x.get('script') != script]
    L.append({'script': script, 'obra': obra, 'caps': caps, 'arquivos': arquivos if arquivos is not None else len(caps), 'problemas': problemas})
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(L, f, ensure_ascii=False, indent=1)
    q = os.path.join(d, f'progresso-{GRUPO_REL}.md')
    ls = open(q, encoding='utf-8').read().split('\n') if os.path.exists(q) else []
    ls = [x for x in ls if x and not x.startswith(f'- {script}:')]
    ls.append(f'- {script}: caps {caps}; {problemas}')
    with open(q, 'w', encoding='utf-8') as f:
        f.write('\n'.join(ls) + '\n')
