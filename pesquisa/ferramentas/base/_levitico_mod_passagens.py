"""Auxiliar do grupo `modernos` (Levítico): passagens de obras latinas que citam o Levítico, cortadas por parágrafo, por capítulo.

Dois sinais, como em js-lat-ambrosio.py: (1) notas de Migne «N: (Levit. XVI, 8)» (capítulo da Vulgata, convertido para a NV em Lv 5–6;
a nota aponta o parágrafo onde está a chamada [N]); (2) palavras-chave (regex por capítulo). O corte é o parágrafo (bloco entre linhas em branco, com o bloco
de notas que o segue), limitado a ~3500 caracteres em volta do achado: APROXIMADO. Máximo de `por_obra` trechos por (capítulo, obra), notas primeiro.
"""
import glob, os, re, shutil
import _levitico_comum as C

NOTA = re.compile(r'^\s+(\d+): \((?:Levit|Leviti|Lev|Lv)\.?,?\s*([IVXL]+)\.?\s*,?\s*([^)]*)\)')
NOTA_RE = re.compile(r'^\s*(_{5,}|\d+: \()')
OUTROS = os.path.expanduser('~/Geremias/Software MEU/taioe/biblia/pesquisa/cache')  # caches de outros livros (só leitura)
EXCL = re.compile(r'Jerus\w* (in|ad|Jericho)|ex Rahab|Booz|Leviathan|Levitam')


def garantir(idno):
    """Põe cc_<idno>.txt no cache do Levítico (copia de outro cache, se houver; senão baixa)."""
    nome = f'cc_{idno}.txt'
    if not os.path.exists(C.caminho(nome)):
        for f in glob.glob(os.path.join(C.RAIZ, 'cache', '*', nome)) + glob.glob(os.path.join(OUTROS, '*', nome)) + glob.glob(os.path.join(OUTROS, '*', '*', nome)):
            os.makedirs(C.CACHE, exist_ok=True)
            shutil.copy(f, C.caminho(nome))
            break
    return C.cc_linhas(idno)


def converter(cap, v):
    # Vulgata/LXX -> NV: 6,1-7 = 5,20-26; 6,8-30 = 6,1-23
    if cap == 6:
        return 5 if (v is not None and v <= 7) else 6
    return cap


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
    """Linhas a..b, se couberem; senão a janela de ~limite caracteres em volta da linha i."""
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


def achar(obras, regras, por_obra=6, ignorar=()):
    """obras: {idno: (nome, vol)}; regras: [(cap, regex)]. Devolve {cap: [(idno, a, b, via, desc)]}."""
    out = {}
    for idno, (nome, vol) in obras.items():
        L = garantir(idno)
        achados = {}
        for i, l in enumerate(L):
            cap, via, ancora = None, 'palavra-chave', i
            m = NOTA.match(l)
            if m:
                c0 = C.romano(m.group(2))
                v = re.match(r'(\d+)', m.group(3))
                cap = converter(c0, int(v.group(1)) if v else None)
                via = 'nota de Migne'
                ancora = next((j for j in range(i, max(0, i - 80), -1) if f'[{m.group(1)}]' in L[j] and not NOTA_RE.match(L[j])), None)
                if ancora is None:
                    continue
            elif re.match(r'^\s+\d+: \(', l) or NOTA_RE.match(l):
                continue
            else:
                if EXCL.search(l):
                    continue
                for c, p in regras:
                    if re.search(p, l, flags=re.I):
                        cap = c
                        break
            if cap not in C.CAPS:
                continue
            a, b = chunk(L, ancora)
            a, b = recorte(L, a, b, ancora)
            achados.setdefault(cap, []).append((0 if via == 'nota de Migne' else 1, a, b, via))
        for cap, lst in achados.items():
            vistos, escolhidos = [], []
            for pri, a, b, via in sorted(lst):
                if any(not (b < x or a > y) for x, y in vistos):
                    continue  # sobrepõe um trecho já escolhido
                vistos.append((a, b))
                escolhidos.append((a, b, via))
                if len(escolhidos) >= por_obra:
                    break
            for a, b, via in sorted(escolhidos):
                out.setdefault(cap, []).append((idno, a, b, via))
    return out


