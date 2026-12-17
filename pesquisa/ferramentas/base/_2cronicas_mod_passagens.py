"""Auxiliar do grupo `mod` (II Crônicas): passagens de obras latinas que citam II Crônicas (II Paralipomenon), cortadas por parágrafo, por capítulo.

Dois sinais, como em _2reis_mod_passagens.py: (1) citações de Migne «(II Par. XXIX, 14)» (notas «N: (II Par. …)», que apontam o parágrafo da chamada [N], e
citações entre parênteses no próprio texto); o capítulo é o da Vulgata, convertido para o hebraico/Nova Vulgata (Vg 6,1-15 = hebr. 5,27-41; Vg 6,16-81 = hebr. 6,1-66); (2) palavras-chave distintivas por capítulo (REGRAS; APROXIMADO). Corte: o parágrafo (bloco entre linhas em branco, com o bloco de notas que o segue),
limitado a ~3500 caracteres em volta do achado. Máximo de `por_obra` trechos por (capítulo, obra), citações de Migne primeiro.
"""
import glob, os, re, shutil
import _2cronicas_comum as C

CIT = re.compile(r'(?<![\w.])(?:II|2|Secund\w*|Sec)\.?\s*(?:Paral\w*|Par)\b\.?\s*,?\s*(?:lib\.\s*)?(?:cap\.\s*)?([IVXLivxl]+\b|\d+)\s*\.?\s*(?:,\s*(\d+))?', re.I)
NOTA_RE = re.compile(r'^\s*(_{5,}|\d+: \()')
NOTALIN = re.compile(r'^\s+(\d+): \(')
OUTROS = os.path.join(C.RAIZ, 'cache')  # caches de outros livros (só leitura; 'cache' é link para o da pasta principal)
EXCL = re.compile(r'Judaei|Judaeor')


def garantir(idno):
    """Põe cc_<idno>.txt no cache de II Crônicas (copia de outro cache, se houver; senão baixa)."""
    nome = f'cc_{idno}.txt'
    if not os.path.exists(C.caminho(nome)):
        for f in glob.glob(os.path.join(OUTROS, '*', nome)) + glob.glob(os.path.join(OUTROS, '*', '*', nome)):
            os.makedirs(C.CACHE, exist_ok=True)
            shutil.copy(f, C.caminho(nome))
            break
    return C.cc_linhas(idno)


def converter(cap, v):
    """Capítulo hebraico (NV) do cap./v. da Vulgata: Vg 2,1 = hebr. 1,18; Vg 14,1 = hebr. 13,23."""
    if cap == 2 and v == 1:
        return 1
    if cap == 14 and v == 1:
        return 13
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

        # notas de Migne: «N: (II Par. XXIX, 14)» aponta o parágrafo da chamada [N]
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
        'Obra': 'passagens sobre II Crônicas em: ' + '; '.join(sorted({obras[t[0]][0] for t in trechos})),
        'Passagem': f'2 Cr {cap}; {len(trechos)} trecho(s) (colunas da PL no rótulo de cada um)',
        'Edição': ' e '.join(f'PL {v}' for v in sorted(vols, key=str)) + ' (Migne, Patrologia Latina; texto do Corpus Corporum; as colunas estão no rótulo de cada trecho)',
        'Fonte': 'https://mlat.uzh.ch/ (Corpus Corporum, PL): idno ' + ', '.join(str(i) for i in sorted({t[0] for t in trechos})),
        'Cobre': f'2 Cr {cap}: só os parágrafos de outras obras em que cita ou comenta este capítulo (corte por citação de Migne ou palavra-chave: aproximado)' + extra_cob,
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte APROXIMADO: cada trecho é o parágrafo em que o autor cita II Crônicas (II Par.; citação de Migne «(II Par. N, v)» ou palavra-chave), com as notas de Migne; '
            'o parágrafo pode tratar também de outros assuntos e a atribuição do capítulo pode errar (as palavras-chave são frases e nomes distintivos de Crônicas; Samuel, Gênesis e Reis têm muito do mesmo texto, por isso o capítulo exato deve ser conferido; '
            'numeração de Migne = Vulgata, convertida à Nova Vulgata). ' + nota_extra)
    C.gravar(cap, arquivo, titulo, campos, corpo, nota)
    return len(corpo)


