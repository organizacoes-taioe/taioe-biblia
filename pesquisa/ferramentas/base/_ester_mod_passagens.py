"""Auxiliar do grupo `mod` (Ester): passagens de obras latinas que citam Ester («Esther», «Hester»), cortadas por parágrafo, por capítulo NOSSO (1–10).

Dois sinais, como em _judite_mod_passagens.py: (1) citações de Migne «(Esther. XIV, 3)» (notas «N: (Esther. …)» e citações entre parênteses no texto); a numeração de Migne é a da
Vulgata de Jerônimo (16 capítulos): C.cap_vg(cap, v) leva ao NOSSO capítulo (Vg 11–12 = nosso 1; 13,1-7 = 3; 13,8–15,3 = 4; 15,4-19 = 5; 16 = 8; 10,4–11,1 = 10). A passagem exata da
Vulgata fica no rótulo do trecho. (2) palavras-chave distintivas por capítulo (REGRAS; APROXIMADO). Corte: o parágrafo, limitado a ~3500 caracteres em volta do achado.
"""
import glob, os, re, shutil
import _ester_comum as C

CIT = re.compile(r'(?<![\w.])(?:Esther|Hester|Hesther|Esth|Hest)\b\.?\s*,?\s*(?:lib\.\s*)?(?:cap\.\s*)?([IVXL]+\b|\d+)\s*\.?\s*(?:,\s*(\d+))?')
APOC = re.compile(r'(?!x)x')  # sem apócrifo ligado a Ester
NOTA_RE = re.compile(r'^\s*(_{5,}|\d+: \()')
NOTALIN = re.compile(r'^\s+(\d+): \(')
OUTROS = os.path.join(C.RAIZ, 'cache')  # caches de outros livros (só leitura; 'cache' é link para o da pasta principal)
APOCS = []  # (nome, vol, col) de parágrafos que citam «III Esdr.» (apócrifo): só pista
SEMCAP = re.compile(r'\((?:Esther|Hester)\.?\)')  # só a citação abreviada sem capítulo; o nome solto vai pelas palavras-chave
SEMCAPS = []  # citações «(Esther.)» sem capítulo: só pista
EXCL = re.compile(r'(?!x)x')  # sem exclusão


def garantir(idno):
    """Põe cc_<idno>.txt no cache de Ester (copia de outro cache, se houver; senão baixa)."""
    nome = f'cc_{idno}.txt'
    if not os.path.exists(C.caminho(nome)):
        for f in glob.glob(os.path.join(OUTROS, '*', nome)) + glob.glob(os.path.join(OUTROS, '*', '*', nome)):
            os.makedirs(C.CACHE, exist_ok=True)
            shutil.copy(f, C.caminho(nome))
            break
    return C.cc_linhas(idno)


def converter(cap, v):
    """Vulgata (Migne, 1–16) -> nosso capítulo (1–10) por C.cap_vg; fora de 1–16, KeyError."""
    if not 1 <= cap <= 16:
        raise KeyError(cap)
    return C.cap_vg(cap, v if v is not None else 1)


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
            achados.setdefault(cap, []).append((1 if via == 'palavra-chave' else 0, a, b, via))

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
                vg = (num(m.group(1)), int(m.group(2)) if m.group(2) else None)
                cap = converter(*vg)
            except (KeyError, ValueError):
                continue
            k = nota.group(1)
            anc = next((j for j in range(i, max(0, i - 80), -1) if f'[{k}]' in L[j] and not NOTA_RE.match(L[j])), None)
            if anc is not None:
                add(cap, f'nota de Migne, Vg {vg[0]},{vg[1] or "?"}', anc)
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
                        vg = (num(m.group(1)), int(m.group(2)) if m.group(2) else None)
                        cap = converter(*vg)
                    except (KeyError, ValueError):
                        continue
                    add(cap, f'citação no texto, Vg {vg[0]},{vg[1] or "?"}', i)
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
        'Obra': 'passagens sobre Ester em: ' + '; '.join(sorted({obras[t[0]][0] for t in trechos})),
        'Passagem': f'Est {cap}; {len(trechos)} trecho(s) (colunas da PL no rótulo de cada um)',
        'Edição': ' e '.join(f'PL {v}' for v in sorted(vols, key=str)) + ' (Migne, Patrologia Latina; texto do Corpus Corporum; as colunas estão no rótulo de cada trecho)',
        'Fonte': 'https://mlat.uzh.ch/ (Corpus Corporum, PL): idno ' + ', '.join(str(i) for i in sorted({t[0] for t in trechos})),
        'Cobre': f'Est {cap}: só os parágrafos de outras obras em que cita ou comenta este capítulo (corte por citação de Migne ou palavra-chave: aproximado)' + extra_cob,
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte APROXIMADO: cada trecho é o parágrafo em que o autor cita Ester (citação de Migne «(Esther. N, v)», pela Vulgata de Jerônimo, que o rótulo dá como «Vg N,v» ou palavra-chave), com as notas de Migne; '
            'o parágrafo pode tratar também de outros assuntos e a atribuição do capítulo pode errar (as palavras-chave são frases e nomes distintivos de Judite; o nome sozinho vai ao capítulo 1, como menção geral, e o capítulo exato deve ser conferido); '
            'numeração de Migne = Vulgata de Jerônimo (16 capítulos, acréscimos gregos no fim): o capítulo foi convertido ao NOSSO (10 capítulos) por C.cap_vg; conferir pelo conteúdo. ' + nota_extra)
    C.gravar(cap, arquivo, titulo, campos, corpo, nota)
    return len(corpo)




