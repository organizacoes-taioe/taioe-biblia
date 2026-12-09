"""Auxiliar do grupo `modernos` (Juízes): passagens de obras latinas que citam o Juízes, cortadas por parágrafo, por capítulo.

Dois sinais, como em js-lat-ambrosio.py: (1) notas de Migne «N: (Judic. XIV, 14)» (capítulo da Vulgata, sem conversão: Jz tem a mesma divisão;
a nota aponta o parágrafo onde está a chamada [N]); (2) palavras-chave (regex por capítulo). O corte é o parágrafo (bloco entre linhas em branco, com o bloco
de notas que o segue), limitado a ~3500 caracteres em volta do achado: APROXIMADO. Máximo de `por_obra` trechos por (capítulo, obra), notas primeiro.
"""
import glob, os, re, shutil
import _juizes_comum as C

NOTA = re.compile(r'^\s+(\d+): \((?:Judic|Iudic|Jud|Iud|Judicum)\.?,?\s*([IVXL]+)\.?\s*,?\s*([^)]*)\)')
NOTA_RE = re.compile(r'^\s*(_{5,}|\d+: \()')
OUTROS = os.path.expanduser('~/Geremias/Software MEU/taioe/biblia/pesquisa/cache')  # caches de outros livros (só leitura)
EXCL = re.compile(r'Judaei|Judaeor|Judicium|judicii')


def garantir(idno):
    """Põe cc_<idno>.txt no cache do Juízes (copia de outro cache, se houver; senão baixa)."""
    nome = f'cc_{idno}.txt'
    if not os.path.exists(C.caminho(nome)):
        for f in glob.glob(os.path.join(C.RAIZ, 'cache', '*', nome)) + glob.glob(os.path.join(OUTROS, '*', nome)) + glob.glob(os.path.join(OUTROS, '*', '*', nome)):
            os.makedirs(C.CACHE, exist_ok=True)
            shutil.copy(f, C.caminho(nome))
            break
    return C.cc_linhas(idno)


def converter(cap, v):
    return cap  # Jz: NV, Vulgata e LXX com a mesma divisão de capítulos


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
        'Obra': 'passagens sobre o Juízes em: ' + '; '.join(sorted({obras[t[0]][0] for t in trechos})),
        'Passagem': f'Jz {cap}; {len(trechos)} trecho(s) (colunas da PL no rótulo de cada um)',
        'Edição': ' e '.join(f'PL {v}' for v in sorted(vols)) + ' (Migne, Patrologia Latina; texto do Corpus Corporum; as colunas estão no rótulo de cada trecho)',
        'Fonte': 'https://mlat.uzh.ch/ (Corpus Corporum, PL): idno ' + ', '.join(str(i) for i in sorted({t[0] for t in trechos})),
        'Cobre': f'Jz {cap}: só os parágrafos de outras obras em que cita ou comenta este capítulo (corte por palavra-chave ou por nota de Migne: aproximado)' + extra_cob,
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte APROXIMADO: cada trecho é o parágrafo em que o autor cita Juízes (nota de Migne «(Judic. N, v)» ou palavra-chave), com as notas de Migne; '
            'o parágrafo pode tratar também de outros assuntos e a atribuição do capítulo pode errar (nome sem outro contexto: Sansão cai em Jz 16, mas pode ser Jz 13–15; Gedeão em Jz 6, mas pode ser 7–8; Débora em Jz 4, mas pode ser 5). ' + nota_extra)
    C.gravar(cap, arquivo, titulo, campos, corpo, nota)
    return len(corpo)


