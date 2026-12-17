"""Auxiliar do grupo `mod` (I Crônicas): passagens de obras latinas que citam I Crônicas (I Paralipomenon), cortadas por parágrafo, por capítulo.

Dois sinais, como em _2reis_mod_passagens.py: (1) citações de Migne «(I Par. XXIX, 14)» (notas «N: (I Par. …)», que apontam o parágrafo da chamada [N], e
citações entre parênteses no próprio texto); o capítulo é o da Vulgata, convertido para o hebraico/Nova Vulgata (Vg 6,1-15 = hebr. 5,27-41; Vg 6,16-81 = hebr. 6,1-66); (2) palavras-chave distintivas por capítulo (REGRAS; APROXIMADO). Corte: o parágrafo (bloco entre linhas em branco, com o bloco de notas que o segue),
limitado a ~3500 caracteres em volta do achado. Máximo de `por_obra` trechos por (capítulo, obra), citações de Migne primeiro.
"""
import glob, os, re, shutil
import _1cronicas_comum as C

CIT = re.compile(r'(?<![\w.])(?:I|1|Prim\w*)\.?\s*(?:Paral\w*|Par)\b\.?\s*,?\s*(?:lib\.\s*)?(?:cap\.\s*)?([IVXLivxl]+\b|\d+)\s*\.?\s*(?:,\s*(\d+))?', re.I)
NOTA_RE = re.compile(r'^\s*(_{5,}|\d+: \()')
NOTALIN = re.compile(r'^\s+(\d+): \(')
OUTROS = os.path.join(C.RAIZ, 'cache')  # caches de outros livros (só leitura; 'cache' é link para o da pasta principal)
EXCL = re.compile(r'Judaei|Judaeor')


def garantir(idno):
    """Põe cc_<idno>.txt no cache de I Crônicas (copia de outro cache, se houver; senão baixa)."""
    nome = f'cc_{idno}.txt'
    if not os.path.exists(C.caminho(nome)):
        for f in glob.glob(os.path.join(OUTROS, '*', nome)) + glob.glob(os.path.join(OUTROS, '*', '*', nome)):
            os.makedirs(C.CACHE, exist_ok=True)
            shutil.copy(f, C.caminho(nome))
            break
    return C.cc_linhas(idno)


def converter(cap, v):
    """Capítulo hebraico (NV) do cap./v. da Vulgata."""
    if cap == 6 and v and v <= 15:
        return 5  # Vg 6,1-15 = hebr. 5,27-41; Vg 6,16-81 = hebr. 6,1-66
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

        # notas de Migne: «N: (I Par. XXIX, 14)» aponta o parágrafo da chamada [N]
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
        'Obra': 'passagens sobre I Crônicas em: ' + '; '.join(sorted({obras[t[0]][0] for t in trechos})),
        'Passagem': f'1 Cr {cap}; {len(trechos)} trecho(s) (colunas da PL no rótulo de cada um)',
        'Edição': ' e '.join(f'PL {v}' for v in sorted(vols, key=str)) + ' (Migne, Patrologia Latina; texto do Corpus Corporum; as colunas estão no rótulo de cada trecho)',
        'Fonte': 'https://mlat.uzh.ch/ (Corpus Corporum, PL): idno ' + ', '.join(str(i) for i in sorted({t[0] for t in trechos})),
        'Cobre': f'1 Cr {cap}: só os parágrafos de outras obras em que cita ou comenta este capítulo (corte por citação de Migne ou palavra-chave: aproximado)' + extra_cob,
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte APROXIMADO: cada trecho é o parágrafo em que o autor cita I Crônicas (I Par.; citação de Migne «(I Par. N, v)» ou palavra-chave), com as notas de Migne; '
            'o parágrafo pode tratar também de outros assuntos e a atribuição do capítulo pode errar (as palavras-chave são frases e nomes distintivos de Crônicas; Samuel, Gênesis e Reis têm muito do mesmo texto, por isso o capítulo exato deve ser conferido; '
            'numeração de Migne = Vulgata, convertida à Nova Vulgata). ' + nota_extra)
    C.gravar(cap, arquivo, titulo, campos, corpo, nota)
    return len(corpo)


