"""Auxiliar do grupo `mod` (Tobias): passagens de obras latinas que citam Tobias («Tob.», «Tobiae», «Thobis»), cortadas por parágrafo, por capítulo (1–14).

Dois sinais, como em _neemias_mod_passagens.py: (1) citações de Migne «(Tob. IV, 16)» (notas «N: (Tob. …)», que apontam o parágrafo da chamada [N], e
citações entre parênteses no próprio texto). Numeração de Migne = Vulgata de Jerônimo (mais curta que a nossa, grego longo + Nova Vulgata): o capítulo coincide
quase sempre; o versículo, não (por isso o capítulo vale como citado);
(2) palavras-chave distintivas por capítulo (REGRAS; APROXIMADO). Corte: o parágrafo, limitado a ~3500 caracteres em volta do achado.
"""
import glob, os, re, shutil
import _tobias_comum as C

CIT = re.compile(r'(?<![\w.])(?:Tob\.|Tobiae|Thobiae|Thobis|Tobit\w*)\s*,?\s*(?:lib\.\s*)?(?:cap\.\s*)?([IVXL]+\b|\d+)\s*\.?\s*(?:,\s*(\d+))?')
APOC = re.compile(r'(?!x)x')  # sem apócrifo ligado a Tobias
NOTA_RE = re.compile(r'^\s*(_{5,}|\d+: \()')
NOTALIN = re.compile(r'^\s+(\d+): \(')
OUTROS = os.path.join(C.RAIZ, 'cache')  # caches de outros livros (só leitura; 'cache' é link para o da pasta principal)
APOCS = []  # (nome, vol, col) de parágrafos que citam «III Esdr.» (apócrifo): só pista
SEMCAP = re.compile(r'(?<![\w.])(?:Tob\.|Tobiae|Thobiae)(?!\s*,?\s*(?:cap\.\s*)?(?:[IVXL]+\b|\d))')
SEMCAPS = []  # citações «Tob.» sem capítulo: só pista
EXCL = re.compile(r'Ammonit|Sanaballat|Nehemi|Neemi')


def garantir(idno):
    """Põe cc_<idno>.txt no cache de Tobias (copia de outro cache, se houver; senão baixa)."""
    nome = f'cc_{idno}.txt'
    if not os.path.exists(C.caminho(nome)):
        for f in glob.glob(os.path.join(OUTROS, '*', nome)) + glob.glob(os.path.join(OUTROS, '*', '*', nome)):
            os.makedirs(C.CACHE, exist_ok=True)
            shutil.copy(f, C.caminho(nome))
            break
    return C.cc_linhas(idno)


def converter(cap, v):
    """Vulgata (Migne) -> nosso capítulo: coincide (1–14); fora disso, KeyError."""
    if cap not in C.CAPS:
        raise KeyError(cap)
    return cap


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


def achar(obras, regras, por_obra=6, so_citacoes=False):
    """obras: {idno: (nome, vol)}; regras: [(cap, regex)]. Devolve {cap: [(idno, a, b, via)]}."""
    out = {}
    for idno, (nome, vol) in obras.items():
        L = garantir(idno)
        achados = {}

        def add(cap, via, anc):
            if cap not in C.CAPS:
                return
            a, b = chunk(L, anc)
            a, b = recorte(L, a, b, anc)
            achados.setdefault(cap, []).append((0 if via != 'palavra-chave' else 1, a, b, via))

        # notas de Migne: «N: (II Esdr. VIII, 8)» aponta o parágrafo da chamada [N]
        for i, l in enumerate(L):
            nota = NOTALIN.match(l)
            if not nota:
                continue
            if APOC.search(l):
                APOCS.append((nome, vol, C.ultima_col(L, i)))
            if SEMCAP.search(l) and not CIT.search(l):
                SEMCAPS.append((nome, vol, C.ultima_col(L, i)))
            m = CIT.search(l)
            if not m:
                continue
            try:
                cap = converter(num(m.group(1)), int(m.group(2)) if m.group(2) else None)
            except (KeyError, ValueError):
                continue
            k = nota.group(1)
            anc = next((j for j in range(i, max(0, i - 80), -1) if f'[{k}]' in L[j] and not NOTA_RE.match(L[j])), None)
            if anc is not None:
                add(cap, 'nota de Migne', anc)
        # parágrafos de texto: citações entre parênteses e palavras-chave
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
                txt = ' '.join(x.strip() for x in blk)
                txt = re.sub(r'\[col\. \w+\]', ' ', txt)
                txt = re.sub(r'\s+', ' ', txt)
                ms = list(CIT.finditer(txt))
                if SEMCAP.search(txt) and not CIT.search(txt):
                    SEMCAPS.append((nome, vol, C.ultima_col(L, i)))
                if APOC.search(txt):
                    col = C.ultima_col(L, i)
                    APOCS.append((nome, vol, col))
                got = False
                for m in ms:
                    try:
                        cap = converter(num(m.group(1)), int(m.group(2)) if m.group(2) else None)
                    except (KeyError, ValueError):
                        continue
                    add(cap, 'citação no texto', i)
                    got = True
                if not got and not so_citacoes and not EXCL.search(txt):
                    for c, p in regras:
                        if re.search(p, txt):
                            add(c, 'palavra-chave', i)
                            break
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


