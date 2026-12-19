"""Auxiliar do grupo `mod` (Neemias): passagens de obras latinas que citam Neemias («II Esdr.», «2 Esdr.», «Neh.»), cortadas por parágrafo, por capítulo (1–13).

Dois sinais, como em _esdras_mod_passagens.py: (1) citações de Migne «(II Esdr. VIII, 8)» (notas «N: (II Esdr. …)», que apontam o parágrafo da chamada [N], e
citações entre parênteses no próprio texto). Numeração da Vulgata convertida para a NV/hebraico: Vg 4,1-6 = 3,33-38; Vg 4,7-23 = 4,1-17; Vg 9,38 = 10,1.
«I Esdr.» (= Esdras) fica de fora; «III Esdr.» (o apócrifo, Esdras A; paralelo 9,37-55 = Ne 7,72–8,13) vai só como PISTA no cap. 8;
(2) palavras-chave distintivas por capítulo (REGRAS; APROXIMADO). Corte: o parágrafo, limitado a ~3500 caracteres em volta do achado.
"""
import glob, os, re, shutil
import _neemias_comum as C

CIT = re.compile(r'(?<![\w.])(?:(?:II|2|Sec\w*)\.?\s*Esdr\w*|Neh\w*)\.?\s*,?\s*(?:lib\.\s*)?(?:cap\.\s*)?([IVXLivxl]+\b|\d+)\s*\.?\s*(?:,\s*(\d+))?', re.I)
APOC = re.compile(r'(?<![\w.])(?:III|3)\.?\s*Esdr\w*', re.I)
NOTA_RE = re.compile(r'^\s*(_{5,}|\d+: \()')
NOTALIN = re.compile(r'^\s+(\d+): \(')
OUTROS = os.path.join(C.RAIZ, 'cache')  # caches de outros livros (só leitura; 'cache' é link para o da pasta principal)
APOCS = []  # (nome, vol, col) de parágrafos que citam «III Esdr.» (apócrifo): só pista
SEMCAP = re.compile(r'(?<![\w.])(?:II|2)\.?\s*Esdr\w*\.?(?!\s*,?\s*(?:cap\.\s*)?(?:[IVXLivxl]+\b|\d))')
SEMCAPS = []  # citações «I Esdr.» sem capítulo: só pista
EXCL = re.compile(r'Judaei|Judaeor')


def garantir(idno):
    """Põe cc_<idno>.txt no cache de Neemias (copia de outro cache, se houver; senão baixa)."""
    nome = f'cc_{idno}.txt'
    if not os.path.exists(C.caminho(nome)):
        for f in glob.glob(os.path.join(OUTROS, '*', nome)) + glob.glob(os.path.join(OUTROS, '*', '*', nome)):
            os.makedirs(C.CACHE, exist_ok=True)
            shutil.copy(f, C.caminho(nome))
            break
    return C.cc_linhas(idno)


def converter(cap, v):
    """Vulgata (Migne) -> NV/hebraico: Vg 4,1-6 = 3,33-38; Vg 4,7-23 = 4,1-17; Vg 9,38 = 10,1; fora de 1–13, KeyError."""
    if cap not in C.CAPS:
        raise KeyError(cap)
    if cap == 4 and v is not None and v <= 6:
        return 3
    if cap == 9 and v is not None and v >= 38:
        return 10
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
        'Obra': 'passagens sobre Neemias em: ' + '; '.join(sorted({obras[t[0]][0] for t in trechos})),
        'Passagem': f'Ne {cap}; {len(trechos)} trecho(s) (colunas da PL no rótulo de cada um)',
        'Edição': ' e '.join(f'PL {v}' for v in sorted(vols, key=str)) + ' (Migne, Patrologia Latina; texto do Corpus Corporum; as colunas estão no rótulo de cada trecho)',
        'Fonte': 'https://mlat.uzh.ch/ (Corpus Corporum, PL): idno ' + ', '.join(str(i) for i in sorted({t[0] for t in trechos})),
        'Cobre': f'Ne {cap}: só os parágrafos de outras obras em que cita ou comenta este capítulo (corte por citação de Migne ou palavra-chave: aproximado)' + extra_cob,
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte APROXIMADO: cada trecho é o parágrafo em que o autor cita Neemias (II Esdr.; citação de Migne «(II Esdr. N, v)» ou palavra-chave), com as notas de Migne; '
            'o parágrafo pode tratar também de outros assuntos e a atribuição do capítulo pode errar (as palavras-chave são frases e nomes distintivos de Neemias; Esdras, Crônicas e Ageu dão ruído, por isso o capítulo exato deve ser conferido; '
            'numeração de Migne = Vulgata, convertida para a NV/hebraico quando há versículo (Vg 4,1-6 = 3,33-38; Vg 4,7-23 = 4,1-17; Vg 9,38 = 10,1); sem versículo, o capítulo vale como citado). ' + nota_extra)
    C.gravar(cap, arquivo, titulo, campos, corpo, nota)
    return len(corpo)


