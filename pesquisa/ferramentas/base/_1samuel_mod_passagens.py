"""Auxiliar do grupo `mod` (I Samuel): passagens de obras latinas que citam I Samuel (I Regum), cortadas por parágrafo, por capítulo.

Dois sinais, como em _rute_mod_passagens.py: (1) citações de Migne «(I Reg. XVII, 4)» (notas «N: (I Reg. …)», que apontam o parágrafo da chamada [N], e
citações entre parênteses no próprio texto); o capítulo é o da Vulgata, convertido para o hebraico/Nova Vulgata (Vg 20,43 = hebr. 21,1; Vg 23,29 = hebr. 24,1; o resto muda só
o versículo); (2) palavras-chave distintivas por capítulo (REGRAS; APROXIMADO). Corte: o parágrafo (bloco entre linhas em branco, com o bloco de notas que o segue),
limitado a ~3500 caracteres em volta do achado. Máximo de `por_obra` trechos por (capítulo, obra), citações de Migne primeiro.
"""
import glob, os, re, shutil
import _1samuel_comum as C

CIT = re.compile(r'\(\s*(?:lib\.\s*)?(?:I|1|Prim\w*)\.?\s*(?:Reg|Sam)\w*\.?\s*,?\s*([IVXLivxl]+|\d+)\s*\.?\s*(?:,\s*([\d]+))?', re.I)
NOTA_RE = re.compile(r'^\s*(_{5,}|\d+: \()')
NOTALIN = re.compile(r'^\s+(\d+): \(')
OUTROS = os.path.expanduser('~/Geremias/Software MEU/taioe/biblia/pesquisa/cache')  # caches de outros livros (só leitura)
EXCL = re.compile(r'Judaei|Judaeor')


def garantir(idno):
    """Põe cc_<idno>.txt no cache de I Samuel (copia de outro cache, se houver; senão baixa)."""
    nome = f'cc_{idno}.txt'
    if not os.path.exists(C.caminho(nome)):
        for f in glob.glob(os.path.join(OUTROS, '*', nome)) + glob.glob(os.path.join(OUTROS, '*', '*', nome)):
            os.makedirs(C.CACHE, exist_ok=True)
            shutil.copy(f, C.caminho(nome))
            break
    return C.cc_linhas(idno)


def converter(cap, v):
    """Capítulo hebraico (NV) do cap./v. da Vulgata."""
    if cap == 20 and v and v >= 43:
        return 21
    if cap == 23 and v and v >= 29:
        return 24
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

        # notas de Migne: «N: (I Reg. XVII, 4)» aponta o parágrafo da chamada [N]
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
        'Obra': 'passagens sobre I Samuel em: ' + '; '.join(sorted({obras[t[0]][0] for t in trechos})),
        'Passagem': f'1 Sm {cap}; {len(trechos)} trecho(s) (colunas da PL no rótulo de cada um)',
        'Edição': ' e '.join(f'PL {v}' for v in sorted(vols, key=str)) + ' (Migne, Patrologia Latina; texto do Corpus Corporum; as colunas estão no rótulo de cada trecho)',
        'Fonte': 'https://mlat.uzh.ch/ (Corpus Corporum, PL): idno ' + ', '.join(str(i) for i in sorted({t[0] for t in trechos})),
        'Cobre': f'1 Sm {cap}: só os parágrafos de outras obras em que cita ou comenta este capítulo (corte por citação de Migne ou palavra-chave: aproximado)' + extra_cob,
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte APROXIMADO: cada trecho é o parágrafo em que o autor cita I Samuel (I Reg.; citação de Migne «(I Reg. N, v)» ou palavra-chave), com as notas de Migne; '
            'o parágrafo pode tratar também de outros assuntos e a atribuição do capítulo pode errar (palavras-chave como Goliath, Abigail, Dagon valem só por esse nome: conferir o capítulo exato; '
            'numeração de Migne = Vulgata, convertida à Nova Vulgata). ' + nota_extra)
    C.gravar(cap, arquivo, titulo, campos, corpo, nota)
    return len(corpo)


