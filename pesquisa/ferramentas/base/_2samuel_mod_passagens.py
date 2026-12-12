"""Auxiliar do grupo `mod` (II Samuel): passagens de obras latinas que citam II Samuel (II Regum), cortadas por parágrafo, por capítulo.

Dois sinais, como em _rute_mod_passagens.py: (1) citações de Migne «(II Reg. XI, 4)» (notas «N: (II Reg. …)», que apontam o parágrafo da chamada [N], e
citações entre parênteses no próprio texto); o capítulo é o da Vulgata, convertido para o hebraico/Nova Vulgata (Vg 18,33 = hebr. 19,1; Vg 19,N = hebr. 19,N+1); (2) palavras-chave distintivas por capítulo (REGRAS; APROXIMADO). Corte: o parágrafo (bloco entre linhas em branco, com o bloco de notas que o segue),
limitado a ~3500 caracteres em volta do achado. Máximo de `por_obra` trechos por (capítulo, obra), citações de Migne primeiro.
"""
import glob, os, re, shutil
import _2samuel_comum as C

CIT = re.compile(r'\(\s*(?:lib\.\s*)?(?:II|2|Secund\w*)\.?\s*(?:Reg|Sam)\w*\.?\s*,?\s*([IVXLivxl]+|\d+)\s*\.?\s*(?:,\s*([\d]+))?', re.I)
NOTA_RE = re.compile(r'^\s*(_{5,}|\d+: \()')
NOTALIN = re.compile(r'^\s+(\d+): \(')
OUTROS = os.path.expanduser('~/Geremias/Software MEU/taioe/biblia/pesquisa/cache')  # caches de outros livros (só leitura)
EXCL = re.compile(r'Judaei|Judaeor')


def garantir(idno):
    """Põe cc_<idno>.txt no cache de II Samuel (copia de outro cache, se houver; senão baixa)."""
    nome = f'cc_{idno}.txt'
    if not os.path.exists(C.caminho(nome)):
        for f in glob.glob(os.path.join(OUTROS, '*', nome)) + glob.glob(os.path.join(OUTROS, '*', '*', nome)):
            os.makedirs(C.CACHE, exist_ok=True)
            shutil.copy(f, C.caminho(nome))
            break
    return C.cc_linhas(idno)


def converter(cap, v):
    """Capítulo hebraico (NV) do cap./v. da Vulgata."""
    if cap == 18 and v and v >= 33:
        return 19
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

        # notas de Migne: «N: (II Reg. XI, 4)» aponta o parágrafo da chamada [N]
        for i, l in enumerate(L):
            nota = NOTALIN.match(l)
            if not nota:
                continue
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
        'Obra': 'passagens sobre II Samuel em: ' + '; '.join(sorted({obras[t[0]][0] for t in trechos})),
        'Passagem': f'2 Sm {cap}; {len(trechos)} trecho(s) (colunas da PL no rótulo de cada um)',
        'Edição': ' e '.join(f'PL {v}' for v in sorted(vols, key=str)) + ' (Migne, Patrologia Latina; texto do Corpus Corporum; as colunas estão no rótulo de cada trecho)',
        'Fonte': 'https://mlat.uzh.ch/ (Corpus Corporum, PL): idno ' + ', '.join(str(i) for i in sorted({t[0] for t in trechos})),
        'Cobre': f'2 Sm {cap}: só os parágrafos de outras obras em que cita ou comenta este capítulo (corte por citação de Migne ou palavra-chave: aproximado)' + extra_cob,
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte APROXIMADO: cada trecho é o parágrafo em que o autor cita II Samuel (II Reg.; citação de Migne «(II Reg. N, v)» ou palavra-chave), com as notas de Migne; '
            'o parágrafo pode tratar também de outros assuntos e a atribuição do capítulo pode errar (palavras-chave como Goliath, Abigail, Dagon valem só por esse nome: conferir o capítulo exato; '
            'numeração de Migne = Vulgata, convertida à Nova Vulgata). ' + nota_extra)
    C.gravar(cap, arquivo, titulo, campos, corpo, nota)
    return len(corpo)


