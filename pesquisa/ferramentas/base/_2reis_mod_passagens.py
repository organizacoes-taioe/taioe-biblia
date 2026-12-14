"""Auxiliar do grupo `mod` (II Reis): passagens de obras latinas que citam II Reis (IV Regum), cortadas por parágrafo, por capítulo.

Dois sinais, como em _rute_mod_passagens.py: (1) citações de Migne «(IV Reg. XII, 4)» (notas «N: (IV Reg. …)», que apontam o parágrafo da chamada [N], e
citações entre parênteses no próprio texto); o capítulo é o da Vulgata, convertido para o hebraico/Nova Vulgata (Vg 11,21 = hebr. 12,1; Vg 12,N = hebr. 12,N+1; o capítulo só muda no 11/12); (2) palavras-chave distintivas por capítulo (REGRAS; APROXIMADO). Corte: o parágrafo (bloco entre linhas em branco, com o bloco de notas que o segue),
limitado a ~3500 caracteres em volta do achado. Máximo de `por_obra` trechos por (capítulo, obra), citações de Migne primeiro.
"""
import glob, os, re, shutil
import _2reis_comum as C

CIT = re.compile(r'\(\s*(?:lib\.\s*)?(?:IV|4|Quart\w*)\.?\s*Reg\w*\.?\s*,?\s*([IVXLivxl]+|\d+)\s*\.?\s*(?:,\s*([\d]+))?', re.I)
NOTA_RE = re.compile(r'^\s*(_{5,}|\d+: \()')
NOTALIN = re.compile(r'^\s+(\d+): \(')
OUTROS = os.path.join(C.RAIZ, 'cache')  # caches de outros livros (só leitura; 'cache' é link para o da pasta principal)
EXCL = re.compile(r'Judaei|Judaeor')


def garantir(idno):
    """Põe cc_<idno>.txt no cache de II Reis (copia de outro cache, se houver; senão baixa)."""
    nome = f'cc_{idno}.txt'
    if not os.path.exists(C.caminho(nome)):
        for f in glob.glob(os.path.join(OUTROS, '*', nome)) + glob.glob(os.path.join(OUTROS, '*', '*', nome)):
            os.makedirs(C.CACHE, exist_ok=True)
            shutil.copy(f, C.caminho(nome))
            break
    return C.cc_linhas(idno)


def converter(cap, v):
    """Capítulo hebraico (NV) do cap./v. da Vulgata."""
    if cap == 11 and v and v >= 21:
        return 12  # Vg 11,21 = hebr. 12,1; Vg 12,N = hebr. 12,N+1 (mesmo capítulo)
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

        # notas de Migne: «N: (IV Reg. XII, 4)» aponta o parágrafo da chamada [N]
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
        'Obra': 'passagens sobre II Reis em: ' + '; '.join(sorted({obras[t[0]][0] for t in trechos})),
        'Passagem': f'2 Rs {cap}; {len(trechos)} trecho(s) (colunas da PL no rótulo de cada um)',
        'Edição': ' e '.join(f'PL {v}' for v in sorted(vols, key=str)) + ' (Migne, Patrologia Latina; texto do Corpus Corporum; as colunas estão no rótulo de cada trecho)',
        'Fonte': 'https://mlat.uzh.ch/ (Corpus Corporum, PL): idno ' + ', '.join(str(i) for i in sorted({t[0] for t in trechos})),
        'Cobre': f'2 Rs {cap}: só os parágrafos de outras obras em que cita ou comenta este capítulo (corte por citação de Migne ou palavra-chave: aproximado)' + extra_cob,
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte APROXIMADO: cada trecho é o parágrafo em que o autor cita II Reis (IV Reg.; citação de Migne «(IV Reg. N, v)» ou palavra-chave), com as notas de Migne; '
            'o parágrafo pode tratar também de outros assuntos e a atribuição do capítulo pode errar (palavras-chave como Goliath, Abigail, Dagon valem só por esse nome: conferir o capítulo exato; '
            'numeração de Migne = Vulgata, convertida à Nova Vulgata). ' + nota_extra)
    C.gravar(cap, arquivo, titulo, campos, corpo, nota)
    return len(corpo)