# ---------------------------------------------------------------- palavras-chave latinas por capítulo (APROXIMADO; Vulgata/Padres)
REGRAS = [
    (1, r'Adonibezec|Adoni-?bezec|Axa .{0,30}(irriguum|Caleb)|Axa filia Caleb'),
    (2, r'Bochim|locus flentium|locus lacrimarum'),
    (3, r'Aod .{0,40}(Eglon|gladi|sinistr)|Eglon|Othoniel|Samgar'),
    (4, r'Debbor?a|Debora|\bBarac\b|Sisara|Sisaram|Iahel|Jahel|Jael'),
    (5, r'canticum Deborae|cantico Deborae|canticum Debor'),
    (6, r'\bGedeon|\bGideon|\bvellus\b|sicco vellere|\bvelleris\b|\bvellere (siccum|Gedeon)'),
    (7, r'trecent\w+ (viri|viros|virorum)|lagunculis|lagunculas|gladius Domini et Gedeon'),
    (8, r'ephod .{0,30}Gedeon|Gedeon .{0,30}ephod|Zebee et Salmana|Zebee|Salmana'),
    (9, r'Abimelech .{0,50}(Gedeon|Sichem|turr|mola|frat|Thebes)|Joatham|Jotham|Ioatham|rubus .{0,30}ignis'),
    (10, r'\bThola\b|Jair .{0,20}Galaadit|\bIair\b'),
    (11, r'Jeph?t[eh]\w*|Iephth?\w*|Iepht'),
    (12, r'Sibboleth|Schibboleth|Scibboleth|Sebboleth|Abesan|Ahialon'),
    (13, r'Manue\b|Manoe\b|Manoa\b|nazar(a)?e(us|i) .{0,40}Samson|Samson .{0,40}nazar|nativitas Samson'),
    (14, r'Samson .{0,60}leon|leon\w* .{0,60}Samson|aenigma Samson|problema Samson|de comedente exivit cibus|de forti egressa est dulcedo|favum .{0,40}leon|mel .{0,30}ore leonis|triginta sindones|Thamnatha|Thamna\b'),
    (15, r'maxilla asini|maxilla .{0,30}Samson|Samson .{0,60}maxill|vulpes .{0,30}(faces|tedas|Samson)|trecentas vulpes|tercentas vulpes|Lechi\b|Ramathlechi'),
    (16, r'Dalila|Delila|Dalilah|portas Gazae|capill\w+ .{0,30}Samson|Samson .{0,60}(capill|comam|tonsur|rasi|raso|crines)|Samson .{0,100}(columnas|moriens|mortuus)|morietur anima mea cum Philisth|moriatur anima mea cum Philisth|\bSams[oó]n\w*'),  # Sansão sem outro contexto: posto em 16 (pode ser 13–15)
    (17, r'Michas|Micha .{0,40}(idol|Levit|sacerdot|ephod|teraphim)|Mica .{0,30}(Levit|ephod)'),
    (18, r'Laïs|Lais\b|Laisch'),
    (19, r'Levit\w+ .{0,40}concubin|concubin\w+ .{0,40}Levit|Gabaa|Gabaath|Gibea'),
    (20, r'Beniamin .{0,60}(bell|Israel|trib)|tribus Beniamin|tribu Beniamin'),
    (21, r'virgin\w+ .{0,30}(Silo|Jabes)|Jabes Galaad|Jabes-Galaad|Jabis Galaad'),
]


def rodar(grupo, arquivo, titulo, autor, curto, obras, por_obra=4, nota_extra='', regras=None, cap_pistas=None):
    """Corta as passagens de `obras` e grava `arquivo` em cada capítulo achado; ausentes nos demais. Imprime o resumo."""
    res = achar(obras, regras or REGRAS, por_obra=por_obra)
    n, tot = 0, 0
    for cap in C.CAPS:
        tr = res.get(cap)
        if not tr:
            C.ausente(cap, grupo, f'{curto}: nenhuma passagem localizada sobre Jz {cap} nas obras varridas (nota de Migne ou palavra-chave).')
            continue
        kb = gravar_cap(cap, arquivo, titulo, autor, obras, tr, curto=curto, nota_extra=nota_extra)
        n += 1
        tot += len(tr)
        print(f'Jz {cap:2d}: {len(tr)} trecho(s) {kb // 1024} KB')
    for cap, linha in (cap_pistas or {}).items():
        C.pista(cap, grupo, linha)
    C.gravar_extras(grupo)
    C.finalizar()
    print(n, 'arquivos;', tot, 'trechos')
    return n
