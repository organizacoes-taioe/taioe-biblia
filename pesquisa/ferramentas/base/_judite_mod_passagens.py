"""Auxiliar do grupo `mod` (Judite): passagens de obras latinas que citam Judite («Judith», «Iudith»), cortadas por parágrafo, por capítulo (1–16).

Dois sinais, como em _tobias_mod_passagens.py: (1) citações de Migne «(Judith. XIII, 10)» (notas «N: (Judith. …)», que apontam o parágrafo da chamada [N], e
citações entre parênteses no próprio texto). Numeração de Migne = Vulgata de Jerônimo (cerca de um quinto mais curta que a nossa, grego + Nova Vulgata): o capítulo
coincide quase sempre; o versículo, não (por isso o capítulo vale como citado). «Jud.» sozinho não entra: em Migne é quase sempre Juízes («Judic.») ou Judas;
(2) palavras-chave distintivas por capítulo (REGRAS; APROXIMADO). Corte: o parágrafo, limitado a ~3500 caracteres em volta do achado.
"""
import glob, os, re, shutil
import _judite_comum as C

CIT = re.compile(r'(?<![\w.])(?:Judith|Iudith|Judit|Iudit)\b\.?\s*,?\s*(?:lib\.\s*)?(?:cap\.\s*)?([IVXL]+\b|\d+)\s*\.?\s*(?:,\s*(\d+))?')
APOC = re.compile(r'(?!x)x')  # sem apócrifo ligado a Judite
NOTA_RE = re.compile(r'^\s*(_{5,}|\d+: \()')
NOTALIN = re.compile(r'^\s+(\d+): \(')
OUTROS = os.path.join(C.RAIZ, 'cache')  # caches de outros livros (só leitura; 'cache' é link para o da pasta principal)
APOCS = []  # (nome, vol, col) de parágrafos que citam «III Esdr.» (apócrifo): só pista
SEMCAP = re.compile(r'\((?:Judith|Iudith)\.?\)')  # só a citação abreviada sem capítulo; o nome solto vai pelas palavras-chave
SEMCAPS = []  # citações «(Judith.)» sem capítulo: só pista
EXCL = re.compile(r'Judith,? filiam Beeri|Beeri Heth|Ludovic\w+ .{0,40}Judith|Judith (?:imperatri\w+|august\w+|regin\w+)')  # a mulher de Esaú (Gn 26,34) e a imperatriz Judite


def garantir(idno):
    """Põe cc_<idno>.txt no cache de Judite (copia de outro cache, se houver; senão baixa)."""
    nome = f'cc_{idno}.txt'
    if not os.path.exists(C.caminho(nome)):
        for f in glob.glob(os.path.join(OUTROS, '*', nome)) + glob.glob(os.path.join(OUTROS, '*', '*', nome)):
            os.makedirs(C.CACHE, exist_ok=True)
            shutil.copy(f, C.caminho(nome))
            break
    return C.cc_linhas(idno)


def converter(cap, v):
    """Vulgata (Migne) -> nosso capítulo: coincide (1–16); fora disso, KeyError."""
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
        'Obra': 'passagens sobre Judite em: ' + '; '.join(sorted({obras[t[0]][0] for t in trechos})),
        'Passagem': f'Jdt {cap}; {len(trechos)} trecho(s) (colunas da PL no rótulo de cada um)',
        'Edição': ' e '.join(f'PL {v}' for v in sorted(vols, key=str)) + ' (Migne, Patrologia Latina; texto do Corpus Corporum; as colunas estão no rótulo de cada trecho)',
        'Fonte': 'https://mlat.uzh.ch/ (Corpus Corporum, PL): idno ' + ', '.join(str(i) for i in sorted({t[0] for t in trechos})),
        'Cobre': f'Jdt {cap}: só os parágrafos de outras obras em que cita ou comenta este capítulo (corte por citação de Migne ou palavra-chave: aproximado)' + extra_cob,
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte APROXIMADO: cada trecho é o parágrafo em que o autor cita Judite (citação de Migne «(Judith. N, v)» ou palavra-chave), com as notas de Migne; '
            'o parágrafo pode tratar também de outros assuntos e a atribuição do capítulo pode errar (as palavras-chave são frases e nomes distintivos de Judite; o nome sozinho vai ao capítulo 1, como menção geral, e o capítulo exato deve ser conferido); '
            'numeração de Migne = Vulgata de Jerônimo (mais curta que a nossa; o capítulo quase sempre coincide, o versículo não). ' + nota_extra)
    C.gravar(cap, arquivo, titulo, campos, corpo, nota)
    return len(corpo)


