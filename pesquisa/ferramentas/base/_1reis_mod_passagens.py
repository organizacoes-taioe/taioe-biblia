"""Auxiliar do grupo `mod` (I Reis): passagens de obras latinas que citam I Reis (III Regum), cortadas por parágrafo, por capítulo.

Dois sinais, como em _rute_mod_passagens.py: (1) citações de Migne «(III Reg. XI, 4)» (notas «N: (III Reg. …)», que apontam o parágrafo da chamada [N], e
citações entre parênteses no próprio texto); o capítulo é o da Vulgata, convertido para o hebraico/Nova Vulgata (Vg 18,33 = hebr. 19,1; Vg 19,N = hebr. 19,N+1); (2) palavras-chave distintivas por capítulo (REGRAS; APROXIMADO). Corte: o parágrafo (bloco entre linhas em branco, com o bloco de notas que o segue),
limitado a ~3500 caracteres em volta do achado. Máximo de `por_obra` trechos por (capítulo, obra), citações de Migne primeiro.
"""
import glob, os, re, shutil
import _1reis_comum as C

CIT = re.compile(r'\(\s*(?:lib\.\s*)?(?:III|3|Terti\w*)\.?\s*Reg\w*\.?\s*,?\s*([IVXLivxl]+|\d+)\s*\.?\s*(?:,\s*([\d]+))?', re.I)
NOTA_RE = re.compile(r'^\s*(_{5,}|\d+: \()')
NOTALIN = re.compile(r'^\s+(\d+): \(')
OUTROS = os.path.expanduser('~/Geremias/Software MEU/taioe/biblia/pesquisa/cache')  # caches de outros livros (só leitura)
EXCL = re.compile(r'Judaei|Judaeor')


def garantir(idno):
    """Põe cc_<idno>.txt no cache de I Reis (copia de outro cache, se houver; senão baixa)."""
    nome = f'cc_{idno}.txt'
    if not os.path.exists(C.caminho(nome)):
        for f in glob.glob(os.path.join(OUTROS, '*', nome)) + glob.glob(os.path.join(OUTROS, '*', '*', nome)):
            os.makedirs(C.CACHE, exist_ok=True)
            shutil.copy(f, C.caminho(nome))
            break
    return C.cc_linhas(idno)


def converter(cap, v):
    """Capítulo hebraico (NV) do cap./v. da Vulgata."""
    if cap == 4 and v and v >= 21:
        return 5  # Vg 4,21-34 = hebr. 5,1-14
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

        # notas de Migne: «N: (III Reg. XI, 4)» aponta o parágrafo da chamada [N]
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
        'Obra': 'passagens sobre I Reis em: ' + '; '.join(sorted({obras[t[0]][0] for t in trechos})),
        'Passagem': f'1 Rs {cap}; {len(trechos)} trecho(s) (colunas da PL no rótulo de cada um)',
        'Edição': ' e '.join(f'PL {v}' for v in sorted(vols, key=str)) + ' (Migne, Patrologia Latina; texto do Corpus Corporum; as colunas estão no rótulo de cada trecho)',
        'Fonte': 'https://mlat.uzh.ch/ (Corpus Corporum, PL): idno ' + ', '.join(str(i) for i in sorted({t[0] for t in trechos})),
        'Cobre': f'1 Rs {cap}: só os parágrafos de outras obras em que cita ou comenta este capítulo (corte por citação de Migne ou palavra-chave: aproximado)' + extra_cob,
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte APROXIMADO: cada trecho é o parágrafo em que o autor cita I Reis (III Reg.; citação de Migne «(III Reg. N, v)» ou palavra-chave), com as notas de Migne; '
            'o parágrafo pode tratar também de outros assuntos e a atribuição do capítulo pode errar (palavras-chave como Goliath, Abigail, Dagon valem só por esse nome: conferir o capítulo exato; '
            'numeração de Migne = Vulgata, convertida à Nova Vulgata). ' + nota_extra)
    C.gravar(cap, arquivo, titulo, campos, corpo, nota)
    return len(corpo)