# ---------------------------------------------------------------- palavras-chave distintivas por capítulo (APROXIMADO)
REGRAS = [
    (28, r'[Pp]ythonissa|[Pp]ythonis\b|ventriloqu|\bAndor\b|\bEndor\b|\bAendor\b|Samuelis? (?:excitat|suscitat|evocat|imago|phantasm)|[Ss]amuel .{0,40}(?:excitat|suscitat|evocat) .{0,40}(?:ab inferis|a mortuis)|mulier .{0,30}(?:pythonem|ventriloq)'),
    (17, r'Goliath|Golias|Goliad|[Ff]unda .{0,80}(?:David|lapid)|David .{0,60}\bfunda\b|quinque lapides|lapides limpidissimos'),
    (25, r'\bNabal\b|\bAbigail\b|\bAbigael\b'),
    (5, r'\bDagon\b(?=.{0,200}(?:arc|Philisth|Allophyl|Azot))|(?:arc|Philisth|Allophyl|Azot).{0,200}\bDagon\b'),
    (4, r'\bIchabod\b|Aphec\b|arca (?:Dei|Domini|foederis|testamenti) .{0,40}(?:capta|a Philisth|ab Allophyl)|capta .{0,30}arca'),
    (6, r'plaustr\w+ .{0,80}(?:vacc|arc)|vaccae .{0,60}arc|Bethsamit|Bethsames\b.{0,80}arc|arc\w+ .{0,80}Bethsames'),
    (22, r'\bDoeg\b|\bDoec\b|\bAbiathar\b|\bAbiathar\b|Adullam|Odollam|Adollam'),
    (21, r'\bAchimelech\b|\bAchimelec\b|\bAhimelech\b|\bAchis\b|Abimelech .{0,60}(?:David|panes|sacerdos)|panes propositionis .{0,80}David|David .{0,80}panes propositionis|immutavit vultum|mutavit os suum|gladium Goliath'),
    (18, r'\bMichol\b(?!.{0,60}(?:statu|fenestr))|Michol .{0,60}(?:David|uxor|filia Saul|praeputi)|\bMerob\b|centum praeputia|Saul .{0,50}mille.{0,50}decem milia|decem milia .{0,40}David'),
    (19, r'Naioth|Najoth|Naiot|Michol .{0,60}(?:statu|fenestr)|statuam .{0,40}(?:lecto|Michol)|inter prophetas.{0,40}Saul|Saul .{0,40}inter prophetas'),
    (20, r'neomeni\w+ .{0,60}(?:Jonath|David|Saul)|sagitt\w+ .{0,60}Jonath|Jonath\w+ .{0,100}sagitt|lapidem Ezel|Ezel\b'),
    (26, r'\bAbisai\b|\bAbessa\b|\bAbessai\b|scyphum .{0,60}(?:David|Saul)|lanceam .{0,60}(?:David|Saul|Abisai)|dormient\w+ Saul|Saul dormien'),
    (24, r'Engaddi|Engaddi|oram chlamydis|oram (?:pallii|vestimenti) Saul|christum Domini .{0,80}(?:Saul|David)|(?:Saul|David) .{0,80}christum Domini|Christus Domini .{0,40}(?:Saul|David)|(?:Saul|David) .{0,100}in spelunca'),
    (23, r'\bCeila\b|\bKeila\b|\bCila\b|\bZiph(?:aei|aeis|eis|eus)\b|Ziphaeis'),
    (27, r'\bSiceleg\b|\bZiceleg\b|\bSicelech\b|David .{0,60}(?:Achis|Geth) .{0,60}(?:fugit|transivit)'),
    (30, r'\bBesor\b|Aegyptius (?:puer|adolescens) .{0,60}David|David .{0,60}Amalecit'),
    (31, r'Gelboe|Gelboë|Gilboa|Galboe|Saul .{0,60}(?:irruit|incubuit) .{0,30}gladi|Saul .{0,60}semetipsum (?:occidit|interfecit)|Saul .{0,50}sibi mortem|mors Saul|Saul .{0,50}interfectus est|Bethsan'),
    (15, r'\bAgag\b|Amalec .{0,120}(?:Saul|Agag|Samuel|devot|anathem)|(?:Saul|Samuel) .{0,120}Amalec|melior est obedientia|melior est .{0,10}oboedientia|oboedientia .{0,20}victim\w+|quasi peccatum ariolandi|peccatum ariolandi|peccatum (?:repugnandi|ariolandi)|Saul .{0,60}(?:reprobat|repulsus|abiect|spretus|reiectus)|scidit .{0,20}oram|paenitet .{0,30}(?:Deus|Dominus)? .{0,30}Saul'),
    (13, r'[Ss]tulte egisti|virum secundum cor suum|virum juxta cor (?:suum|meum)|virum secundum cor (?:meum|Dei)|Saul .{0,80}holocaust|holocaust\w+ .{0,60}Saul|Machmas|Michmas'),
    (14, r'Jonath\w+ .{0,100}(?:armigera|armiger|favum|mel\b|mellis|virga|gustav)|armiger Jonath|mel\w* .{0,60}Jonath|Jonath\w+ .{0,60}mel\w*|jejunium .{0,40}Saul|juramentum Saul'),
    (16, r'[Uu]nxit David|David .{0,50}(?:ungu|unct\w+) .{0,40}(?:Samuel|rex)|cornu olei|homo videt in facie|homo enim videt|vident .{0,30}in facie|Dominus autem intuetur cor|spiritus malus .{0,60}Saul|Saul .{0,60}spiritus (?:malus|nequam)|(?:cithara|psalterio) .{0,80}Saul|Saul .{0,80}(?:cithara|citharam)|\bIsai\b.{0,80}David|David .{0,40}\bIsai\b|Isai .{0,40}filii'),
    (1, r'\bElcana\b|\bHelcana\b|Phenenna|Ramathaim|Anna .{0,100}(?:orav|vot\w+ vovit|sterilis|ebri|Heli|Samuel natus|lactav)|Anna .{0,40}mater Samuel|mater Samuel|Samuelis mater|(?:Anna|Annae) .{0,30}(?:oratio|precatio)|Annae (?:uxoris Elcana|sterilitas|fecunditas)|sterilis peperit plurimos'),
    (2, r'[Cc]anticum Annae|Annae canticum|cantic\w+ .{0,30}\bAnna\b|\bAnna\b .{0,40}cantic|[Ee]xsultavit cor meum in Domino|Dominus mortificat et vivificat|Dominus mortificat|suscitat de pulvere|filii Heli|Ophni|Hophni|Ophni et Phinees|Phinees .{0,40}Ophni|fuscinul\w+|ephod lineo.{0,30}puer|tunicam parvam .{0,40}Anna|Heli sacerdot(?:is|e|i)?\b(?!.{0,20}Heli)|Heli .{0,60}(?:filios|filiis|sacerdos)|sacerdotem fidelem|homo Dei .{0,40}Heli|Heli.{0,40}homo Dei'),
    (3, r'Samuel,? Samuel|[Ll]oquere,? Domine|puer Samuel|Samuel .{0,60}(?:dormi\w+|vocat\w+|vocem) .{0,60}(?:Heli|templo)|lucerna Dei|rarus erat sermo|sermo Domini .{0,30}pretiosus|Samuel .{0,50}puer .{0,50}(?:Heli|vision)'),
    (7, r'lapis adjutorii|lapidem adjutorii|Eben-?ezer|Abenezer|Hucusque adjuvit|Masphath|Mispha.{0,60}Samuel|Samuel .{0,60}Masphath|Samuel .{0,80}agnum lactentem'),
    (8, r'constitue nobis regem|[Jj]us regis|[Ii]us regis|non te abjecerunt|me abjecerunt ne regnem|Samuel .{0,60}(?:filii|filiis) .{0,40}(?:Joel|Abia)|\bJoel et Abia\b'),
    (9, r'asin(?:as|ae) (?:patris|Cis|perdit)|Saul .{0,60}asin|asin\w+ .{0,60}Saul|\bCis\b.{0,60}Saul|Saul .{0,40}\bCis\b|Samuel .{0,60}(?:videns|prophetae) .{0,60}Saul|Saul .{0,60}Samuel .{0,60}(?:videns|vidente)|Videns .{0,40}Samuel'),
    (10, r'(?:an|num|et) Saul inter prophetas|Saul inter prophetas|Saul .{0,60}(?:inter prophetas|unctus est|unxit Saul|unxit eum)|Samuel .{0,60}(?:unxit|unctio) .{0,40}Saul|[Uu]nxit .{0,20}Saul|lenticulam olei|ampullam olei|Saul .{0,60}inter vasa|sortem .{0,40}Saul'),
    (11, r'\bNaas\b|\bNahas\b|Jabes Galaad|Jabes-Galaad|oculos dextros|Saul .{0,40}boves|boves .{0,40}Saul|frusta .{0,20}boum'),
    (12, r'testis est Dominus|Samuel .{0,60}tonitr|tonitru\w+ .{0,60}(?:pluvi|messis|Samuel)|messis triticea|Samuel .{0,80}(?:non declinetis|ne declinetis)|cuius bovem|cujus bovem|cujus asinum|cuius asinum'),
    (29, r'\bAchis\b.{0,80}(?:satrap|principes Philisth)|principes Philisthinorum .{0,80}David|(?:satrap|princip)\w+ .{0,60}\bAchis\b'),
]


def rodar(grupo, arquivo, titulo, autor, curto, obras, por_obra=4, nota_extra='', regras=None, cap_pistas=None, so_citacoes=False):
    """Corta as passagens de `obras` e grava `arquivo` em cada capítulo achado; ausentes nos demais."""
    res = achar(obras, regras or REGRAS, por_obra=por_obra, so_citacoes=so_citacoes)
    n, tot = 0, 0
    for cap in C.CAPS:
        tr = res.get(cap)
        if not tr:
            C.ausente(cap, grupo, f'{curto}: nenhuma passagem localizada sobre 1 Sm {cap} nas obras varridas (citação de Migne ou palavra-chave).')
            continue
        kb = gravar_cap(cap, arquivo, titulo, autor, obras, tr, curto=curto, nota_extra=nota_extra)
        n += 1
        tot += len(tr)
        print(f'1 Sm {cap:2d}: {len(tr)} trecho(s) {kb // 1024} KB')
    for cap, linha in (cap_pistas or {}).items():
        C.pista(cap, grupo, linha)
    C.gravar_extras(grupo)
    C.finalizar()
    print(n, 'arquivos;', tot, 'trechos')
    return n