# ---------------------------------------------------------------- palavras-chave distintivas por capítulo (APROXIMADO; a primeira que casar vale)
REGRAS = [
    (2, r'duplex spiritus|duplicem spiritum|spiritus tuus duplex|duplici spiritu|in spiritu duplici|currus igneus|curru igneo|equi ignei|currum igneum|currus Israel et auriga|raptus Eliae|raptus Elia|assumptio Eliae|assumptus est Elias|Elias .{0,100}(?:raptus|assumptus|turbine|turbinem)|(?:turbine|turbinem) .{0,80}Elias|Elias .{0,80}pallium|pallium .{0,80}(?:Elia|Eliae|Elisae|Elisaeus|Eliseus)|\bmelote\w*|Eliseus .{0,60}Iordan\w+|aquas .{0,40}(?:Iordanis|Iordanem) .{0,60}(?:Elias|Eliseus|pallio)|ascende calve|\bcalve\b|duo ursi|duos ursos|duabus ursis|quadraginta duos pueros|pueri parvi .{0,60}Bethel|sanavit aquas|mitte sal|sale .{0,30}(?:aquas|fontem)|filii prophetarum .{0,60}(?:Iericho|Bethel)'),
    (1, r'Ochozias|Ochosias|Ochozias|Beelzebub .{0,60}Accaron|deum Accaron|Accaron\b|vir pilosus|zona pellicea|zona pellicia|quinquagenari\w+ .{0,80}(?:Elias|Eliae|ignis)|(?:Elias|Eliae) .{0,80}quinquagenari\w+|descendat ignis de (?:caelo|coelo)|ignis de (?:caelo|coelo) .{0,60}quinquagenari\w+|Elias .{0,80}(?:ignem|ignis) .{0,40}(?:duos|duo) .{0,40}(?:quinquagenari|principes)|nuntios Ochoziae'),
    (3, r'\bIoram\b .{0,100}(?:Mesa|Moab|Iosaphat|Edom)|\bMesa\b.{0,60}(?:rex|Moab)|rex Moab|regem Moab|\bMoabit\w+ .{0,80}(?:Ioram|Israel|rex)|fossas .{0,60}(?:aqu|torrent|plen)|fossae .{0,40}aqua|(?:psalten|psaltem) .{0,60}(?:Eliseus|Elisaeus|vir Dei)|adducite mihi psaltem|aquae .{0,30}(?:rubr|sanguin)\w+ .{0,60}(?:Moab|solis)|filium suum primogenitum .{0,80}(?:Moab|murum|holocaust)|holocaustum super murum|primogenit\w+ .{0,40}regis Moab|Iosaphat .{0,60}(?:Eliseus|Elisaeus)|Eliseus .{0,60}Iosaphat'),
    (4, r'uxor de uxoribus prophetarum|mulier .{0,60}(?:uxor|vidua) .{0,60}prophetae|vidua .{0,100}(?:Eliseus|Elisaeus|Elisaei|Elisei)|(?:Eliseus|Elisaeus) .{0,100}vidua|creditor\w* .{0,80}(?:filios|duos filios)|lecythus .{0,40}oleo?|vasa (?:vacua|vasa)\b|vasa vacua|oleum .{0,50}(?:multiplic|vasa)|\bSunamit\w+|\bSunem\b|\bSunam\b|mulier Sunamitis|cenaculum parvum|cenaculum .{0,50}(?:lectulum|mensam)|caput meum doleo|puer .{0,60}(?:oscitavit|septies)|oscitavit|os suum super os|Giezi .{0,60}baculum|baculum .{0,40}Giezi|mors in olla|colocynthid\w+|\bcolocynth\w+|viginti panes|panes primitiarum|panes hordeacios|centum viris'),
    (5, r'\bNaaman\b|\bNaamam\b|\bNaaman\w+|leprosus Syr\w+|leprosum Syr\w+|\bAbana\b|\bPharphar\b|(?:septies|septem vicibus) .{0,40}Iordan\w*|Iordan\w* .{0,40}(?:septies|septem vicibus)|lavare in Iordane|lavit in Iordane|caro pueri parvuli|Giezi\b|\bGiezi\w*|\bGehezi\b|\bGehazi\b|duo talenta|onus duorum burdonum|Rhemmon|Remmon|lepra Naaman|\bNaaman\b'),
    (6, r'(?:ferrum|securis) .{0,60}(?:natavit|supernatavit|aquis|Iordan)|natavit .{0,30}ferrum|supernatavit|ferrum securis|securi\w* .{0,40}(?:Iordan|cecidit|ferrum)|Dothain|Dothan|aperi oculos|oculos .{0,40}(?:aperuit|apertos) .{0,60}(?:puer|currus|equi)|plures nobiscum sunt quam cum illis|plures sunt nobiscum|caecitate percutiat|caecitate .{0,60}Syr\w+|caput asini|stercoris columbarum|filium meum coxerunt|comedimus filium|(?:mulieres|mulier) .{0,60}filium .{0,60}(?:coxer|comed)|fames magna in Samaria|obsidione .{0,60}Samaria|Benadad .{0,60}Samaria|currus .{0,40}(?:ignei|igneus) .{0,60}(?:Eliseus|Elisaeus|Elisaei)|equi et currus ignei'),
    (7, r'modius similae|duo modii hordei|\bstatera\b.{0,60}Samaria|quattuor viri leprosi|quattuor leprosi|quatuor leprosi|leprosi .{0,80}(?:Syr\w+|castra|ingress)|sonitum curruum|sonitus curruum|castra Syriae|castra Syrorum|conculcavit eum populus|conculcatus .{0,40}in porta|cataractas in caelo|cataractas .{0,20}(?:caelo|coelo)|princeps .{0,60}(?:non comedes|oculis tuis videbis)|tribunus .{0,60}(?:cataract|conculc)'),
    (8, r'septem annis .{0,60}(?:fames|famem)|fames .{0,60}septem annis|Sunamit\w+ .{0,60}(?:agros|domum|Giezi|rex)|Hazael .{0,100}(?:Benadad|Eliseus|Elisaeus|rex Syriae)|(?:Benadad|Eliseus) .{0,100}Hazael|\bHazael\b|quadraginta cameli|quadraginta camelos|stragulum|stratum .{0,40}Hazael|flevit vir Dei|flevit Eliseus|(?:quid est servus tuus canis|servus tuus canis)|canis mortuus|\bLobna\b|\bAthali\w+ .{0,60}(?:filia Achab|Ioram|Ochozias)|Ioram .{0,80}(?:filia Achab|Athalia|Edom)|Edom .{0,40}(?:rebell|recessit)|Ochozias filius Ioram|\bIoram\b.{0,60}Ochozias'),
    (9, r'\bIehu\b.{0,100}(?:unct\w+|Ramoth|ungu\w+|insan\w+|Iezabel|Ioram|Ochozias|curr\w+)|(?:unct\w+|unxit|unguent\w+|lenticul\w+ olei) .{0,60}\bIehu\b|lenticulam olei|\blenticula olei|filius prophetarum .{0,60}(?:Iehu|Ramoth)|insanus iste|Iezabel .{0,100}(?:fenestr|depinx|stibi|oculos|canes|equ\w+|praecipit)|(?:fenestr\w+|depinx\w+|stibio|stibium) .{0,80}Iezabel|praecipitate eam|canes comederunt|calvariam|\bcalvaria\b|pax Iehu|quid tibi et paci|Naboth .{0,60}(?:Iehu|Ioram)|agro Naboth|agro .{0,20}Naboth|Iezrahel .{0,80}(?:Iehu|Ioram|Ochozias)|Ochozias .{0,80}(?:Iehu|sagitt|curr)|Ioram .{0,80}(?:Iehu|sagitt)|Iezabel'),
    (10, r'septuaginta filii|septuaginta .{0,30}(?:filii|filios) .{0,60}Achab|capita .{0,40}(?:filiorum|filios) .{0,40}(?:Achab|regis)|duos acervos|duos cumulos|capita .{0,60}cophin\w+|cophin\w+ .{0,40}capit\w+|\bIonadab\b|\bIonadab\w*|filius Rechab|\bRechab\w*|\bRechabit\w+|sacerdotes Baal|prophetas Baal|aedem Baal|fanum Baal|latrinas|zelum meum|vitulos aureos .{0,60}Iehu|Iehu .{0,100}(?:Baal|vitul|zelum|Ionadab)|\bIehu\b'),
    (11, r'\bAthali\w+\b|\bAthalia\b|\bIoiada\b|\bIoiadae\b|Ioiada .{0,60}(?:sacerdos|Ioas|coniurat)|\bIosaba\b|\bIosabeth\b|Iosaba|Iosabeth|Ioas .{0,80}(?:septem annos|septennis|abscond|latuit|abscondit)|septem annos .{0,60}Ioas|(?:abscondit|absconditus|latuit) .{0,60}Ioas|\bMathan\b.{0,60}Baal|sacerdotem Baal|diadema et testimonium|diadema .{0,30}testimonium|vivat rex|viva(?:t)? rex|coniuratio|coniurat\w+ .{0,60}(?:Athali|Ioiada)|Athali\w+ .{0,60}(?:occisa|interfect|regn|regin|filiorum|semen regium|filios)|regnum .{0,40}Athali|Athaliam'),
    (12, r'pecunia\w* sanctorum|pecuniam .{0,60}(?:sanctorum|templi)|instaurent sartatecta|sartatecta|gazophylac\w+ .{0,60}(?:foramen|Ioiada|sacerdot)|foramen .{0,60}gazophylac\w+|foramen de super|\bIozachar\b|\bIozabad\b|Ioas .{0,100}(?:templ\w+|sacerdot\w+|pecuni\w+|restaur\w+|instaur\w+)|templ\w+ .{0,80}Ioas|Hazael .{0,100}(?:Geth|Gath|Hierusalem|Ioas)|Ioas .{0,60}(?:Hazael|Syriae)|Ioas .{0,60}(?:occisus|interfect\w+|coniurat\w+)|Ioas .{0,60}Ioiada|Ioiada .{0,60}Ioas|Sabaa\b|Zabad\b|Ioas rex'),
    (13, r'sagittam salutis|sagitta salutis|sagittam .{0,40}(?:Elisaeus|Eliseus|Domini)|percute iaculo terram|percutere .{0,30}quinquies|quinquies .{0,40}(?:percuss|Syr)|ossa Elisei|ossa Elisaei|ossa Eliseus|ossa Elisaeus|ossa .{0,40}(?:Elisaei|Elisei)|(?:mortuus|cadaver) .{0,80}ossa .{0,40}(?:Elis|vir Dei)|ossa .{0,40}(?:tetigit|contigit) .{0,40}(?:mortuus|cadaver|revixit)|reviximus|revixit\b.{0,60}ossa|latrunculi|latrones .{0,60}Moab|\bIoachaz\b|Ioachaz filius Iehu|Ioas .{0,80}(?:Eliseus|Elisaeus|Elisaei|aegrot\w+)|(?:Eliseus|Elisaeus) .{0,80}Ioas|aegrotabat Eliseus|Eliseus .{0,60}infirm\w+|Hazael .{0,60}Ioachaz|currus Israel et auriga eius .{0,60}(?:Ioas|Elis)'),
    (14, r'\bAmasias\b|\bAmasia\b|non morientur patres pro filiis|patres pro filiis|carduus .{0,60}cedr|carduus Libani|cedrum Libani|\bBethsames\b|valle Salinarum|\bIecthehel\b|Ionas filius Amathi|Ionas filius Amathi|Ionae filii Amathi|Ieroboam filius Ioas|Ieroboam secundus|Ieroboam .{0,60}(?:Hemath|Emath)|Hemath .{0,40}Ieroboam|Lachis\b|mare solitudinis|a introitu Emath|Ioas .{0,60}Amasias'),
    (15, r'\bAzarias\b.{0,100}(?:leprosus|lepra|domo libera|regn|Ioatham|Ozias)|\bOzias\b.{0,100}(?:leprosus|lepra|domo libera|templ|sacerdot|Ioatham)|(?:leprosus|lepra) .{0,60}(?:Ozias|Azarias|Ozia)|domo libera|domus libera|\bManahem\b|\bPhul\b|\bPhaceia\b|\bPhacee\b|\bPhacee filius Romeliae|\bSellum\b.{0,60}(?:Iabes|Zacharias|Israel|regn)|\bZacharias\b.{0,60}(?:Ieroboam|rex Israel|quarta generatio)|Theglathphalasar|Teglathphalasar|Thiglath|Tiglath|\bIoatham\b|quarta generatio|Osee filius Ela|\bOsee\b .{0,40}Phacee'),
    (16, r'\bAchaz\b.{0,120}(?:rex|regn|altar|idol|filium|Rasin|Damasc|Theglath)|\bAchaz\b|\bAcha\w+\b.{0,40}Rasin|transduxit filium suum per ignem .{0,40}Achaz|Rasin\b.{0,80}(?:Phacee|Syriae|Achaz)|Phacee .{0,60}Rasin|altare .{0,60}(?:Damasc\w+|Achaz)|Damasc\w+ .{0,60}altare|Urias .{0,40}(?:sacerdos|altare)|luteres .{0,40}(?:Achaz|mare|boves)|mare aeneum .{0,40}Achaz|\bmare\b.{0,60}\bboves\b'),
    (17, r'\bOsee\b.{0,60}(?:Salmanasar|filius Ela|rex Israel|Sua rex)|\bSalmanasar\b|\bSalmanassar\b|\bSalmanazar\b|rex Assyriorum .{0,60}Samari\w+|\bSua rex Aegypti|transtulit .{0,40}Israel|Israel .{0,40}transl\w+ .{0,40}Assyri|translat\w+ .{0,40}decem tribus|decem tribus .{0,60}(?:Assyri|Salmanasar|transl\w+|captiv\w+)|captivitas .{0,40}decem tribuum|\bCutha\b|\bCuthaei\b|\bCuthaeos\b|\bCuthaeus\b|\bCuthit\w+|\bSamaritan\w+ .{0,60}(?:leon\w+|Cutha|dei|deos|Assyri|gentes)|(?:leon\w+) .{0,60}(?:Samari\w+|Assyri|Cutha|gentes)|\bNergel\b|\bNergal\b|\bAsima\b|\bTharthac\b|\bNebahaz\b|\bSocothbenoth\b|\bAnamelech\b|\bAdramelech\b.{0,60}Sepharvaim|Hamath .{0,40}Arphad|Sepharvaim|fecerunt sibi deos|(?:unum|unus) de sacerdotibus .{0,60}(?:captiv|Samari|Bethel)|Hoseas filius Ela|duos vitulos|unum de sacerdotibus'),
    (18, r'\bEzechias\b.{0,120}(?:serpent\w+|Nohestan|Sennacherib|Rabsac\w+|Hierusalem|Assyri|fiduci\w+|arundin\w+)|serpent\w* aene\w+|\bNohestan\b|Nehustan|\bSennacherib\b|\bSennacherib\w*|\bRabsaces\b|\bRabsac\w+|\bRabsace\b|\bRapsaces\b|\bRabsaris\b|baculum arundineum|baculum .{0,30}arundineum|arundine\w+ .{0,40}(?:confractum|Aegypt)|syriace|Syriace|iudaice|Iudaice|triginta talenta|\bEliacim\b.{0,80}(?:Helciae|Sobna|Sebna|Rabsac)|Sobnas?\b|Sebna\b|aquam .{0,60}cisternae suae|cisternae suae|Ezechias .{0,60}(?:regnare|regnavit)|Ezechias .{0,40}Assyri|(?:destruxit|confregit) .{0,60}(?:excelsa|lucos|statuas)|Ezechias .{0,60}sperav\w+ in Domino'),
    (19, r'angelus Domini .{0,100}(?:castra|Assyri\w+|centum octoginta)|centum octoginta quinque milia|centum octoginta quinque|185\.?000|(?:Assyri|Sennacherib) .{0,80}(?:angelus|exercitus .{0,30}(?:percuss|occis|strag))|Ezechias .{0,100}(?:saccum|saccis|saccus|scidit vestimenta|epistolam|litteras|templum)|expandit eas coram Domino|epistolam .{0,40}Ezechias|Ezechias .{0,60}epistolam|litteras .{0,40}Rabsac\w+|virgo filia Sion|filia Sion .{0,40}(?:caput|virgo)|caput movit|caput .{0,30}movit|\bNesroch\b|\bNesrach\b|\bNesroc\b|\bAdramelech\b|\bSarasar\b|\bSarasar\w*|radicem deorsum|mittam circulum|circulum in naribus|Isaias .{0,100}Ezechia\w*|Ezechias .{0,100}Isai\w+|\bTharaca\b|\bTarhaca\b|zelus Domini exercituum|exterminat\w+ .{0,40}(?:Sennacherib|Assyri)'),
    (20, r'aegrotavit Ezechias|aegrotavit .{0,40}Ezechias|Ezechias .{0,80}(?:aegrot\w+|infirm\w+|morti\w+|mori|morbo)|infirmatus est Ezechias|dispone domui tuae|dispone .{0,10}domui|convertit faciem suam ad parietem|faciem .{0,30}ad parietem|ad parietem .{0,40}(?:orav|Ezechias)|massam ficorum|massa ficorum|massam .{0,20}ficorum|horologi\w+ Achaz|horologio Achaz|horologium Achaz|umbra .{0,40}(?:decem|lineis|gradus|horologi|retrocess|retrorsum)|retrocess\w+ .{0,40}(?:umbr|sol)|decem lineis|decem gradus|quindecim annos .{0,60}(?:vitae|dies|Ezech)|Ezechias .{0,80}quindecim|quindecim anni\w* .{0,40}(?:vitae|dierum)|\bMerodach\b|\bBaladan\b|Berodach|Merodach Baladan|thesauros .{0,60}(?:Babylon\w+|Ezech)|(?:legat\w+|nuntios|epistolas) .{0,60}(?:Babylon|Merodach|Baladan)|Babylon\w+ .{0,60}(?:legat\w+|nuntii|epistolas) .{0,60}Ezech|Ezechias .{0,100}(?:Babylon|nuntii|legati|thesauros)|bonum verbum Domini|pax et veritas in diebus meis|aquaeductum|piscinam et aquaeductum'),
    (21, r'\bManasses\b.{0,100}(?:rex|regn|idol|pyth\w+|sanguin\w+|filium|ignem|lucum|duodecim|Hierusalem)|\bManasses rex|pythones .{0,60}(?:ariol|aruspic)|python\w+ .{0,40}(?:ariolos|aruspic|fecit)|ariolos .{0,40}(?:fecit|instituit)|transduxit filium suum per ignem|filium suum .{0,30}per ignem|\blucum\b.{0,60}(?:Baal|Astarthe|Asera|Manass)|\blucus\b.{0,60}(?:Baal|Astarthe|Asera|Manass)|sanguinem innoxium|sanguine innoxio|\bAmon\b.{0,80}(?:rex|regn|Iosias|Manasses|filius)|funiculum Samariae|filo Samariae|pondus domus Achab|pondus domus Achab|ut deleri solent tabulae|deleri solent tabulae|tabulae .{0,30}deleri|delebo Hierusalem|Hephsiba|Hesphiba|\bMesullemeth\b|\bHarus\b|ortus Oza|horto Oza|hortus Oza'),
    (22, r'\bIosias\b.{0,120}(?:librum|volumen|Helci\w+|legis|Olda|Holda|prophetiss\w+|templ\w+|Saphan|Hierusalem|restaur\w+)|librum legis|libr\w+ legis .{0,40}(?:inven\w+|repert\w+|Helci\w+)|inven\w+ .{0,40}libr\w+ legis|\bHelcias\b|Helcias .{0,60}(?:sacerdos|librum|pontifex)|\bSaphan\b|\bOlda\b|\bHolda\b|\bHulda\b|prophetiss\w+ .{0,40}(?:Olda|Holda|Hulda)|scidit vestimenta .{0,60}(?:Iosias|rex|librum)|Iosias .{0,60}scidit|cor tenerum|tenerum cor|perterritum est cor tuum|humiliatus es in conspectu meo|colligeris ad sepulcra|colligeris ad sepulcrum|colligam te ad patres|in pace .{0,30}(?:sepulcra|sepulcrum)|Iosias .{0,60}(?:octo annorum|octavo anno)|\bIosias\b.{0,30}rex Iuda|Iosias .{0,60}(?:regn\w+|octo annos)|\bIedida\b|\bAdaia\b|\bBosecath\b'),
    (23, r'\bPhase\b.{0,100}Iosias|Pascha .{0,60}Iosia|Iosias .{0,100}Pascha|\bIosias\b.{0,120}(?:excelsa|lucos|Bethel|altare|ossa|Topheth|Thopheth|Tophet|sepulcr\w+|columnam|foedus|equos|currus|Moloch|Nechao|Mageddo|Megiddo|Salomon|monte Oliveti)|\bThopheth\b|\bTopheth\b|\bTophet\b|vallis filiorum Ennom|valle filiorum Ennom|filii Ennom|equos .{0,30}(?:solis|Soli)|currus solis|ossa .{0,60}(?:sepulcrum viri Dei|Bethel)|sepulcrum viri Dei|sepulcrum .{0,40}viri Dei|titulus .{0,40}(?:ille|quem) video|quis est titulus|\bNechao\b|\bNechao\b.{0,60}(?:Mageddo|Aegypt|Iosias)|\bMageddo\b|\bMegiddo\b|\bIoachaz\b.{0,60}(?:Iosias|Hierusalem|Ramath|Nechao)|\bEliacim\b.{0,60}(?:Ioakim|Nechao|Iosias)|\bIoakim\b.{0,60}(?:Nechao|Eliacim|Aegypt)|\bChamos\b.{0,60}\bIosias\b|Iosias .{0,60}(?:destru\w+|contrivit|succendit|incendit|succidit|polluit)'),
    (24, r'\bNabuchodonosor\b.{0,120}(?:Ioakim|Ioachin|Iech?onia\w*|Sedeci\w+|obsid\w+ Hierusalem|Hierusalem obsid\w+|transtul\w+ Iech)|\bIoakim\b.{0,100}(?:Nabuchodonosor|Babylon|rebell|servus)|\bIoachin\b|\bIechonias\b|\bIeconias\b|Iechonias|Ieconias|\bIechonia\b|\bMathaniam\b|\bMathanias\b|\bSedeci\w+ .{0,100}(?:Nabuchodonosor|Matthan\w+|Hamutal|Ioakim|Ioachin|rebell\w+)|decem milia captiv\w+|decem milia .{0,40}(?:transl\w+|captiv\w+|transmigr\w+)|artificem et inclusorem|artifices .{0,40}inclusores|Nehusta\b|\bNohesta\b|latrunculos Chaldaeorum|latrunculi Chaldaeorum|incursion\w+ .{0,40}Chaldae\w+|Hamutal|Amital'),
    (25, r'\bNabuzardan\b|\bNabuzaradan\b|Nabuzardan\w*|oculos .{0,40}Sedeci\w+|Sedeci\w+ .{0,60}(?:oculos|effodit|excaecat\w+|catenis|compedib\w+|Reblatha|Reblath)|filios .{0,40}Sedeci\w+ .{0,40}(?:occidit|interfec|coram)|\bReblatha\b|\bReblath\b|\bRebla\b|succendit domum Domini|incendit .{0,40}domum Domini|incendit .{0,30}templ\w+ .{0,30}(?:Domini|Salomon)|(?:columnas|columnae) aene\w+|duas columnas|\bGodolias\b|Godoliam|\bGodoliae\b|\bIsmahel\b.{0,80}(?:Nathaniae|Godolia|Maspha|Elisama)|\bIsmael\b.{0,80}(?:Nathaniae|Godolia|Maspha)|\bMaspha\b.{0,60}(?:Godolia|Chaldae|Ismahel|Ismael)|\bEvilmerodach\b|\bEuilmerodach\b|Evilmerodach|Euilmerodach|Ioachin .{0,100}(?:carcer\w*|mensa|vincul\w+|de domo carceris|vestes)|de domo carceris|mensa regis .{0,40}Ioachin|Hierusalem .{0,60}(?:capta|destructa|incensa) .{0,40}Nabuchodonosor|Nabuchodonosor .{0,60}(?:obsid\w+|obsidione) .{0,60}Hierusalem|obsidione .{0,30}(?:urbis|civitatis) .{0,30}Sedeci\w+|\bfames\b.{0,40}(?:in civitate|praevaluit)|pauperes terrae|vinitores et agricolas|vinitores .{0,30}agricolas'),
]


def rodar(grupo, arquivo, titulo, autor, curto, obras, por_obra=4, nota_extra='', regras=None, cap_pistas=None, so_citacoes=False):
    """Corta as passagens de `obras` e grava `arquivo` em cada capítulo achado; ausentes nos demais."""
    res = achar(obras, regras or REGRAS, por_obra=por_obra, so_citacoes=so_citacoes)
    n, tot = 0, 0
    for cap in C.CAPS:
        tr = res.get(cap)
        if not tr:
            C.ausente(cap, grupo, f'{curto}: nenhuma passagem localizada sobre 2 Rs {cap} nas obras varridas (citação de Migne ou palavra-chave).')
            continue
        kb = gravar_cap(cap, arquivo, titulo, autor, obras, tr, curto=curto, nota_extra=nota_extra)
        n += 1
        tot += len(tr)
        print(f'2 Rs {cap:2d}: {len(tr)} trecho(s) {kb // 1024} KB')
    for cap, linha in (cap_pistas or {}).items():
        C.pista(cap, grupo, linha)
    C.gravar_extras(grupo)
    C.finalizar()
    print(n, 'arquivos;', tot, 'trechos')
    return n