def gravar_cap(cap, arquivo, titulo, autor, obras, trechos, extra_cob='', nota_extra='', curto=None):
    partes, vols = [], set()
    for idno, a, b, via in sorted(trechos, key=lambda t: (t[0], t[1])):
        nome, vol = obras[idno]
        L = C.cc_linhas(idno)
        col = C.ultima_col(L, a)
        rot = f'{nome}, PL {vol}' + (f', col. {col}' if col else '')
        vols.add(vol)
        partes.append(f'**[{curto or autor}, {rot}; achado por {via}]**\n\n' + C.cortar(L, a, b + 1))
    corpo = '\n\n'.join(partes)
    campos = {
        'Autor': autor,
        'Obra': 'passagens sobre Tobias em: ' + '; '.join(sorted({obras[t[0]][0] for t in trechos})),
        'Passagem': f'Tb {cap}; {len(trechos)} trecho(s) (colunas da PL no rótulo de cada um)',
        'Edição': ' e '.join(f'PL {v}' for v in sorted(vols, key=str)) + ' (Migne, Patrologia Latina; texto do Corpus Corporum; as colunas estão no rótulo de cada trecho)',
        'Fonte': 'https://mlat.uzh.ch/ (Corpus Corporum, PL): idno ' + ', '.join(str(i) for i in sorted({t[0] for t in trechos})),
        'Cobre': f'Tb {cap}: só os parágrafos de outras obras em que cita ou comenta este capítulo (corte por citação de Migne ou palavra-chave: aproximado)' + extra_cob,
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte APROXIMADO: cada trecho é o parágrafo em que o autor cita Tobias (Tob.; citação de Migne «(Tob. N, v)» ou palavra-chave), com as notas de Migne; '
            'o parágrafo pode tratar também de outros assuntos e a atribuição do capítulo pode errar (as palavras-chave são frases e nomes distintivos de Tobias; nomes como Tobias, Sara e Rafael podem aparecer em outro sentido, por isso o capítulo exato deve ser conferido; '
            'numeração de Migne = Vulgata de Jerônimo (mais curta que a nossa; o capítulo quase sempre coincide, o versículo não). ' + nota_extra)
    C.gravar(cap, arquivo, titulo, campos, corpo, nota)
    return len(corpo)