# ---------------------------------------------------------------- palavras-chave distintivas por capítulo (APROXIMADO; a primeira que casar vale)
REGRAS = [
    (21, r'\bNaboth\w*|\bNabuth\w*|vineam? Nabo\w+|vinea Nabo\w+|Iezrahelit\w+|Jezrahelit\w+'),
    (22, r'\bMicha?e?as\b.{0,120}(?:Achab|Josaphat|pseudoprophet|mendac)|(?:Achab|Josaphat).{0,120}\bMicha?e?as\b|spiritus mendax|spiritus mendacii|\bSedecias\b.{0,80}cornua|Ramoth Galaad|Ramoth-Galaad|quadringent\w+ (?:pseudo)?prophet\w+'),
    (18, r'\bAbdias\b.{0,100}(?:prophet|Iezabel|Jezabel|Achab)|Elias .{0,100}(?:Carmel|Baal|ignis de caelo|nubecula|pluvi)|(?:Carmel|prophetas Baal|prophetae Baal|quadringentos quinquaginta)\w* .{0,100}Elias|usquequo claudicatis|claudicatis in duas partes|nubecula .{0,60}(?:hominis|vestigium)|vestigium hominis|Elias .{0,80}(?:ignem|ignis) .{0,60}(?:descend|cecid|caelo)|centum prophetas|prophetas .{0,40}(?:in speluncis|absconderat)|holocaust\w+ .{0,60}Elias'),
    (19, r'\bHoreb\b|Elias .{0,100}(?:iuniper|subcinericium|panem subcinericium)|(?:iuniper\w+|subcinericium).{0,100}Elias|sibilus aurae tenuis|sibilo aurae tenuis|aura tenuis|Elias .{0,100}(?:fugi|fugit|fugam|fugiens) .{0,60}(?:Iezabel|Jezabel)|Eliseum .{0,60}(?:pallium|Saphat|boves|iuga)|pallium .{0,60}Elis\w+|Elis\w+ .{0,80}(?:quadraginta diebus|quadraginta dies)|septem milia .{0,40}(?:viros|virorum)|non curvaverunt genua ante Baal|[Ss]atis est,? Domine|tulit .{0,30}animam meam|quid hic agis,? Elia'),
    (17, r'Sarepta\w*|Sarephta\w*|Sareptan\w+|(?:vidua|viduam|viduae) .{0,100}(?:Elias|Eliae|Elia|Sidon\w+)|(?:Elias|Eliae|Elia) .{0,100}(?:vidua|viduam|viduae)|torrent\w+ Carith|Carith\b|corvi .{0,80}(?:Elias|Eliae|Elia|pane|panem|carn)|(?:Elias|Eliae|Elia) .{0,80}corv\w+|hydria farinae|hydria .{0,30}farin\w+|lecythus olei|lecythus .{0,30}oleo?|(?:Elias|Eliae) .{0,60}(?:coelum|caelum) clausit|clausum est caelum .{0,80}(?:tres annos|triennio)|tribus annis et sex mensibus|tribus annis et mensibus sex|\bThesbit\w+|Elias .{0,60}suscitav\w+ .{0,40}(?:puer|filium)|(?:puer|filium) viduae'),
    (20, r'\bBenadad\b|\bBenhadad\b|\bAphec\b|non glorietur accinctus|[Dd]eus montium|frater meus (?:est )?Benadad|prophet\w+ .{0,60}(?:percut|vulner)\w+ .{0,60}(?:Achab|rex)|Achab .{0,80}Syr\w+|Syri .{0,80}Achab'),
    (16, r'\bZambri\b|\bZimri\b|\bAmri\b|\bOmri\b|Achab .{0,100}(?:Iezabel|Jezabel|Baal|Sidon)|(?:Iezabel|Jezabel) .{0,60}(?:Ethbaal|Ethbahal|Sidoni)|Ethbaal|Hiel\b.{0,40}(?:Iericho|Jericho)|(?:Iericho|Jericho) .{0,80}Hiel\b|Abiram .{0,60}primogenit|Baasa\b.{0,80}(?:Iehu|Jehu)|Iehu .{0,40}Hanani'),
    (12, r'\bRoboam\b.{0,200}(?:senior|iuvenes|consilium|scorpion|iugum|minimus digitus|digitus)|(?:iugum|scorpion\w+|minimus digitus|digitus minimus).{0,200}\bRoboam\b|\bRoboam\b|Ieroboam .{0,100}(?:vitul\w+ aure\w+|Bethel|Dan\b)|vitul\w+ aure\w+ .{0,80}Ieroboam|ecce dii tui,? Israel|ecce dii tui|vitulos aureos|Ieroboam .{0,60}(?:schism|sacerdot\w+|altar|solemnitat)|\bSemeias\b|\bSichem\b.{0,60}(?:Roboam|rex)'),
    (13, r'vir Dei (?:de|ex) Iuda|vir Dei .{0,80}(?:Bethel|Ieroboam)|(?:Ieroboam|Bethel) .{0,100}vir Dei|propheta senex|senex propheta|Iosias nomine|altare .{0,30}(?:scissum|scissa|disrupt)|aruit manus|desiccata est manus|leo .{0,100}(?:asin|viro Dei|vir Dei)|(?:asin|vir Dei) .{0,100}\bleo\b|propheta .{0,60}(?:mendac|mentitus est)|mentitus est ei'),
    (14, r'\bAhias\b.{0,100}(?:Silonit|caec|uxor|filius|aegrot)|uxor Ieroboam|Abia filius Ieroboam|aegrotavit Abia|\bSesac\b|\bSisac\b|clyp\w+ aure\w+|scuta aurea|\bNaama\b|effeminati|Ieroboam .{0,60}(?:uxor|coniunx)'),
    (15, r'\bAsa\b.{0,80}(?:rex|regn|Maacha|Baasa|idol)|\bMaacha\b|\bAbiam\b|\bBaasa\b|\bBenadad\b.{0,60}\bAsa\b|simulacrum Priapi|lucernam David|\bNadab\b|\bAsa\b.{0,60}pedibus|doluit pedes'),
    (1, r'\bAbisag\b|\bAbisac\b|Sunamit\w+ .{0,60}(?:David|rex|regem|calefac|dormiret)|\bAdonias\b|\bAdonia\b|Adonias .{0,60}(?:rex|regn|sacrific)|[Aa]ltare .{0,60}\bAdoni\w+|Bethsabee .{0,100}(?:Nathan|Salomon|regn)|Nathan .{0,100}(?:Bethsab|Salomon)|unxer\w+ .{0,60}Salomon\w*|Salomon\w* .{0,60}(?:unctus|unxer|mulam|mula David|Gihon)|\bGihon\b|mula regis'),
    (2, r'\bSemei\b.{0,100}(?:Salomon|Iudic|Salomonis|interfic|occid)|\bSemei\b|\bSimei\b|Ioab .{0,80}(?:cornu altaris|altar|Banaias)|\bBanaias\b|confortare et esto vir|esto vir|David .{0,60}(?:mortuus|obdormivit|moriturus|moriens) .{0,60}Salomon|Salomon .{0,60}(?:Abiathar|Anathoth)|\bAbiathar\b|\bAnathoth\b|Berzellai|Barzillai|Adonias .{0,80}(?:Abisag|interfect|occis)'),
    (3, r'duae (?:mulieres|meretrices)|duae meretrices|iudicium Salomonis|iudicium Salomon|dividite infantem|divide infantem|divid\w+ .{0,30}infantem|infantem vivum|Salomon .{0,100}(?:somni\w+|sapientiam|cor docile|cor sapiens|postula\w* quod vis)|postula quod vis|cor docile|cor intellegens|cor intelligens|Gabaon\b|\bGabaon\w*|mille hostias|puer parvulus|Salomon .{0,60}(?:sapient\w+ postul|petiit sapient)|petitio Salomonis|Salomon.{0,60}(?:petiit|petivit|elegit)\b|filiam Pharaonis|filia Pharaonis'),
    (4, r'Salomon .{0,100}(?:parabol\w+|tria milia|quinque (?:milia|et mille))|tria milia parabolarum|(?:ligno|cedro) .{0,60}(?:Libano|libano) .{0,60}hyssop\w+|hyssop\w+ .{0,60}(?:cedr|Libano)|sapientia Salomonis .{0,60}(?:Aegypt|orientalium|filiorum orient\w+)|sub (?:vite|vinea) sua et sub ficu|sicut arena maris|sapientia .{0,40}Salomonis'),
    (5, r'\bHiram\b|rex Tyr\w+ .{0,80}Salomon|(?:Salomon|David) .{0,80}(?:Hiram|Tyri)|cedr\w+ .{0,60}(?:Libano|libano) .{0,60}(?:templ\w+|domum|Hiram|aedific)|ligna cedrina|lapides .{0,40}(?:grand\w+|quadr\w+|polit\w+) .{0,60}templ\w+|triginta milia .{0,40}(?:operari|vir)|Gibl\w+|\bGebal\b|bellum .{0,40}David .{0,60}(?:non potuit|non aedific)'),
    (6, r'(?:templ\w+|domus) .{0,100}(?:Salomon|Salomonis) .{0,100}(?:aedific|constru)|Salomon .{0,100}(?:templ\w+|domum Domini) .{0,60}(?:aedific|constru)|aedificavit Salomon .{0,60}(?:templ\w+|domum)|malleus .{0,40}(?:et|aut) (?:securis|ascia)|sine (?:strepitu|sonitu) .{0,40}(?:malle\w+|ferr\w+)|malleus et securis|templum .{0,60}(?:sexaginta cubit|longitudin\w+ .{0,30}cubit)|oraculum\b.{0,100}cherub\w*|cherubim .{0,100}(?:oliv\w+|ex ligno|decem cubit\w+)|(?:sanctum sanctorum|Sancta Sanctorum) .{0,80}(?:Salomon|templ)|templum .{0,40}Salomon\w*|septem annis .{0,40}(?:aedific|templ)'),
    (7, r'Salomon\w* .{0,100}(?:Iachin|Booz|columnas|mare aeneum|mare fusile|luteres|duodecim boves)|Iachin\b|\bBooz\b.{0,60}(?:columna|Iachin)|columnas .{0,60}(?:aeneas|templ\w+|porticu)|mare aeneum|mare fusile|duodecim boves|domum saltus Libani|\bHiram\b.{0,80}(?:Tyr|aeris|aere)|thronum .{0,60}(?:Salomon|ebur|ebore)'),
    (8, r'dedicati\w+ templi|dedicatio templi|Salomon .{0,100}(?:orat\w+|oravit|extendit manus|genua|expandit)|oratio Salomon\w*|arcam foederis .{0,100}(?:templ\w+|in sancta sanctorum|oracul\w+)|nubes implevit domum|nubes .{0,60}domum Domini|si caelum et caeli caelorum|caelum et caeli caelorum .{0,60}non te capiunt|non te capiunt|non capiunt te|(?:caeli|coeli) caelorum .{0,80}(?:te non|non te)|alienigen\w+ .{0,60}(?:venerit|veniet|orav)|Deus .{0,40}(?:habitabit|habitare) .{0,40}(?:super terram|cum hominibus)|Salomon .{0,40}(?:templ\w+ )?dedic|scenopegi\w+ .{0,60}Salomon|Salomon .{0,60}scenopegi\w+|victimas pacificorum|ante altare Domini .{0,60}Salomon'),
    (9, r'(?:apparuit|visio) .{0,40}Dominus .{0,40}(?:Salomon\w*|secundo)|Salomon\w* .{0,60}apparuit Dominus|Domino apparente Salomoni|\bChabul\b|Hiram .{0,60}(?:viginti civitat\w+|Chabul|Galilaea)|\bGezer\b|\bGazer\b|\bMello\b|\bOphir\b|Ophir\b|\bAsiongaber\b|Asiongaber|classem .{0,60}Salomon|quae\w* in proverbium|sibilabit|sibilabunt|abiciam a facie mea|abiciam .{0,20}templum'),
    (10, r'regina Saba\b|regina Sabae|regina Sab\w+|regina austri|regina Austri|regina Meridiei|regina Meridiana|regina Meridie|Saba\b.{0,60}Salomon|Salomon .{0,60}\bSaba\b|Sabaeae\b|Candac\w*|aenigmat\w+ .{0,80}Salomon|Salomon .{0,80}aenigmat\w+|beati (?:viri tui|servi tui|sunt servi tui)|thronum .{0,40}(?:ebore|eburneum|eburn\w+)|thronus eburneus|thronum eburneum|sex gradus|sexcenti sexaginta sex|sexcentorum sexaginta sex|ligna thyina|thyina|leunculi'),
    (11, r'\bSalomon\b .{0,200}(?:mulieres|uxores)|(?:mulieres|uxores) .{0,200}\bSalomon\b|septingentae uxores|\bAhias\b.{0,60}Silo|Ahias Silonites|pallium novum|duodecim partes|\bHadad\b|\bRazon\b|Moloch\b|\bChamos\b|\bAstarthen\b|\bAstarthe\b|lapsus Salomonis|lapsu Salomonis|casus Salomonis|peccatum Salomonis|poenitentia Salomonis|poenitentiam .{0,30}Salomon\w+|Salomon .{0,60}(?:poenitu\w+|poenitentiam|salvus|damn\w+|salutem)|an Salomon salvus|salus Salomon\w*|apostat\w+ Salomon\w*|Salomon .{0,60}apostat'),
]


def rodar(grupo, arquivo, titulo, autor, curto, obras, por_obra=4, nota_extra='', regras=None, cap_pistas=None, so_citacoes=False):
    """Corta as passagens de `obras` e grava `arquivo` em cada capítulo achado; ausentes nos demais."""
    res = achar(obras, regras or REGRAS, por_obra=por_obra, so_citacoes=so_citacoes)
    n, tot = 0, 0
    for cap in C.CAPS:
        tr = res.get(cap)
        if not tr:
            C.ausente(cap, grupo, f'{curto}: nenhuma passagem localizada sobre 1 Rs {cap} nas obras varridas (citação de Migne ou palavra-chave).')
            continue
        kb = gravar_cap(cap, arquivo, titulo, autor, obras, tr, curto=curto, nota_extra=nota_extra)
        n += 1
        tot += len(tr)
        print(f'1 Rs {cap:2d}: {len(tr)} trecho(s) {kb // 1024} KB')
    for cap, linha in (cap_pistas or {}).items():
        C.pista(cap, grupo, linha)
    C.gravar_extras(grupo)
    C.finalizar()
    print(n, 'arquivos;', tot, 'trechos')
    return n