# palavras-chave distintivas por capítulo (APROXIMADO; a primeira que casar vale). Do mais específico ao mais genérico.
REGRAS = [
    (13, r'Tobias .{0,80}gazophyl\w+|Eliasib .{0,80}Tobi\w+|memento mei,? Deus|Neemi\w+ .{0,100}(?:sabbat\w+|portas)|(?:Neemi\w+|Nehemi\w+) .{0,100}(?:Ammonit\w+|Moabit\w+|Tobi\w+)|non intrabit .{0,40}Ammonit\w+ .{0,40}Moabit\w+ .{0,60}ecclesiam'),
    (12, r'dedicatione muri|dedicationem muri|duos choros|duo magni chori|Ioiada .{0,60}Ieddoa|Ieddoa|Iaddus .{0,40}(?:pontifex|sacerdos)|super murum .{0,60}(?:laud|chor)'),
    (11, r'sortem .{0,60}(?:decimam partem|habitar\w+ in Hierusalem|Hierosolym\w+)|decimam partem .{0,60}(?:habitar\w+|sort\w+)|habitarent in Hierusalem|civitate sancta .{0,40}habit\w+'),
    (10, r'Atharsatha|Athersatha|signatores|pepigerunt foedus|foedus .{0,60}(?:ambularent in lege Dei|filias nostras|primitias)|tertiam partem sicli|primogenita .{0,40}(?:filiorum|pecorum)|non dabimus filias nostras'),
    (9, r'tu ipse,? Domine,? solus .{0,60}(?:caelum|caeli)|Ur Chaldaeorum .{0,80}(?:Abram|Abraham) .{0,60}(?:eduxisti|nomen)|(?:confess\w+) .{0,40}(?:peccata|iniquitates) patrum suorum .{0,80}(?:ieiunio|saccis|sacco)|congregati sunt filii Israel .{0,40}(?:ieiunio|saccis)'),
    (8, r'gradum ligneum|gradu ligneo|Esdras .{0,40}(?:scriba|sacerdos) .{0,200}(?:librum|libro) legis|librum legis Moysi|intellegerent .{0,40}legem|nolite lugere|gaudium Domini .{0,40}fortitudo|(?:festum|solemnitas|solemnitate) tabernaculorum .{0,120}(?:Esdr\w+|Nehemi\w+)|Esdr\w+ .{0,120}(?:festum|solemnitas|solemnitate) tabernaculorum|Esdr\w+ .{0,100}(?:ad portam Aquarum|ante portam Aquarum)'),
    (7, r'Hananiam .{0,60}(?:Hanani|praepositum)|Hanani fratri|librum census|librum generationis|libro generationis|quadraginta duo milia|quadraginta et duo milia|Nathinaei .{0,60}(?:habitaverunt|sacerdot)|aperiantur portae|portae Hierusalem non aperiantur|stolas sacerdotales|drachmas auri'),
    (6, r'Sanaballat .{0,80}(?:Gosem|Gesem|Ono|epistol\w+)|Gosem .{0,40}(?:Arabs|dicit)|quinquaginta duobus diebus|quinquagesimo secundo die|vicesimo quinto die mensis Elul|mensis Elul|Semeias|Noadias|Sanaballat .{0,40}Tobias .{0,80}(?:prophet|timor)|prophetes? .{0,40}conducti|(?:ego|quis ut ego) .{0,40}intraret templum|quis ut ego .{0,40}ingrediatur|Num fugiet|fugiet .{0,40}(?:vir|homo) .{0,20}ego'),
    (5, r'clamor populi .{0,80}(?:uxorum|mulierum)|clamor populi et uxorum|usur\w+ .{0,80}(?:fratres|exigitis|abstulis)|(?:agros|vineas|domos) .{0,60}pignor\w+|excussi sinum|excutiat .{0,60}Deus|centesimam .{0,40}(?:pecuniae|usurae)|cibos ducatus|panes ducatus|duodecim annis .{0,60}(?:dux|ducatus)|(?:Neemias|Nehemias) .{0,80}(?:dux|ducatus|non comedi)|(?:fenerati|feneratis|fenerari) .{0,60}(?:fratr\w+|fratribus)'),
    (4, r'Sanaballat .{0,80}(?:irat\w+|irridebat|irrisi\w+|subsannav\w+)|vulpes .{0,60}(?:murum|lapid\w+)|(?:lapides|muros) .{0,60}(?:vulpes|comb\w+ pulverem)|oravimus Deum nostrum .{0,60}(?:custodes|vigilias)|una manu .{0,40}(?:opus|faciebat)|alia tenebat gladium|gladium .{0,40}(?:renibus|lumbis)|tuba .{0,60}(?:iuxta me|apud me)|ubi audieritis clangorem|deficit fortitudo portantis|portantium .{0,20}onera|imbecilles Iudaei|Iudaei imbecilles'),
    (3, r'porta (?:gregis|piscium|vetus|aquarum|equorum|vallis|stercoris|fontis|Ephraim|iudicialis|iudicii)|Eliasib .{0,60}(?:sacerdos magnus|sacerdos)|turrem .{0,40}(?:Meah|Hananeel|Hananehel|Mea)|piscinam Siloe|Thecuit\w*|Thecuaei|(?:Hananeel|Hananehel)|Sellum .{0,40}Lohes|aedificaverunt .{0,40}portam|aedificaverat .{0,40}portam|Sanaballat .{0,80}(?:exercitu|Samariae)'),
    (2, r'(?:mense|mensis) Nisan|Nisan\b|vultus tuus tristis|facies tua tristis|cur vultus tuus|Sanaballat .{0,60}Horonites|Horonites|Tobias .{0,60}(?:servus|Ammanites)|Gosem Arabs|surgamus et aedificemus|aedificemus murum|mitte me in Iudaeam|litteras .{0,60}(?:iudices|duces) .{0,60}trans flumen|equitibus .{0,40}principes|scrutatus sum murum|equus .{0,40}(?:sub me|non erat)|in nocte .{0,40}(?:murum|portam vallis)|non est locus iumento|Artaxerx\w+ .{0,100}(?:Neemi\w+|Nehemi\w+)|(?:Neemi\w+|Nehemi\w+) .{0,100}Artaxerx\w+'),
    (1, r'verba Nehemiae|verba Neemiae|Hananiel? .{0,60}(?:frater|fratr\w+)|Hanani frater|(?:muri|murus) Hierusalem .{0,60}(?:dissipati|dissipatus|destruct\w+)|portae eius combustae|portae eius .{0,30}igni|Susis? .{0,60}(?:castro|arce|Suse)|pincerna regis|pincerna .{0,20}(?:regis|eram)|sedi et flevi|(?:ieiunans|ieiunabam) .{0,60}(?:coram Deo caeli|ante faciem Dei caeli)|orationem servi tui|oratio .{0,30}servi tui|Casleu|Nehemi\w+ .{0,80}(?:oravit|oratio|flevit|fl\w+)|(?:Neemi\w+) .{0,80}(?:oravit|oratio|flevit)|in annum vicesimum Artaxerx\w+'),
]