# palavras-chave distintivas por capítulo (APROXIMADO; a primeira que casar vale). Do mais específico ao mais genérico.
REGRAS = [
    (14, r'Ninive .{0,60}(?:subvert\w+|evert\w+|destru\w+)|Nineve .{0,60}(?:subvert\w+|evert\w+|destru\w+)|Tobi\w+ .{0,80}(?:Ecbatan\w+|Medi\w+)|(?:senex|senior) Tobi\w+ .{0,60}mor\w+|Tobias .{0,60}(?:centum|centesimo) .{0,30}anno'),
    (13, r'Benedictus Deus vivens in saecula|Tobi\w+ .{0,100}(?:hymn\w+|canticum|cantic\w+|confess\w+|laudav\w+)|(?:Hierusalem|Ierusalem|Jerusalem) .{0,80}(?:saphir\w+|smaragd\w+) .{0,100}Tobi\w+|Tobi\w+ .{0,200}(?:saphir\w+|smaragd\w+)|confitemini Domino,? filii Israel'),
    (12, r'ego sum Raphael|ego enim Raphael|Raphael .{0,100}(?:unus ex septem|septem sancti)|unus ex septem|septem angelis? .{0,60}(?:qui |sancti)|sacramentum regis abscondere|opus Dei revelare|bona est oratio cum ieiunio|(?:eleemosyna|eleemosynam|elemosyna) .{0,60}(?:a morte liberat|purgat peccata|invenient vitam)|Raphael .{0,60}(?:angelus|archangelus)|archangelus Raphael'),
    (11, r'canis Tobi\w+|Tobi\w+ .{0,60}canis|canis .{0,60}(?:Raphael|angelus)|fel pisc\w+ .{0,80}oculos|(?:caecitat\w+|oculos) .{0,80}fel .{0,40}pisc\w+|Tobi\w+ .{0,80}illumin\w+ .{0,60}oculos|squamae .{0,60}oculis|oculis (?:suis|eius) .{0,40}squam\w+|Anna .{0,60}(?:occurr\w+|vidit) .{0,60}filium'),
    (10, r'Anna .{0,60}(?:expectabat|exspectabat|flebat|fleb\w+) .{0,60}(?:filium|Tobi\w+)|Raguel .{0,80}(?:dimitt\w+|retin\w+|retent\w+)|Tobias .{0,60}dimitti|dimitte,? inquit,? me'),
    (9, r'\bGabel\w+|\bGabael\b|Gabelus .{0,60}(?:argent\w+|chirograph\w+|nuptias)|Raphael .{0,60}(?:Gabel\w+|Rages)'),
    (8, r'non luxuri\w+ causa|luxuri\w+ causa .{0,40}soror\w+|(?:iecur|jecur|cor) pisc\w+ .{0,80}(?:fum\w+|ignem|prunas)|fumo .{0,40}(?:cordis|iec\w+|jec\w+) .{0,60}(?:daemon\w+|Asmod\w+)|Asmod\w+ .{0,60}(?:fugat\w+|fugit|religat\w+|ligat\w+|superiore Aegypti)|tres noctes .{0,80}(?:orationi|castitat\w+|continen\w+)|tertia nocte .{0,60}(?:orat\w+|Deo)|nos filii sanctorum sumus|Raguel .{0,60}fossam|fossam .{0,60}Raguel|Tobi\w+ .{0,80}Sarra\w* .{0,80}(?:oravit|orat\w+|lectum|thalam\w+)'),
    (7, r'Raguel .{0,60}(?:Tobi\w+|Tobiam)|Edna\b|Ragueli .{0,60}(?:filiam|filia)|Sarra .{0,60}septem viros|septem viros .{0,60}Sarra|chirographum .{0,60}(?:nuptiar\w+|Sarr\w+)|Tobi\w+ .{0,60}(?:Raguel\w*|Ecbatan\w+) .{0,60}(?:filiam|uxor\w+)|filium Tobi\w+ .{0,60}Ragueli'),
    (6, r'(?:iecur|jecur|cor) et fel .{0,40}pisc\w+|cor et fel et iec\w+|apprehende (?:pisc\w+|branchi\w+)|pisc\w+ .{0,80}(?:Tigr\w+|devor\w+) .{0,60}(?:Tobi\w+|puer|iuven\w+)|Tobi\w+ .{0,60}pisc\w+ .{0,60}(?:Tigr\w+|devor\w+|flumine)|fel .{0,20}(?:ad|in) .{0,10}oculos .{0,40}(?:caecit\w+|albug\w+)|Asmod\w+ .{0,60}(?:daemon\w+|pessim\w+)|daemon\w+ .{0,40}Sarr\w+|Azari\w+ .{0,80}(?:Tobi\w+|angel\w+) .{0,60}(?:pisc\w+|Tigr\w+)|Gabelo'),
    (5, r'Rages Medorum|Raphael .{0,60}(?:ducem|ductor\w*|comes|comit\w+|socius|duce)|angel\w+ .{0,60}(?:comes|ductor|ducem|comit\w+) .{0,60}Tobi\w+|Azari\w+ .{0,60}Ananiae|Ananiae magni|baculum senectutis|baculum .{0,40}(?:senect\w+|lumbus)|Tobi\w+ .{0,80}(?:Gabel\w+|Rages)|Anna .{0,60}(?:fleb\w+|lacrim\w+) .{0,60}(?:filium|Tobi\w+)|Tobi\w+ .{0,60}(?:angelum|angelo) .{0,60}(?:ignor\w+|nesci\w+|non cognov\w+)'),
    (4, r'[Qq]uod ab alio oderis|[Qq]uod ab alio odis|[Qq]uod tibi non vis fieri|[Ee]x substantia tua fac eleemosynam|[Ss]i multum tibi fuerit abundanter tribue|[Ss]i exiguum tibi fuerit|thesaurum tibi bonum|[Ee]leemosyna .{0,60}ab omni peccato .{0,40}liberat|[Ee]leemosyna .{0,60}a morte liberat|[Ee]x substantia tua|[Ss]uperbiam numquam|[Ss]uperbiam .{0,40}in tuo sensu|[Mm]ercedem .{0,40}mercenarii|decem talenta argenti|Tobi\w+ .{0,80}(?:monit\w+|praecept\w+|praecepit|docebat|instruebat|instru\w+) .{0,60}(?:filium|filio|puero)|[Pp]anem tuum cum esurientibus|[Ee]leemosyna .{0,40}Tobi\w+|Tobi\w+ .{0,60}eleemosyn\w+'),
    (3, r'Sarra .{0,60}(?:Ragu\w+|filia Ragu\w+)|Sarr\w+ .{0,80}(?:improper\w+|exprobr\w+|ancill\w+|suffoc\w+|laque\w+|strangul\w+)|ancill\w+ .{0,60}Sarr\w+|Asmod\w+|Tobi\w+ .{0,100}(?:moriar|mori |mortem|mors|spiritum (?:meum )?suscipe|dissolv\w+)|[Mm]elius est mihi mori|[Pp]raestantior est mihi mors|[Ss]eptem viros|Tobi\w+ .{0,60}Sarr\w+ .{0,60}(?:oravit|orat\w+|orationes?)'),
    (2, r'stercus hirundin\w+|stercor\w* hirundin\w+|hirundin\w+ .{0,60}(?:oculos|Tobi\w+)|Tobi\w+ .{0,100}(?:passer\w*|caecit\w+|caecat\w+|caecus|caecum)|ubi sunt eleemosynae tuae|ubi sunt (?:iustitiae|eleemosynae)|haedum .{0,60}(?:Tobi\w+|uxor)|exemplum patientiae .{0,60}(?:Tobi\w+|Iob|Job)|Tobi\w+ .{0,80}(?:Iob|Job) .{0,60}patien\w+|Tobi\w+ .{0,100}(?:mortuum|mortuos|cadaver\w*) .{0,60}(?:sepel\w+|abscond\w+)|Tobi\w+ .{0,80}(?:Pentecost\w+|epulum|prandium)'),
    (1, r'\bThobis\b|\bTobit\b|Tobi\w+ .{0,100}(?:captiv\w+|Nephth?ali\w*|Thisbe|Salmanas\w+|Sennacher\w+|Nineve|Ninive)|(?:Salmanas\w+|Sennacher\w+|Nineve|Ninive) .{0,100}Tobi\w+|[Ss]epeliebat mortuos|Tobi\w+ .{0,100}[Ss]epel\w+ .{0,40}(?:mortu\w+|occis\w+|interfect\w+)|Tobi\w+ .{0,80}(?:decim\w+|primitias)|(?:nudos|nudum) vestiebat|Tobi\w+ .{0,80}(?:esurientibus|nudis|nudos)|in viis veritatis|(?:libro|liber) Tobi\w+|Tobi\w+ liber'),
]