# palavras-chave distintivas por capítulo (APROXIMADO; a primeira que casar vale). Do mais específico ao mais genérico.
REGRAS = [
    (16, r'Dominus conterens bella|Incipite Domino in tympanis|Adonai,? Domine,? magnus es|[Tt]ibi serviat omnis creatura|dabit (?:enim )?ignem et vermes in carnes|[Ss]andalia e[ij]us rapuerunt oculos|[Vv]ae genti insurgenti|qui (?:autem )?timent te,? magni erunt|(?:Judith|Iudith) .{0,100}(?:cantic\w+|centum quinque|anathema\w*|oblivionis)|cantic\w+ (?:Judith|Iudith)'),
    (15, r'[Tt]u gloria (?:Ierusalem|Jerusalem|Hierusalem)|tu laetitia Israel|tu honorificentia populi nostri|castitatem amaveris|confortatum est cor tuum|(?:Judith|Iudith) .{0,100}(?:spoli\w+|Joacim|Ioacim)|Assyri\w+ .{0,60}(?:fug\w+|in fugam) .{0,60}(?:Bethuli\w+|filii Israel)'),
    (14, r'[Ss]uspendite caput|una mulier Hebraea fecit confusionem|Achior .{0,120}(?:circumci\w+|credidit|appositus est)|Holofern\w+ .{0,60}(?:sine capite|cadaver)|Vagao .{0,80}(?:scidit|cubicul\w+|ingress\w+)'),
    (13, r'[Cc]onfirma me,? Domine,? Deus Israel|percussit bis in cervicem|absc[ei]dit caput|pugion\w+|caput Holofern\w+|Holofern\w+ .{0,80}(?:caput|trunc\w+|obtrunc\w+|decoll\w+|[ij]ugul\w+|interf\w+|interem\w+|occi[ds]\w+|perem\w+|necav\w+)|(?:Judith|Iudith) .{0,80}(?:caput|decoll\w+|obtrunc\w+|interf\w+|occidit|peremit|truncav\w+|amputav\w+|gladi\w+)|[Bb]enedicta es tu,? filia|[Aa]perite portas,? quoniam nobiscum|non permisit me Dominus ancillam suam coinquinari|conope\w+'),
    (12, r'\bVagao\b|\bBagoa\w*|baptizabat se in fonte|exibat noctibus in vallem|(?:Judith|Iudith) .{0,100}(?:coen\w+|cen[ae]m?\b|convivi\w+|non potero manducare)|bibit(?:que)? vinum multum nimis|cor (?:autem )?Holofern\w+ concussum'),
    (11, r'[Aa]equo animo esto|[Vv]ivit (?:enim )?Nabuchodonosor|[Nn]on est talis mulier super terram|sapientia verborum|sicut oves quibus non est pastor'),
    (10, r'(?:Judith|Iudith) .{0,100}(?:ornav\w+|ornat\w+|ornament\w+|mitr\w+|sandali\w+|vestiment\w+ [ij]ucunditatis|lavit corpus|unxit se|\babra\w*)|in illam pulchritudinem ampliavit|non ex libidine,? sed ex virtute|ascopam vini|exploratores Assyriorum'),
    (9, r'(?:Judith|Iudith) .{0,100}(?:oratori\w+|orav\w+|oration\w+|cilici\w+|cinere\w*|Simeon)|humilium et mansuetorum semper tibi placuit|[Nn]on (?:enim )?in multitudine est virtus tua|Deus c[oae]+lorum,? creator aquarum|capiatur laqueo oculorum suorum|memoriale nominis tui'),
    (8, r'(?:Judith|Iudith) .{0,100}(?:vidu\w+|Merari|Manasse\w*|[ij]e[ij]un\w+|cubicul\w+|castit\w+|contin\w+|Ozia\w*|presbyter\w+)|vidu\w+ .{0,60}(?:Judith|Iudith)|[Qq]ui estis vos,? qui tentatis Dominum|posuistis vos tempus miserationis|[Nn]on (?:enim )?quasi homo,? sic Deus comminabitur|per multas tribulationes transierunt fideles|flagella Domini,? quibus quasi servi corripimur|ab exterminatore perierunt|Chabri et Charmi'),
    (7, r'Bethuli\w+ .{0,100}(?:aqu[ae]+duct\w+|fontes|siti\w*|obsid\w+|obsed\w+|cistern\w+)|aqu[ae]+duct\w+ .{0,80}Bethuli\w+|Ozia\w* .{0,80}(?:quinque dies|lacr[yi]m\w+)|quinque dies .{0,60}(?:Ozia\w*|Bethuli\w+|trad\w+ civitat\w+)'),
    (6, r'Achior .{0,100}(?:ligav\w+|ligat\w+|arbor\w+|Ozia\w*|Bethuli\w+|flev\w+)|[Qq]uoniam prophetasti nobis|non est [Dd]eus,? nisi Nabuchodonosor|praesumentes de se et de sua virtute gloriantes humilias|non derelinquis praesumentes de te'),
    (5, r'\bAchior\b|dux omnium filiorum Ammon|[Dd]eus c[oae]+li defendit eos|[Dd]eus eorum odit iniquitatem'),
    (4, r'\bEliachim sacerdos|(?:Joacim|Ioacim) .{0,40}sacerdos .{0,80}(?:Bethuli\w+|Israel)|humiliaverunt animas suas in [ij]e[ij]uniis|altare Domini operuerunt cilicio|[Ss]citote quoniam exaudiet Dominus preces vestras|[Mm]emores estote Moysi,? servi Domini|non ferro pugnando,? sed precibus sanctis'),
    (3, r'cum coronis et lampadibus|ducentes choros in tympanis et tibiis|lucos eorum excidit|ipse solus diceretur deus|Holofern\w+ .{0,80}(?:lucos|coronis|Scytharum)'),
    (2, r'Holofern\w+ .{0,100}(?:principem militiae|centum viginti milli?a|camelorum)|vocavit Nabuchodonosor .{0,30}Holofern\w+|[Ee]gredere adversus omne regnum Occidentis|non parcet oculus tuus ulli regno'),
    (1, r'\bJudith\b|\bIudith\b|Arphaxad .{0,100}(?:Medorum|Ecbatan\w+|Nabuchodonosor)|Ecbatan\w+ .{0,80}Arphaxad|Nabuchodonosor,? rex Assyriorum|Holofern\w+|Bethuli\w+'),
]