# palavras-chave distintivas por capítulo (APROXIMADO; a primeira que casar vale). Só o que é de 2 Cr ou distintivo dele; o paralelo de Reis (Salomão, Roboão, Josafá...) só entra por citação «II Par.» ou por frase própria de Crônicas.
REGRAS = [
    (36, r'Cyri regis Persarum|spiritum Cyri|omnia regna terrae dedit mihi Dominus|donec compleretur septuaginta|sabbata sua .{0,60}septuaginta|requievit .{0,30}sabbatum|ut compleretur verbum Domini ex ore Ieremiae|irrisores nuntiorum'),
    (35, r'Iosias fecit phase|Iosiae .{0,40}phase|phase .{0,40}Iosiae|Iosias .{0,60}Nechao|Nechao .{0,60}Iosias|Mageddo .{0,60}Iosias|Iosias .{0,60}Mageddo|Ieremias lamentatus est super Iosiam|Carcamis|Charchamis'),
    (34, r'inventus est liber legis|librum legis Domini .{0,40}Helcias|Helcias .{0,40}librum legis|\bOlda\b|\bHolda\b|Iosias .{0,60}scidit vestimenta|scidit vestimenta sua .{0,40}Iosias|Iosias .{0,60}octo annorum'),
    (33, r'Manasses .{0,80}(?:catenis|vinctus|Babylon|paenitentiam|poenitentiam)|(?:catenis|vinctus) .{0,60}Manasses|oratio Manass\w+|Domine omnipotens,? Deus patrum nostrorum|Manasses .{0,40}fecit malum|Amon .{0,60}viginti duorum annorum'),
    (32, r'Sennacherib|Senacherib|Sennacherim|angelum .{0,60}(?:occidit|percussit) .{0,60}(?:Assyri|exercitum)|Ezechias .{0,80}(?:aegrotavit|infirmatus est) .{0,60}mortem|Ezechias .{0,60}elevatum est cor|elevatum est cor eius|Ezechiae .{0,40}Siloe|Gihon|aquaeductum|Ezechias .{0,60}ostendit .{0,60}(?:thesauros|legatos Babylon)'),
    (31, r'confregerunt statuas|Ezechias .{0,60}decimas|decimas .{0,60}Ezechia|primitias .{0,60}Ezechia|Ezechias .{0,60}primitias|Core filius Imna'),
    (30, r'phase .{0,40}Ezechias|Ezechias .{0,60}phase|Ezechiae .{0,40}phase|nolite indurare cervices vestras|Dominus bonus propitiabitur|propitiabitur .{0,60}omni qui in toto corde|mense secundo .{0,60}phase|phase .{0,40}mense secundo|cursores .{0,60}Ezechia|irridentes .{0,40}subsannantes'),
    (29, r'Ezechias .{0,60}aperuit .{0,30}(?:valvas|ianuas)|aperuit valvas domus Domini|sanctificamini .{0,40}Levit\w+|hircos .{0,30}pro peccato|mundaverunt domum Domini'),
    (28, r'\bOded\b|prophetes Domini .{0,30}Oded|Achaz .{0,80}Damasci|diis Damasci|clausit ianuas domus Domini|Achaz .{0,60}Theglathphalasar|captivos .{0,40}(?:calceaverunt|vestierunt|vestiverunt)'),
    (27, r'Ioatham .{0,60}(?:sedecim|viginti quinque) annorum|non est ingressus templum Domini|portam domus Domini excelsam|\bOphel\b'),
    (26, r'Ozias .{0,100}(?:incens\w+|thymiam\w+|turibul\w+)|(?:incens\w+|thymiam\w+|turibul\w+) .{0,100}Ozias|Ozias .{0,60}lepr\w+|lepr\w+ .{0,60}Ozias|in domo separata|(?:terrae motu|terraemotus) .{0,60}Ozia|Ozia[ei] .{0,40}terraemotus'),
    (25, r'Amasias .{0,80}centum talent\w+|centum talenta .{0,60}(?:Amasia|Israel)|Amasias .{0,60}deos (?:filiorum )?Seir|deos filiorum Seir|carduus Libani|cedrum .{0,30}carduus|carduus .{0,60}cedr|vallis Salinarum|multa habet Dominus unde det tibi|quid fiet de centum talentis'),
    (24, r'Zacharias .{0,100}(?:lapidaver\w+|lapidibus|lapidat\w+)|(?:lapidaver\w+|lapidat\w+) .{0,100}Zachari\w+|Zacharias filius Ioiadae|Zachariae filii Ioiadae|filium Barachiae|Barachiae .{0,60}Zacharia|inter templum et altare|videat Dominus et requirat|centum triginta annorum|gazophylacium .{0,60}Ioas|Ioas .{0,60}gazophylac\w+|Ioas .{0,60}(?:reparar\w+|instauravit) .{0,40}domum Domini'),
    (23, r'Ioiada .{0,100}(?:Athaliam|Athaliae|Ioas)|Athalia .{0,60}(?:occidatur|occisa|interfecta)|vivat rex|Ioiada .{0,60}(?:foedus|pactum)|Mathan .{0,40}sacerdos Baal|centuriones .{0,60}Ioiada'),
    (22, r'Athalia .{0,100}(?:semen regium|stirpem regiam|regium semen|interfecit)|Iosabeth|Iosabethae|Ioas .{0,60}absconditus|Ochozias .{0,40}(?:quadraginta duorum|viginti duorum) annorum'),
    (21, r'Ioram .{0,100}(?:litterae|epistola) .{0,60}Eli\w+|(?:litterae|epistola) .{0,60}Eliae .{0,60}Ioram|Ioram .{0,80}(?:viscera|ventris|intestina)|Ioram .{0,60}(?:occidit|interfecit) .{0,40}fratres|Ioram .{0,60}(?:Philisthim|Arabes)|abiit absque desiderio|non fecit ei populus .{0,30}exsequias'),
    (20, r'Iosaphat .{0,80}(?:Iahaziel|ieiunium|non est vestra pugna)|non est vestra pugna|cum ignoremus quid agere debeamus|oculos nostros dirigimus|\bIahaziel\b|valle Benedictionis|vallis Benedictionis|Iosaphat .{0,60}cantor\w+|Iosaphat .{0,60}(?:Moab|Ammon)|Moab et Ammon .{0,60}Seir'),
    (19, r'impio praebes auxilium|his qui oderunt Dominum amicitia iungeris|Iosaphat .{0,60}(?:constituit|posuit) iudices|iudices .{0,60}Iosaphat|non est enim apud Dominum Deum nostrum iniquitas'),
    (18, r'Michaeas .{0,100}(?:Achab|Sedecias)|Micheas .{0,40}Achab|spiritus mendax|spiritum mendacii|spiritus mendacii|Ramoth Galaad|Sedecias .{0,60}cornua ferrea|cornua ferrea|quadringenti prophetae'),
    (17, r'Iosaphat .{0,100}(?:docer\w+|doceant) .{0,60}(?:librum legis|legem)|circumeuntes .{0,60}civitates Iuda .{0,40}(?:docebant|erudiebant)|Amasias filius Zechri'),
    (16, r'Asa .{0,80}(?:Baasa|Benadad)|Benadad|Baasa .{0,60}Rama|Hanani|oculi Domini contemplantur|in infirmitate sua non quaesivit Dominum|Asa .{0,60}(?:podagr\w+|dolore pedum)|dolore pedum|aromatibus .{0,60}Asa|Asa .{0,60}aromat\w+'),
    (15, r'Azarias filius Oded|Azarias .{0,40}Oded|Dominus vobiscum quia fuistis cum eo|si quaesieritis eum invenietis|dies multos Israel absque Deo vero|absque Deo vero|absque sacerdote doctore|Maacham matrem .{0,40}amovit'),
    (14, r'Zara .{0,60}Aethiops|Zara Aethiops|Aethiops .{0,60}Zara|Asa .{0,60}Zara|non est apud te ulla distantia|vallis Sephata|\bMaresa\b'),
    (13, r'Abia .{0,100}(?:Hieroboam|Ieroboam)|mons Semeron|monte Semeron|pactum salis|vitulos aureos|nolite pugnare contra Dominum Deum patrum vestrorum|Abia .{0,60}quadringenta milia'),
    (12, r'\bSesac\b|\bSisac\b|\bSusac\b|\bSesach\b|humiliati sunt principes Israel|non destruam eos|scuta aerea|ut sciant distantiam|Semeias vir Dei'),
    (11, r'Roboam .{0,80}Semei\w+|Semeias .{0,60}Roboam|nolite ascendere .{0,40}(?:neque pugnabitis|contra fratres)|Roboam .{0,60}(?:Maacha|Abessalom)|Roboam .{0,60}decem et octo uxores|vitulos quos fecerat'),
    (10, r'Roboam .{0,100}(?:Sichem|Hieroboam)|Sichem .{0,60}Roboam|minimus digitus meus|digitus .{0,30}grossior .{0,30}lumbis|scorpionibus|pater meus caecidit vos flagellis|quae nobis pars in David|nec hereditas in filio Isai|\bAduram\b|iugum grave'),
    (9, r'regina Saba|reginae Saba|regina Austri|regina Sabae|Saba .{0,60}Salomon|Salomon .{0,60}aenigmat\w+|beati viri tui et beati servi tui|thronum .{0,40}ebur\w+|sescentorum sexaginta sex'),
    (8, r'Salomon .{0,100}filiam Pharaonis|filia Pharaonis .{0,60}Salomon|\bThadmor\b|\bOphir\b|tributarios|non habitabit uxor mea in domo David'),
    (7, r'ignis descendit de caelo|descendit ignis de caelo|dedicationem templi|humiliatus fuerit populus meus|si humiliatus fuerit|conversus fuerit populus meus|clauso caelo|clausero caelum|elegi et sanctificavi locum istum|oculi mei erunt aperti|aures meae erectae|in proverbium et in exemplum|dedicatione altaris|dedicavit altare'),
    (6, r'oratio Salomonis|caelum et caeli caelorum te non capiunt|caelum et caeli caelorum non te capiunt|an ergo credibile est ut habitet Deus cum hominibus|exaudi de caelo|exaudies de caelo|surge Domine Deus in requiem tuam|sacerdotes tui Domine Deus induantur salutem|ne averteris faciem Christi tui|memento misericordiarum David|Salomon .{0,60}basim aeneam'),
    (5, r'duas tantummodo tabulas|nihil erat in arca|impleta est domus Domini nube|non poterant sacerdotes stare|Salomon .{0,60}(?:intulit|inferrent) .{0,40}arcam'),
    (4, r'mare fusile|mare aeneum|mare aereum|duodecim boves|duodecim boum|decem luteres|decem candelabra|decem mensas|Huram .{0,60}fecit|Hiram .{0,30}pater meus'),
    (3, r'mons Moria|monte Moria|Moria .{0,60}(?:Salomon|templum)|Salomon .{0,60}Moria|aream Ornan|area Ornan|Iachin et Booz|sexaginta cubitorum|auro mundissimo'),
    (2, r'Hiram .{0,60}Salomon|Salomon .{0,60}Hiram .{0,60}(?:ligna|cedr|templ|domum)|ligna cedrina|ligna cedri|quis poterit aedificare|aedificare domum nomini Domini|latomorum|proselytos|octoginta milia .{0,40}(?:caedentium|lapidum)|tria milia sescentos'),
    (1, r'Salomon .{0,100}(?:Gabaon|tabernacul\w+)|Gabaon .{0,60}Salomon|mille hostias|da mihi sapientiam et intellegentiam|da mihi sapientiam et scientiam|sapientia et scientia data sunt tibi|quadriga .{0,40}sescentis siclis'),
]


def rodar(grupo, arquivo, titulo, autor, curto, obras, por_obra=4, nota_extra='', regras=None, cap_pistas=None, so_citacoes=False):
    """Corta as passagens de `obras` e grava `arquivo` em cada capítulo achado; ausentes nos demais."""
    res = achar(obras, regras or REGRAS, por_obra=por_obra, so_citacoes=so_citacoes)
    n, tot = 0, 0
    for cap in C.CAPS:
        tr = res.get(cap)
        if not tr:
            C.ausente(cap, grupo, f'{curto}: nenhuma passagem localizada sobre 2 Cr {cap} nas obras varridas (citação de Migne ou palavra-chave).')
            continue
        kb = gravar_cap(cap, arquivo, titulo, autor, obras, tr, curto=curto, nota_extra=nota_extra)
        n += 1
        tot += len(tr)
        print(f'2 Cr {cap:2d}: {len(tr)} trecho(s) {kb // 1024} KB')
    for cap, linha in (cap_pistas or {}).items():
        C.pista(cap, grupo, linha)
    C.gravar_extras(grupo)
    C.finalizar()
    print(n, 'arquivos;', tot, 'trechos')
    return n