# palavras-chave distintivas por capítulo (APROXIMADO; a primeira que casar vale: do mais específico ao mais genérico; nome solto = menção geral)
REGRAS = [
    (10, r'[Ff]ons parvus,? qui crevit in fluvium|[Pp]arvus fons|duae sortes|[Mm]ardochae\w* .{0,100}(?:secundus (?:a|post) rege|magnus in domo regis|vicarius regis)|[Ss]olis et lucis|Dositheus|Lysimachus Ptolomaei|[Ee]pistolam Phurim'),
    (9, r'\bPhurim\b|\bPurim\b|\bPhurai\b|dies Phurim|decem filios Aman|decem filii Aman|quartadecima .{0,40}Adar|tertiadecima .{0,40}Adar|mense Adar|\bAdar\b'),
    (8, r'(?:Ester|Esther|Hester) .{0,80}domum Aman|domum Aman .{0,60}(?:Ester|Esther|Hester|Mardoch)|annulum .{0,60}Mardoch\w*|veredarii|epistol\w+ .{0,60}(?:Mardoch\w+ .{0,60})?(?:Iudaei|Judaei) .{0,60}(?:ulcisc\w+|armari|resist\w+)|Mardoch\w+ .{0,60}hyacinth\w+|Sion .{0,30}Susan|multi .{0,40}(?:gentibus|populis) .{0,60}(?:Iudaeorum|Judaeorum) religionem|Iudaei fierent|Judaei fierent'),
    (7, r'[Ss]uspensus est Aman|[Ss]uspendite eum|Aman .{0,100}(?:patibul\w+|suspen\w+|lectul\w+|pedibus reginae|prostrat\w+ .{0,30}reginae)|[Hh]arbona|[Ee]xtrem(?:a|ae) .{0,30}reginam|(?:Ester|Esther|Hester) .{0,80}(?:hostis|adversarius) (?:noster|pessimus)|ira regis (?:quievit|requievit)'),
    (6, r'[Ii]nsomnem|[Ii]nsomnis|annales (?:et )?historias|[Ss]ic honorabitur|Aman .{0,100}(?:equum|equo|plate\w+|honor\w+ .{0,40}rex)|Mardoch\w+ .{0,80}(?:equo|equum|plateam|honorat\w+)'),
    (5, r'[Vv]irgam auream|[Vv]irga aurea|[Ss]cept\w+ aure\w+|[Cc]onvertit (?:Deus|Dominus) spiritum regis in mansuetudinem|spiritum regis in mansuetudinem|[Nn]on pro te,? sed pro omnibus haec lex constituta est|(?:Ester|Esther|Hester) .{0,100}(?:corruit|decidit|svan\w+|defecit|exanimat\w+|pallu\w+|expaves\w+|inclinavit caput super)|[Dd]imidiam partem regni|(?:Ester|Esther|Hester) .{0,100}(?:ante regem|in conspectu regis|ad regem (?:ingress\w+|intr\w+))|quinquaginta cubit\w+|\bZares\b|\bZeres\b|mutavit Deus spiritum regis|Aman .{0,60}convivi\w+ .{0,60}regin\w+'),
    (4, r'[Dd]omine,? (?:Domine,? )?rex omnipotens|[Dd]omine mi,? qui rex noster es solus|[Tt]u scis necessitatem meam|necessitatem meam,? quia|[Ss]i perii,? perii|[Ee]t quis novit utrum idcirco|[Qq]uis novit,? utrum|[Ii]eiunate pro me|[Tt]acueris .{0,60}(?:liberati|aliunde|domus)|ad hoc (?:in )?regnum|in tempore tribulationis|[Nn]on enim est nobis (?:aliud )?(?:auxilium|adiutor)|[Mm]emento,? Domine,? et ostende te|[Pp]ater (?:meus )?sum in manu mea periculum|[Ss]ordidata|(?:Ester|Esther|Hester) .{0,100}(?:oravit|orationem|oratione|luxit|lugens|cinere|ieiun\w+|vestes? (?:regni|luct\w+)|tribus diebus)|Mardoch\w+ .{0,100}(?:scidit|sacco|cinere|ieiun\w+|oravit|oratio\w*)|\bAthach\b|[Ss]ingularis? (?:in)? mea periculo|in manu mea periculum'),
    (3, r'[Aa]man .{0,150}(?:Agag\w*|Amalec\w*|genua|adorar\w+|flect\w+|sortes|sortem|decem milia talentorum|annulum|perdere|exterminar\w+|delere|interfic\w+|occid\w+)|(?:Agag|Amalec\w*) .{0,60}\bAman\b|[Ee]pistol\w+ .{0,60}\bAman\b|[Ee]xemplar epistolae|[Aa]rtaxerx\w+ rex magnus|[Ff]lectebant genua|\bAmadath\w*|\bAman\b|\bHaman\b|[Dd]ecem milia talentorum'),
    (2, r'(?:Ester|Esther|Hester) .{0,100}(?:adopt\w+|neptis|filia fratris|orphan\w+|reginam fe\w+|regin\w+ (?:facta|effecta|constitut\w+)|diadem\w+|coron\w+|myrrh\w+|mundum muliebr\w+|puell\w+|regnum ascendit)|\bEdissa\b|\bEdesse\b|\bAdassa\b|\bHadassa\b|\bEgeus\b|\bEgei\b|decem et septem puell\w+|\bBagathan\b|\bEsther\b|\bHester\b|\bHesther\b|\bEster\b'),
    (1, r'[Vv]asthi|\bVasti\b|[Ee]x quo regina [Vv]asthi|[Cc]onvivi\w+ .{0,50}Assuer\w+|centum viginti septem provinci\w+|[Ss]omnium (?:Mardoch\w+|quod vidit)|(?:duo|duos|duo magni) dracon\w+ .{0,80}(?:Mardoch\w+|fons|aqua|pugn\w+)|[Mm]ardoch\w+ .{0,100}(?:somni\w+|visio\w*|vidit|dormi\w+)|[Ff]ons parvus .{0,40}Mardoch|\bAssuerus\b|\bAssueri\b|\bAssuero\b|\bAssuerum\b|\bArtaxerx\w+|\bMardoch\w+|\bMardach\w+|\bMardocheus\b'),
]