# ---------------------------------------------------------------- palavras-chave distintivas por capítulo (APROXIMADO; a primeira que casar vale)
REGRAS = [
    (12, r'[Tt]u es ille vir|[Pp]eccavi Domino|Nathan .{0,120}(?:parabol|ovicul|ovem|pauper|divit)|(?:parabol|ovicul|ovem) .{0,120}Nathan|Dominus quoque transtulit|propheta Nathan .{0,80}(?:David|peccat)'),
    (11, r'\bBethsab\w+|(?:uxor|uxorem|uxoris) Uri\w+|\bUri(?:as|ae|am)\b|lavantem se|(?:David|rex) .{0,60}adulter|adulteri\w+ .{0,40}David|David .{0,60}(?:adulteri|homicid)'),
    (6, r'\bOza\b|\bOzam\b|\bOzae\b|\bUzza\b|Obed-?edom|Obededom|Aminadab .{0,40}arc|arc\w+ .{0,100}plaustr|plaustr\w+ .{0,100}arc|David .{0,80}(?:saltab|saltav|psallebat|ludeb)\w* .{0,60}arc|(?:saltab|saltav)\w* .{0,60}ante arcam|Michol .{0,100}(?:despex|irris|saltant|spernen)|despexit eum in corde'),
    (9, r'Miphiboseth|Mephiboseth|Miphibosheth|Mephibosheth|Meribbaal|Meribaal|\bLodabar\b|canis mortuus'),
    (13, r'\bAmnon\b|\bThamar\b(?=.{0,160}(?:Absalom|Amnon))|(?:Absalom|Amnon).{0,100}\bThamar\b'),
    (14, r'Thecuit\w+|\bThecue\b|mulier Thecu\w+|Thecuae'),
    (18, r'[Ff]ili mi,? Absalom|quis mihi tribuat ut ego moriar|Absalom .{0,100}(?:quercu|pependit|pendens|suspens|capill|lance)|(?:quercu|pependit|suspens\w+) .{0,60}Absalom|Absalom .{0,60}(?:occis|mort|interfect)|Chusi\b'),
    (17, r'\bAchitophel\b|\bAhitophel\b|\bAchitofel\b|\bAchitophe\w*|Chusai.{0,80}(?:consil|Absalom)|consilium Chusai'),
    (16, r'\bSemei\b|\bSimei\b|\bSemeï\b|\bSemein\b|\bShimei\b|egredere,? egredere,? vir sanguinum|vir sanguinum|Dominus praecepit ei ut malediceret|\bSiba\b'),
    (15, r'[Tt]orrent\w+ Cedron|\bCedron\b.{0,80}David|David .{0,80}\bCedron\b|cliv\w+ Oliveti|clivum Olivarum|\bEthai\b|\bItthai\b|David .{0,80}(?:fugi|fugit|fugiens|fugam) .{0,60}Absalom|Absalom .{0,80}(?:fugi|fugit|fugam)|Absalom .{0,100}(?:rebell|persecut|perseq|seditio|insurrex|usurp)|Absalom .{0,60}(?:sollicit|corda)|Absalom .{0,40}(?:regnavit|rex)'),
    (19, r'\bBerzellai\b|\bBarzillai\b|\bBerzellaï\b|\bChamaam\b|\bChamaan\b|David .{0,60}redit.{0,60}Jordan|Jordanem .{0,60}David'),
    (20, r'\bSeba\b.{0,60}Bochri|\bSeba\b|\bBochri\b|\bAmasa\b|\bAbela\b|mulier sapiens'),
    (21, r'Gabaonit\w+|Gibeonit\w+|Gabaonitis|septem (?:viri|filii) .{0,40}Saul|\bRespha\b|\bRizpa\b|Jesbibenob|ossa Saul|famem? .{0,80}tribus annis|\\bSaph\\b|\\bArapha\\b|\\bElchanan\\b|\\bIsbibenob\\b'),
    (22, r'[Cc]antic\w+ David|Dominus petra mea|locutus est David .{0,60}(?:verba|canticum)|Dominus (?:firmamentum meum|petra mea) et (?:robur|refugium)|Dominus firmamentum meum|2 Reg\w*\.? 22|II Reg\w*\.? XXII'),
    (23, r'[Nn]ovissima verba David|[Uu]ltima verba David|[Ee]t haec verba David|\bJesbaam\b|\bAdino\b|\bBanaias\b|\bBanaia\b|\bEleazar\b.{0,100}(?:David|aqua|Bethlehem)|aqua\w* .{0,80}cisterna .{0,40}Bethlehem|cisterna .{0,40}Bethlehem|de cisterna Bethlehem|(?:David|rex) .{0,60}(?:noluit|renuit|libavit) .{0,60}(?:aquam|aqua)|tres fortissim\w+|tres (?:viri )?fortes'),
    (24, r'\bAreun\w+|\bArauna\b|\bAraunae\b|\bOrnan\b|(?:numeratio|numerat\w+|numera\w*) (?:populi|populum|Israel)|David .{0,60}numera\w+ .{0,30}populum|David .{0,60}censum|peccatum (?:numerationis|David .{0,30}numera)|pestilenti\w+ .{0,100}(?:David|populum|Israel)|\bGad\b .{0,40}(?:vates|propheta)|propheta Gad|angel\w+ (?:percutiens|extermin|Domini .{0,40}populum)|aream (?:Areunae|Ornan)|holocausta gratis|ego sum qui peccavi, ego inique egi'),
    (7, r'domum cedrinam|aedificabis mihi domum|aedificare .{0,40}domum .{0,40}(?:Deo|Domino|nomini)|Nathan .{0,100}(?:templum|domum|aedific)|(?:templum|domum|aedific\w+) .{0,100}Nathan|stabiliam thronum|[Ee]go ero ei in patrem|ero ei in patrem|firma(?:bitur|m) .{0,40}(?:domus|regnum) tuum|Dominus .{0,40}domum faciet tibi'),
    (5, r'\bHiram\b|c(?:a|ae)ec\w+ et claud\w+|caecis et claudis|claudos et caecos|arcem Sion|arx Sion|\bRaphaim\b|\bBaal-?[Pp]harasim\b|David .{0,60}(?:unctus|unxer\w+) .{0,40}(?:rex|regem) .{0,40}(?:Israel|super omn)|unxerunt David in regem super Israel|sonitum gradientis'),
    (10, r'\bHanon\b|\bHanun\b|barb\w+ .{0,60}(?:Hanon|nuntii|legat)|praecidit .{0,30}vestes|\bRasit\b'),
    (8, r'\bAdarezer\b|\bAdadezer\b|\bHadadezer\b|Cerethi et Phelethi|Cerethi.{0,30}Phelethi|pharetras aureas|David .{0,60}Moab .{0,60}(?:funicul|mensus)'),
    (4, r'\bBaana\b|\bRechab\b|\bRecab\b|Isboseth .{0,100}(?:caput|occis|interfect)|caput Isboseth|Mephiboseth .{0,40}(?:claud|nutrix)'),
    (3, r'Abner .{0,100}(?:Joab|occis|interfect|planx|funus|sepult)|(?:Joab|Abisai) .{0,60}Abner|[Nn]umquid ut mori solent ignavi|mori solent ignavi|Michol .{0,60}(?:Phaltiel|restitu)|\bPhaltiel\b'),
    (2, r'\bAsael\b|\bIsboseth\b|\bIsbaal\b|\bIsh-?boshet\b|Hebron .{0,60}(?:David|unxer|regem)|Jabes Galaad .{0,60}David|piscin\w+ Gabaon|\bAbner\b'),
    (1, r'[Qq]uomodo ceciderunt fortes|montes Gelboe|Gelboe .{0,60}(?:ros|pluvia)|super Saul et Jonath\w+|Saul et Jonathas,? amabiles|David .{0,60}(?:planx|lament|luxit|luctu\w*) .{0,60}(?:Saul|Jonath\w+)|(?:planctus|lamentatio|threnos|lamentum) David|Amalecit\w+ .{0,100}(?:diadema|armill|nuntiu|David)|diadema .{0,60}Saul|armillam .{0,60}Saul|\bdoleo super te,? frater mi Jonatha'),
]


def rodar(grupo, arquivo, titulo, autor, curto, obras, por_obra=4, nota_extra='', regras=None, cap_pistas=None, so_citacoes=False):
    """Corta as passagens de `obras` e grava `arquivo` em cada capítulo achado; ausentes nos demais."""
    res = achar(obras, regras or REGRAS, por_obra=por_obra, so_citacoes=so_citacoes)
    n, tot = 0, 0
    for cap in C.CAPS:
        tr = res.get(cap)
        if not tr:
            C.ausente(cap, grupo, f'{curto}: nenhuma passagem localizada sobre 2 Sm {cap} nas obras varridas (citação de Migne ou palavra-chave).')
            continue
        kb = gravar_cap(cap, arquivo, titulo, autor, obras, tr, curto=curto, nota_extra=nota_extra)
        n += 1
        tot += len(tr)
        print(f'2 Sm {cap:2d}: {len(tr)} trecho(s) {kb // 1024} KB')
    for cap, linha in (cap_pistas or {}).items():
        C.pista(cap, grupo, linha)
    C.gravar_extras(grupo)
    C.finalizar()
    print(n, 'arquivos;', tot, 'trechos')
    return n
