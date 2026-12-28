"""Auxiliar dos scripts jr-gregos-* / jr-ori-* (Jeremias). Importar com importlib (nome com hífen). Não se roda sozinho.
As edições gregas impressas seguem cabeçalhos «ΚΕΦΑΛ. Xʹ.» já na ordem hebraica (= a nossa): corta-se por eles e confere-se com C.pontuar."""
import bisect, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jeremias_comum as C
C.CAPS[:] = range(1, 53)  # o comum traz 1–66 (herdado de Isaías)

RODAPE = C.RODAPE_KH
WAYBACK = 'http://web.archive.org/web/2024/'


def fonte(pasta, arquivo):
    u = C.khazarzar_url(pasta, arquivo)
    return f'{u} (se o site estiver fora do ar: {WAYBACK}{u.replace("https://", "http://")})'


def campos(autor, obra, passagem, edicao, font, cobre, lingua='grc'):
    return {'Autor': autor, 'Obra': obra, 'Passagem': passagem, 'Edição': edicao, 'Fonte': font, 'Cobre': cobre,
            'Oriental': 'sim', 'Língua': lingua}


_BETA = str.maketrans('abgdezhqiklmncoprsjtufxywvABGDEZHQIKLMNCOPRSTUFXYWV#%', 'αβγδεζηθικλμνξοπρσςτυφχψωῃΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩῌᾳῳ')
_DIAC = re.compile('[/\\\\=()|+½¿¸¹ìÍÀÁÂÃÄÅãåàâáÜÓÒÔÕÐ¨¯]')
_SINAL = re.compile('[a-zA-Z][/\\\\=()ìÍ¿½¸¹ÀÃÂÁ]')
CONVERTIDA = '[fonte antiga convertida, sem acentos] '


def beta(s):
    """Linha em codificação de fonte antiga (khazarzar) -> grego sem acentos."""
    s = re.sub(r'\{1|\}1', '', s).replace('"6', '"')
    return _DIAC.sub('', s).translate(_BETA).replace('9', '"')


def do_cache(rel):
    """Linhas limpas de um texto em pesquisa/cache/<rel> (sem rodapé nem número de página)."""
    t = C.ler(os.path.join(C.RAIZ, 'cache', rel))
    out = []
    for l in t.replace('\f', '\n').split('\n'):
        s = l.replace('\xa0', ' ').strip()
        if not s or any(s.startswith(r) for r in RODAPE) or re.fullmatch(r'\d{1,4}', s):
            continue
        s = s.replace('∆', 'Δ').replace('µ', 'μ')
        if not re.search('[α-ωἀ-ῼ]', s) and (_SINAL.search(s) or (out and out[-1].startswith('\x01') and re.search('[a-z]', s))):
            s = '\x01' + beta(s)
        out.append(s)
    # marca só a primeira linha de cada bloco convertido
    ant = False
    for i, l in enumerate(out):
        conv = l.startswith('\x01')
        if conv:
            out[i] = ('' if ant else CONVERTIDA) + l[1:]
        ant = conv
    return out


def norm(s):
    return re.findall(r'[α-ω]+', C.sem_acento(s).lower().replace('ς', 'σ'))


def palavras(t):
    """[(palavra, pos no texto)]; junta palavra partida com hífen no fim da linha."""
    P = []
    for m in re.finditer(r'(?:[^\s-]|-(?!\s))+(?:-\s+(?:[^\s-]|-(?!\s))+)*', t):
        for p in norm(re.sub(r'-\s+', '', m.group(0))):
            P.append((p, m.start()))
    return P


_GN = {'Α':1,'Β':2,'Γ':3,'Δ':4,'∆':4,'Ε':5,'Ϛ':6,'ϛ':6,'Σ':6,'ς':6,'Ζ':7,'Η':8,'Θ':9,'Ι':10,'Κ':20,'Λ':30,'Μ':40,'Ν':50}
_PALAVRA = {'ΠΡΩΤΟΝ':1}


def num_grego(s):
    s = C.sem_acento(s).replace('ϛ', 'Ϛ').replace('ς', 'Ϛ').upper()
    if s in _PALAVRA:
        return _PALAVRA[s]
    return sum(_GN.get(c, 0) for c in s)


CAB = re.compile(r'ΚΕΦ(?:ΑΛ(?:ΑΙΟΝ)?)?(?![α-ωΑ-Ω])\s*\.?\s*(ΠΡΩΤΟΝ|(?:[ΑΒΓΔ∆ΕϚΣςϛΖΗΘΙΚΛΜΝ] ?){0,4})(?![α-ωά-ώ])')