def rodar(grupo, arquivo, titulo, autor, curto, obras, por_obra=4, nota_extra='', regras=None, cap_pistas=None, so_citacoes=False):
    """Corta as passagens de `obras` e grava `arquivo` em cada capítulo achado; ausentes nos demais."""
    res = achar(obras, regras or REGRAS, por_obra=por_obra, so_citacoes=so_citacoes)
    n, tot = 0, 0
    for cap in C.CAPS:
        tr = res.get(cap)
        if not tr:
            C.ausente(cap, grupo, f'{curto}: nenhuma passagem localizada sobre Est {cap} nas obras varridas (citação de Migne ou palavra-chave).')
            continue
        kb = gravar_cap(cap, arquivo, titulo, autor, obras, tr, curto=curto, nota_extra=nota_extra)
        n += 1
        tot += len(tr)
        print(f'Est {cap:2d}: {len(tr)} trecho(s) {kb // 1024} KB')
    if SEMCAPS:
        vistos = list(dict.fromkeys(SEMCAPS))
        C.pista(2, grupo, f'{curto}: citações «(Esther.)» SEM capítulo (conferir; podem ser de qualquer capítulo): ' + '; '.join(f'{n}, PL {v}' + (f', col. {c}' if c else '') for n, v, c in vistos[:12]) + (f' (+{len(vistos) - 12})' if len(vistos) > 12 else ''))
    for cap, linha in (cap_pistas or {}).items():
        C.pista(cap, grupo, linha)
    C.gravar_extras(grupo)
    C.finalizar()
    print(n, 'arquivos;', tot, 'trechos')
    registrar(grupo, titulo, [c for c in C.CAPS if res.get(c)], f'{n} arquivos em {n} caps; {tot} trechos; palavra-chave APROXIMADA, ruído provável')
    return n


import json


def registrar(script, obra, caps, problemas, arquivos=None):
    """Mantém cache/ester/relatorios/achados-modernos.json (uma entrada por script, regravada)."""
    p = os.path.join(C.CACHE, 'relatorios', 'achados-modernos.json')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    L = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []
    L = [x for x in L if x.get('script') != script]
    L.append({'script': script, 'obra': obra, 'caps': caps, 'arquivos': arquivos if arquivos is not None else len(caps), 'problemas': problemas})
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(L, f, ensure_ascii=False, indent=1)