def rodar(grupo, arquivo, titulo, autor, curto, obras, por_obra=4, nota_extra='', regras=None, cap_pistas=None, so_citacoes=False):
    """Corta as passagens de `obras` e grava `arquivo` em cada capítulo achado; ausentes nos demais."""
    res = achar(obras, regras or REGRAS, por_obra=por_obra, so_citacoes=so_citacoes)
    n, tot = 0, 0
    for cap in C.CAPS:
        tr = res.get(cap)
        if not tr:
            C.ausente(cap, grupo, f'{curto}: nenhuma passagem localizada sobre Jdt {cap} nas obras varridas (citação de Migne ou palavra-chave).')
            continue
        kb = gravar_cap(cap, arquivo, titulo, autor, obras, tr, curto=curto, nota_extra=nota_extra)
        n += 1
        tot += len(tr)
        print(f'Jdt {cap:2d}: {len(tr)} trecho(s) {kb // 1024} KB')
    if SEMCAPS:
        vistos = list(dict.fromkeys(SEMCAPS))
        C.pista(1, grupo, f'{curto}: citações «(Judith.)» SEM capítulo (conferir; podem ser de qualquer capítulo): ' + '; '.join(f'{n}, PL {v}' + (f', col. {c}' if c else '') for n, v, c in vistos[:12]) + (f' (+{len(vistos) - 12})' if len(vistos) > 12 else ''))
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
    """Mantém cache/judite/relatorios/achados-modernos.json (uma entrada por script, regravada)."""
    p = os.path.join(C.CACHE, 'relatorios', 'achados-modernos.json')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    L = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []
    L = [x for x in L if x.get('script') != script]
    L.append({'script': script, 'obra': obra, 'caps': caps, 'arquivos': arquivos if arquivos is not None else len(caps), 'problemas': problemas})
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(L, f, ensure_ascii=False, indent=1)