def rodar(grupo, arquivo, titulo, autor, curto, obras, por_obra=4, nota_extra='', regras=None, cap_pistas=None, so_citacoes=False):
    """Corta as passagens de `obras` e grava `arquivo` em cada capítulo achado; ausentes nos demais."""
    res = achar(obras, regras or REGRAS, por_obra=por_obra, so_citacoes=so_citacoes)
    n, tot = 0, 0
    for cap in C.CAPS:
        tr = res.get(cap)
        if not tr:
            C.ausente(cap, grupo, f'{curto}: nenhuma passagem localizada sobre Tb {cap} nas obras varridas (citação de Migne ou palavra-chave).')
            continue
        kb = gravar_cap(cap, arquivo, titulo, autor, obras, tr, curto=curto, nota_extra=nota_extra)
        n += 1
        tot += len(tr)
        print(f'Tb {cap:2d}: {len(tr)} trecho(s) {kb // 1024} KB')
    if SEMCAPS:
        vistos = list(dict.fromkeys(SEMCAPS))
        C.pista(1, grupo, f'{curto}: citações de «Tob.» SEM capítulo (conferir; podem ser de qualquer capítulo): ' + '; '.join(f'{n}, PL {v}' + (f', col. {c}' if c else '') for n, v, c in vistos[:12]) + (f' (+{len(vistos) - 12})' if len(vistos) > 12 else ''))
    if APOCS:
        vistos = []
        for x in APOCS:
            if x not in vistos:
                vistos.append(x)
        C.pista(8, grupo, f'{curto}: citações de «III Esdr.»: ' + '; '.join(f'{n}, PL {v}' + (f', col. {c}' if c else '') for n, v, c in vistos[:12]) + (f' (+{len(vistos) - 12})' if len(vistos) > 12 else ''))
    for cap, linha in (cap_pistas or {}).items():
        C.pista(cap, grupo, linha)
    C.gravar_extras(grupo)
    C.finalizar()
    print(n, 'arquivos;', tot, 'trechos')
    registrar(grupo, titulo, [c for c in C.CAPS if res.get(c)], f'{n} arquivos em {n} caps; {tot} trechos; palavra-chave APROXIMADA, ruído provável')
    return n


import json


def registrar(script, obra, caps, problemas, arquivos=None):
    """Mantém cache/tobias/relatorios/achados-modernos.json (uma entrada por script, regravada)."""
    p = os.path.join(C.CACHE, 'relatorios', 'achados-modernos.json')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    L = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []
    L = [x for x in L if x.get('script') != script]
    L.append({'script': script, 'obra': obra, 'caps': caps, 'arquivos': arquivos if arquivos is not None else len(caps), 'problemas': problemas})
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(L, f, ensure_ascii=False, indent=1)