def gravar_cap(cap, arquivo, titulo, autor, obras, trechos, extra_cob='', nota_extra='', curto=None):
    """trechos: [(idno, a, b, via)] de um capítulo."""
    partes, rots, vols = [], [], set()
    for idno, a, b, via in sorted(trechos, key=lambda t: (t[0], t[1])):
        nome, vol = obras[idno]
        L = C.cc_linhas(idno)
        col = C.ultima_col(L, a)
        rot = f'{nome}, PL {vol}' + (f', col. {col}' if col else '')
        rots.append(rot)
        vols.add(vol)
        partes.append(f'**[{curto or autor}, {rot}; achado por {via}]**\n\n' + C.cortar(L, a, b + 1))
    corpo = '\n\n'.join(partes)
    campos = {
        'Autor': autor,
        'Obra': 'passagens sobre o Levítico em: ' + '; '.join(sorted({obras[t[0]][0] for t in trechos})),
        'Passagem': f'Lv {cap}; {len(trechos)} trecho(s) (colunas da PL no rótulo de cada um)',
        'Edição': ' e '.join(f'PL {v}' for v in sorted(vols)) + ' (Migne, Patrologia Latina; texto do Corpus Corporum; as colunas estão no rótulo de cada trecho)',
        'Fonte': 'https://mlat.uzh.ch/ (Corpus Corporum, PL): idno ' + ', '.join(str(i) for i in sorted({t[0] for t in trechos})),
        'Cobre': f'Lv {cap}: só os parágrafos de outras obras em que cita ou comenta este capítulo (corte por palavra-chave ou por nota de Migne: aproximado)' + extra_cob,
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte APROXIMADO: cada trecho é o parágrafo em que o autor cita o Levítico (nota de Migne «(Levit. N, v)» ou palavra-chave), com as notas de Migne; '
            'o parágrafo pode tratar também de outros assuntos e a atribuição do capítulo pode errar. ' + nota_extra)
    C.gravar(cap, arquivo, titulo, campos, corpo, nota)
    return len(corpo)