def cabecalhos(t):
    """[(pos, cap)] dos «ΚΕΦ. Xʹ»; numeral ilegível (ϛ perdido) = anterior + 1."""
    out, ant = [], 0
    for m in CAB.finditer(t):
        g = re.sub('[ϚΣςϛ]+', 'Ϛ', m.group(1).replace(' ', ''))
        n = num_grego(g) if g else ant + 1
        if n <= ant and g.endswith(('Σ', 'ς')):
            n = ant + 1
        if ant < n <= 52:
            out.append((m.start(), n))
            ant = n
    return out


def cortar_cab(t, manual=None):
    """{cap: trecho} pelos cabeçalhos; manual = {cap: primeiras palavras do trecho} para os que faltam ou estão errados.
    O que vem antes do primeiro cabeçalho vai no primeiro capítulo."""
    ini = {c: p for p, c in cabecalhos(t)}
    P = palavras(t)
    w = [p[0] for p in P]
    for c, frag in (manual or {}).items():
        q = norm(frag)
        pos = next((P[i][1] for i in range(len(w) - len(q)) if w[i:i + len(q)] == q), None)
        if pos is None:
            raise SystemExit(f'âncora não achada: {c} {frag}')
        ini[c] = pos
    ordem = sorted(ini, key=lambda c: ini[c])
    ini[ordem[0]] = 0
    return {c: t[ini[c]:ini[ordem[n + 1]] if n + 1 < len(ordem) else len(t)].strip() for n, c in enumerate(ordem)}


def dominante(c, seg):
    p = C.pontuar(re.sub(r'-\s*\n', '', seg))
    if not p:
        return None
    m = max(p, key=p.get)
    return True if p.get(c, 0) == p[m] else (m, p[m], p.get(c, 0))


def lxx_cap(c):
    """Capítulo(s) da LXX para o nosso capítulo, para o cabeçalho."""
    d = {46: '26', 47: '29', 48: '31', 49: '25,14–20; 29; 30 (em parte)', 50: '27', 51: '28', 25: '25,1–13 e 32', 45: '51,31–35', 44: '51,1–30', 52: '52'}
    if c in d:
        return d[c]
    return str(c) if c < 25 else str(c + 7)


def passagem(c):
    return f'Jr {c} (LXX {lxx_cap(c)})'


def cadeia(hits):
    """subsequência não decrescente (por chave) de peso máximo, em ordem de posição."""
    N = 67 * 1000
    tree = [(0, -1)] * (N + 1)
    ant, tot = [-1] * len(hits), [0] * len(hits)
    for j, (i, k, p) in enumerate(hits):
        best, arg, x = 0, -1, k
        while x > 0:
            if tree[x][0] > best:
                best, arg = tree[x]
            x &= x - 1
        tot[j], ant[j] = best + p, arg
        x = k
        while x <= N:
            if tree[x][0] < tot[j]:
                tree[x] = (tot[j], j)
            x += x & -x
    j = max(range(len(hits)), key=lambda q: tot[q])
    out = []
    while j >= 0:
        out.append(hits[j])
        j = ant[j]
    return out[::-1]


def colunas(seg, t, vol):
    cs = [int(x) for x in re.findall(r'(?<![\d.])%d\.(\d{1,4})(?![\d.])' % vol, seg)]
    ant = None
    p = t.find(seg[:200])
    if p > 0:
        a = re.findall(r'(?<![\d.])%d\.(\d{1,4})(?![\d.])' % vol, t[:p])
        ant = int(a[-1]) if a else None
    if ant is not None:
        cs = [ant] + cs
    if not cs:
        return None
    return f'{min(cs)}–{max(cs)}' if max(cs) > min(cs) else str(cs[0])


def registrar(script, obra, caps, arquivos, problemas=''):
    d_ = os.path.join(C.CACHE, 'relatorios')
    p = os.path.join(d_, 'achados-gregos.json')
    d = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []
    d = [x for x in d if x['script'] != script]
    d.append({'script': script, 'obra': obra, 'caps': sorted(set(caps)), 'arquivos': arquivos, 'problemas': problemas})
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(os.path.join(d_, 'progresso-gregos.md'), 'a', encoding='utf-8') as f:
        f.write(f'- {script}: {obra}; {len(set(caps))} caps; {arquivos} arquivos. {problemas}\n')


def faixa(caps):
    r, cs = [], sorted(set(caps))
    for c in cs:
        if r and r[-1][1] == c - 1:
            r[-1][1] = c
        else:
            r.append([c, c])
    return ', '.join(str(a) if a == b else f'{a}–{b}' for a, b in r)