def rodar(grupo, arquivo, titulo, autor, curto, obras, por_obra=4, nota_extra='', regras=None, cap_pistas=None, so_citacoes=False):
    """Corta as passagens de `obras` e grava `arquivo` em cada capítulo achado; ausentes nos demais."""
    res = achar(obras, regras or REGRAS, por_obra=por_obra, so_citacoes=so_citacoes)
    n, tot = 0, 0
    for cap in C.CAPS:
        tr = res.get(cap)
        if not tr:
            C.ausente(cap, grupo, f'{curto}: nenhuma passagem localizada sobre Ne {cap} nas obras varridas (citação de Migne ou palavra-chave).')
            continue
        kb = gravar_cap(cap, arquivo, titulo, autor, obras, tr, curto=curto, nota_extra=nota_extra)
        n += 1
        tot += len(tr)
        print(f'Ne {cap:2d}: {len(tr)} trecho(s) {kb // 1024} KB')
    if SEMCAPS:
        vistos = list(dict.fromkeys(SEMCAPS))
        C.pista(1, grupo, f'{curto}: citações de «II Esdr.» SEM capítulo (conferir; podem ser de qualquer capítulo): ' + '; '.join(f'{n}, PL {v}' + (f', col. {c}' if c else '') for n, v, c in vistos[:12]) + (f' (+{len(vistos) - 12})' if len(vistos) > 12 else ''))
    if APOCS:
        vistos = []
        for x in APOCS:
            if x not in vistos:
                vistos.append(x)
        C.pista(8, grupo, f'{curto}: citações de «III Esdr.» (o apócrifo, Esdras A; NÃO é Ne; só pista; o paralelo de Ne 7,72–8,13 está em 1 Esdr 9,37-55): ' + '; '.join(f'{n}, PL {v}' + (f', col. {c}' if c else '') for n, v, c in vistos[:12]) + (f' (+{len(vistos) - 12})' if len(vistos) > 12 else ''))
    for cap, linha in (cap_pistas or {}).items():
        C.pista(cap, grupo, linha)
    C.gravar_extras(grupo)
    C.finalizar()
    print(n, 'arquivos;', tot, 'trechos')
    registrar(grupo, titulo, [c for c in C.CAPS if res.get(c)], f'{n} arquivos em {n} caps; {tot} trechos; palavra-chave APROXIMADA, ruído provável')
    return n


import json


def registrar(script, obra, caps, problemas, arquivos=None):
    """Mantém cache/neemias/relatorios/achados-modernos.json (uma entrada por script, regravada)."""
    p = os.path.join(C.CACHE, 'relatorios', 'achados-modernos.json')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    L = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []
    L = [x for x in L if x.get('script') != script]
    L.append({'script': script, 'obra': obra, 'caps': caps, 'arquivos': arquivos if arquivos is not None else len(caps), 'problemas': problemas})
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(L, f, ensure_ascii=False, indent=1)