# palavras-chave distintivas por capítulo (APROXIMADO; a primeira que casar vale). Só o que é de 1 Cr ou distintivo dele: nomes e frases comuns a Samuel e Gênesis (Davi, Saul, Joab, Oza, Natã, Rabá, Hanon, a arca) NÃO entram; para esses, só a citação «I Par.».
REGRAS = [
    (4, r'\bIabes\b.{0,100}(?:invocavit|invocabit|inclytus|inclitus|honorabilior|dolore|benedicens|dilatav\w+)|(?:invocavit|invocabit) Iabes|\bJabes\b.{0,100}(?:invocavit|honorabilior|dolore|benedicens)|benedicens benedixeris me|dilataveris terminos meos|honorabilior fratribus suis|oratio Iabes'),
    (29, r'tua est,? (?:Domine,? )?magnificentia|magnificentia .{0,60}potentia .{0,60}gloria .{0,60}victoria|benedictus es,? Domine,? Deus Israel,? patris nostri|quis ego,? et quis populus meus|de manu tua accepimus|quae de manu tua|peregrini .{0,20}coram te|peregrini enim sumus|in simplicitate cordis mei|laetus obtuli universa|sedit Salomon super solium Domini|solium Domini .{0,40}Salomon|plenus dierum,? et divitiis|omnis haec copia'),
    (28, r'domum quietis arcae|vir bellator es|sanguinem fudisti|omnium enim corda scrutatur|universas mentium cogitationes|cogitationes mentium intelligit|cogitationes mentium intellegit|scito Deum patris tui|exemplar porticus|descriptionem porticus|omnia venerunt scripta manu Domini|in manu Domini .{0,30}scripta'),
    (22, r'multum sanguinem effudisti|sanguinem multum effudisti|non aedificabis domum nomini meo|Salomon erit nomen eius|vir quietissimus|centum milia talentorum auri|mille milia talentorum argenti|confortare et esto robustus|praeparavi in paupertate mea|in paupertate mea .{0,40}(?:impensas|templ|domus Domini)'),
    (21, r'surrexit autem Satan contra Israel|Satan contra Israel|incitavit David ut numeraret|incitavit .{0,40}numeraret Israel|\bOrnan\b|area Ornan|Ornan Iebusaei|inter caelum et terram .{0,60}gladium|gladium evaginatum .{0,60}(?:Ierusalem|manu eius)|sescentos siclos auri|ense .{0,20}vagina'),
    (12, r'intellegebant tempora|intelligebant tempora|intellegere singula tempora|intelligere singula tempora|intellegentes tempora|intelligentes tempora|filii Issachar,? viri docti|viri docti.{0,40}Issachar|ambidextr\w+.{0,60}(?:fund|sagitt|lapid)|facies leonis facies eorum|capita leonum|tui sumus,? (?:o )?David|Amasai .{0,60}(?:spiritus|induit)|magnus exercitus quasi exercitus Dei|quasi exercitus Dei|corde perfecto .{0,60}(?:regem|constituere)'),
    (11, r'sanguinem horum virorum|sanguinem virorum istorum|aquam .{0,60}cisternae Bethlehem|cisternae Bethleem|Iebus,? (?:quae est|id est|haec est) Ierusalem|Iebus,? quae et Ierusalem|\bIesbaam\b|quicumque percusserit Iebusaeum|primus ascenderit .{0,60}Iebusae\w+|erit princeps exercitus'),
    (15, r'\bChonenias\b|Chonenia|sanctificamini vos et fratres vestri|sanctificati sunt ergo sacerdotes et Levitae ut ferrent|nisi Levitas|non est fas portari arcam|quia non ad Levitas .{0,40}arcam|stola byssina|byssina .{0,40}(?:David|Levit)|Levit\w+ .{0,40}stola byssin\w+|Chananias .{0,30}princeps|cymbalis aereis'),
    (16, r'\bObededom\b.{0,60}(?:ianitor|ostiari|ministr)|tabernacul\w+ .{0,40}Gabaon|Gabaon .{0,40}tabernacul\w+|Sadoc .{0,40}Gabaon|tunc in die illa .{0,40}David .{0,40}(?:ut confiter|psallere)'),
    (17, r'in domo mea et in regno meo|statuam eum in domo mea'),
    (13, r'\bChidon\b|\bCidon\b'),
    (14, r'combusserunt deos eorum|ut comburerentur igni'),
    (20, r'\bLahmi\b|\bLaemi\b|Lahemi|frater Goliath|hexadactyl\w+|senos habens digitos|sex digitos'),
    (23, r'ultima verba David|iuxta praecepta David novissima|praecepta David novissima|stare mane ad confitendum|ad confitendum et ad laudandum Dominum|filii Moysi hominis Dei'),
    (24, r'\bIoiarib\b|\bIoarib\b|Ioiarib|Ioarib|viginti quattuor .{0,40}(?:classes|ordines|vices|sacerdot\w+ .{0,30}familias)|Nadab et Abiu .{0,80}(?:non habuerunt|sine liberis)|Nadab et Abiu .{0,60}filios non'),
    (25, r'prophetarent in citharis|prophetare in citharis|prophetabant in citharis|in citharis et psalteriis et cymbalis|\bHeman\b.{0,80}(?:videntis regis|vidente regis|vates regis)|videntis regis|quattuordecim filios et tres filias|ducenti octoginta octo|doctus .{0,30}cantico Domini'),
    (26, r'\bAsuppim\b|\bAsuphim\b|\bSuppim\b|\bHosa\b.{0,60}(?:ianitor|porta)|\bSelomith\b|super thesauros sanctorum|de spoliis .{0,40}(?:consecraverat|sanctificaverant)'),
    (27, r'Ionathan patruus David|Ionathan patruus|consiliarius et vir prudens|\bAzmaveth\b|annalium regis David|\bIaziz\b|\bAbdiel\b'),
    (10, r'mortuus est .{0,20}Saul .{0,60}(?:iniquitat|praevaric)|Saul .{0,100}praevaric\w+ .{0,60}mandat\w+ Domini|Saul .{0,100}pythonissam consuluit|pythonissam consuluit|non speravit in Domino|transtulit regnum .{0,40}David|caput eius .{0,50}templo Dagon|affixerunt caput eius'),
    (9, r'\bNathinaeis?\b.{0,60}(?:primi|habitat)|primi habitatores|qui .{0,60}in Ierusalem habitaverunt .{0,40}primi|ianitores .{0,60}(?:Sellum|Salum|Phinees)|\bSellum\b.{0,80}ianitor|panes propositionis .{0,60}(?:Caath|sabbat)|cantores .{0,40}(?:in cellulis|diebus ac noctibus)|in cellulis cantores|die ac nocte .{0,40}in opere suo'),
    (8, r'Ner genuit Cis|Cis genuit Saul|\bEsbaal\b|\bMeribbaal\b|Merib-?baal|\bPithon\b|Eshbaal|habitatores Gaba|sagittarii .{0,40}Ulam|\bUlam\b.{0,60}(?:sagittari|arcum)|filii Ulam'),
    (7, r'viri Geth\b.{0,60}Ephraim|Ephraim .{0,60}viri Geth|occiderunt .{0,40}viri Geth|luxit Ephraim pater eorum|quia in malo fuerat|\bHusim\b|\bThola\b.{0,60}Phua'),
    (6, r'\bHeman\b.{0,60}(?:cantor|filius Ioel|filius Samuel)|Heman .{0,30}cantor|\bAsaph\b.{0,60}(?:filius Barachiae|Barachiae)|\bEthan\b.{0,60}(?:filius Cisi|Cusi)|Eleazar genuit Phinees|Phinees genuit Abisue|Abisue genuit Bocci|Bocci genuit Ozi|\bAhimaas\b.{0,40}Sadoc|Sadoc genuit Achimaas|sacerdotio functus est|Seraias genuit Iosedec|Iosedec .{0,60}(?:Nabuchodonosor|Babylon|translat)|\bSamuel\b.{0,60}\bElcana\b.{0,60}\bIoel\b'),
    (5, r'primogenita Ruben|primogenitura .{0,60}Ioseph|transtulit .{0,40}\bTheglathphalasar\b|Theglathphalasar .{0,40}(?:Ruben|Gad|Manasse|transtul)|clamaverunt ad Deum in bello|exaudivit eos .{0,40}(?:quoniam|quia) crediderunt'),
    (3, r'filii David,? qui nati sunt ei in Hebron|nati sunt ei in Hebron|in Hierusalem nati sunt ei|Salomon .{0,30}Nathan .{0,30}Simea|Hananias .{0,40}Salomith|Salomith soror|\bPhadaias\b|\bFadaia\b'),
    (2, r'Achar .{0,30}turbator Israel|turbator Israel|qui turbavit Israel|\bHesron\b.{0,60}\bCaleb\b|\bCaleb\b.{0,60}\bHesron\b|\bSesan\b.{0,60}\bIeraam\b|\bSesan\b.{0,60}(?:Aegyptio|servum|Iarha)|dedit Sesan .{0,40}Iarha|Sesan non habuit'),
    (1, r'Adam,? Seth,? Enos|\bSeth\b.{0,30}\bEnos\b.{0,30}\bCainan\b|Cainan,? Malaleel|Malaleel,? Iared|Bela filius Beor'),
    (18, r'\bTibhath\b|\bChun\b.{0,30}(?:urbib|aes)|septem milia curruum'),
    (19, r'\bSophach\b|\bSaphach\b|septem milia curruum'),
]


def rodar(grupo, arquivo, titulo, autor, curto, obras, por_obra=4, nota_extra='', regras=None, cap_pistas=None, so_citacoes=False):
    """Corta as passagens de `obras` e grava `arquivo` em cada capítulo achado; ausentes nos demais."""
    res = achar(obras, regras or REGRAS, por_obra=por_obra, so_citacoes=so_citacoes)
    n, tot = 0, 0
    for cap in C.CAPS:
        tr = res.get(cap)
        if not tr:
            C.ausente(cap, grupo, f'{curto}: nenhuma passagem localizada sobre 1 Cr {cap} nas obras varridas (citação de Migne ou palavra-chave).')
            continue
        kb = gravar_cap(cap, arquivo, titulo, autor, obras, tr, curto=curto, nota_extra=nota_extra)
        n += 1
        tot += len(tr)
        print(f'1 Cr {cap:2d}: {len(tr)} trecho(s) {kb // 1024} KB')
    for cap, linha in (cap_pistas or {}).items():
        C.pista(cap, grupo, linha)
    C.gravar_extras(grupo)
    C.finalizar()
    print(n, 'arquivos;', tot, 'trechos')
    return n