# ---------------------------------------------------------------- palavras-chave latinas por capítulo NV (APROXIMADO; Vulgata/Padres)
REGRAS = [
    (1, r'lex holocausti|holocausti (lex|ritus)'),
    (2, r'oblatio similae|sacrificium similae|sal foederis|sale (condi|sale sparg)'),
    (3, r'adipem .{0,30}(Domino|offer|ascend)|adeps .{0,30}Domini|sanguinem et adipem'),
    (4, r'sacerdos unctus|vitulum pro peccato|pro peccato .{0,20}vitulum|pro peccato per ignorantiam'),
    (5, r'aries pro delicto|pro delicto .{0,20}aries|vocem adiurantis'),
    (6, r'ignis .{0,20}in altari|numquam deficiet|ignis in altari semper|ignis iste perpetuus'),
    (7, r'pectusculum|armum separationis|carnem .{0,20}pacificorum'),
    (8, r'oleum unctionis|inunxit .{0,20}Aaron|unxit Moyses|auriculam dextram|oleum .{0,20}in caput Aaron'),
    (9, r'octavo die.{0,40}(Aaron|apparuit)|apparuit gloria Domini'),
    (10, r'Nadab et Abiu|Nadab et Abihu|ignem alienum|ignis alienus|Nadab .{0,20}Abiu'),
    (11, r'ruminat|ungulam non find|findit ungulam|divisam ungulam|animalia munda et immunda|cibos immundos|immunda animalia|choerogryll'),
    (12, r'duos turtures|par turturum|pullos columbarum|dies purificationis|purificationis dies|purificatio Mariae'),
    (13, r'\blepra\b|\bleprae\b|leprosus|leprosum|leprosi|leprosos'),
    (14, r'ostende te sacerdoti|ostendite vos sacerdotibus|mundatio leprosi|duos passeres|lignum cedri|coccum et hyssop|passer .{0,20}immolat'),
    (15, r'fluxum sanguinis|fluxu sanguinis|fluxum seminis|menstru|sanguinis fluxu'),
    (16, r'hircum emissarium|caper emissarius|duos hircos|Azazel|dies expiationis|expiationis dies|semel in anno|solus .{0,30}pontifex .{0,40}(sancta|intra)|pontifex .{0,40}(sancta sanctorum|intra velum)'),
    (17, r'sanguinem .{0,20}non (comed|manducab)|morticin|a suffocatis|de suffocato|in sanguine est anima|anima carnis in sanguine|animam carnis in sanguine'),
    (18, r'uxorem fratris tui|uxorem fratris sui|nuditatem (patris|fratris)|noverca|cum noverc'),
    (19, r'diliges proximum|dilige proximum|sancti estote|surdo non maledices|coram caeco|spicas .{0,25}(relinqu|colligi|messis)|racemos .{0,25}(colligi|vinea)|statera iusta|mercedem mercenarii|non odio habebis fratrem|corripe proximum|non (facies|facietis) iniquum'),
    (20, r'maledixerit patri|\bMoloch\b|magos et ariolos'),
    (21, r'non (contaminetur|polluatur) sacerdos|viduam et repudiatam|sacerdos .{0,30}(macula|vitium)|caecus .{0,20}claudus|sacerdotes .{0,20}non (radent|calvitium)'),
    (22, r'vesci .{0,15}sanctific|de sanctis .{0,20}(comed|gustab)|alienigena non comedet|hostia .{0,30}macula|non offeretis .{0,20}maculam'),
    (23, r'manipulum (spicarum|primitiarum)|primitias messis|quinquagesim\w+ die|dies tubarum|diem tubarum|scenopegia|solemnitas tabernaculorum|festa tabernaculorum|tabernaculorum festivitas|dies expiationis'),
    (24, r'oculum pro oculo|dentem pro dente|panes propositionis|filius mulieris israelitidis|candelabr\w+ .{0,30}lucern|blasphem\w+ .{0,30}(lapid|nomen)'),
    (25, r'iubilae|annum quinquagesimum|annus quinquagesimus|sabbatum terrae|requies terrae|terra .{0,20}non vendetur|usuram .{0,20}fratr|fratri tuo .{0,30}pecuni'),
    (26, r'ambulabo inter vos|ero vobis Deus|dabo pluvias|incircumcisa|septies .{0,20}peccata|septuplum .{0,30}peccat'),
    (27, r'voverit votum|votum .{0,30}aestimatio|siclo sanctuarii|omnis decima terrae|decimae .{0,30}(terrae|fructu|pecor)'),
]


def rodar(grupo, arquivo, titulo, autor, curto, obras, por_obra=4, nota_extra='', regras=None, cap_pistas=None):
    """Corta as passagens de `obras` e grava `arquivo` em cada capítulo achado; ausentes nos demais. Imprime o resumo."""
    res = achar(obras, regras or REGRAS, por_obra=por_obra)
    n, tot = 0, 0
    for cap in C.CAPS:
        tr = res.get(cap)
        if not tr:
            C.ausente(cap, grupo, f'{curto}: nenhuma passagem localizada sobre Lv {cap} nas obras varridas (nota de Migne ou palavra-chave).')
            continue
        kb = gravar_cap(cap, arquivo, titulo, autor, obras, tr, curto=curto, nota_extra=nota_extra)
        n += 1
        tot += len(tr)
        print(f'Lv {cap:2d}: {len(tr)} trecho(s) {kb // 1024} KB')
    for cap, linha in (cap_pistas or {}).items():
        C.pista(cap, grupo, linha)
    C.gravar_extras(grupo)
    C.finalizar()
    print(n, 'arquivos;', tot, 'trechos')
    return n
