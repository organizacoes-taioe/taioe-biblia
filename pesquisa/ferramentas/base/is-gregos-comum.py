"""Auxiliar dos scripts is-gregos-* / is-ori-* (Isaías). Importar com importlib (nome com hífen). Não se roda sozinho.
Corta comentário grego corrido por capítulo: acha as citações da LXX de Isaías no texto, escolhe a cadeia não
decrescente mais pesada de (cap, v) e põe a fronteira no primeiro lema de cada capítulo."""
import bisect, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _isaias_comum as C

RODAPE = C.RODAPE_KH
WAYBACK = 'http://web.archive.org/web/2024/'
NOTA_8 = 'O v. 8,23 (= Vulgata 9,1) vai também no arquivo do cap. 9 (e o trecho dele repete-se ali).'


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


_IX = {}


def indice():
    """gram -> (cap, v) para sequências de 4 e 5 palavras da LXX que só estão num versículo."""
    if not _IX:
        tmp = {}
        for (c, v), pal in C.lxx().items():
            for n in (4, 5):
                for k in range(len(pal) - n + 1):
                    tmp.setdefault(tuple(pal[k:k + n]), set()).add((c, v))
        C._LXX.clear()
        for g, s in tmp.items():
            if len(s) == 1:
                _IX[g] = next(iter(s))
    return _IX


def achados(P):
    ix, w = indice(), [p[0] for p in P]
    out = []
    for i in range(len(w)):
        for n in (4, 5):
            cv = ix.get(tuple(w[i:i + n]))
            if cv:
                out.append((i, cv[0] * 1000 + cv[1], 1 if n == 4 else 2))
    return out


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


def inicio_frase(t, pos, teto=350):
    a = max(0, pos - teto)
    m = None
    for m in re.finditer(r'(?:[.;·»]\s+|[.·]\s*(?=\d))', t[a:pos]):
        pass
    return a + m.end() if m else t.rfind(' ', 0, pos) + 1


def fronteiras(t, manual=None, caps=None, marca=None):
    """{cap: posição inicial} e {cap: versículo do primeiro lema achado}."""
    P = palavras(t)
    ch = cadeia(achados(P))
    w = [p[0] for p in P]
    lx = dict(C.lxx())
    C._LXX.clear()
    ini, ver = {}, {}
    porcap = {}
    for i, k, p in ch:
        porcap.setdefault(k // 1000, []).append((i, k % 1000, p))
    ant_fim = 0
    for c in range(1, 67):
        hs = porcap.get(c)
        if not hs:
            continue
        sel = None
        for n, (i, v, p) in enumerate(hs):  # primeiro achado sustentado por outros do mesmo capítulo
            if sum(1 for q in hs[n:n + 8] if q[0] - i <= 25) >= 3:
                sel = (i, v)
                break
        sel = sel or (hs[0][0], hs[0][1])
        i, v = sel
        if v > 1:  # procurar, entre o fim do capítulo anterior e aqui, o lema dos versículos anteriores (3 palavras)
            for vv in range(1, v):
                pal = lx.get((c, vv), [])
                g3 = {tuple(pal[k:k + 3]) for k in range(len(pal) - 2)}
                for q in range(max(ant_fim, i - 1500), i):
                    if tuple(w[q:q + 3]) in g3 and sum(1 for r in range(q, q + 12) if tuple(w[r:r + 3]) in g3) >= 2:
                        i, v = q, vv
                        break
                if v == vv:
                    break
        ini[c], ver[c] = inicio_frase(t, P[i][1]), v
        ant_fim = hs[-1][0]
    primeiro = min(ini)
    ini[primeiro] = 0
    if marca:  # recuar a fronteira ao começo da seção numerada da edição em que cai o primeiro lema
        ordem = sorted(ini)
        for n, c in enumerate(ordem[1:], 1):
            if ver[c] <= 2:
                continue
            a = max(ini[ordem[n - 1]] + 200, ini[c] - 6000)
            ms = list(re.finditer(marca, t[a:ini[c] + 40]))
            if ms:
                ini[c] = a + ms[-1].start()
    w_ = [p[0] for p in P]
    for c, frag in (manual or {}).items():  # começo conferido à mão: primeiras palavras do trecho
        q = norm(frag)
        pos = next(P[i][1] for i in range(len(w_) - len(q)) if w_[i:i + len(q)] == q)
        m = re.search(r'(?<![\d.])[12]\.\d{1,3}\s+$', t[max(0, pos - 8):pos])
        ini[c] = max(0, pos - 8) + m.start() if m else pos
    return ini, ver, porcap, P


def cortar_corrido(t, manual=None, marca=None):
    """{cap: (trecho, v. do 1º lema)}; o texto é dividido inteiro, sem sobra."""
    ini, ver, porcap, P = fronteiras(t, manual, marca=marca)
    ordem = sorted(ini, key=lambda c: ini[c])
    out = {}
    for n, c in enumerate(ordem):
        b = ini[ordem[n + 1]] if n + 1 < len(ordem) else len(t)
        out[c] = (t[ini[c]:b].strip(), ver.get(c, 0))
    pos823 = None
    for i, v, p in porcap.get(8, []):
        if v == 23:
            pos823 = inicio_frase(t, P[i][1])
            break
    return out, (t[pos823:ini[9]].strip() if pos823 and 9 in ini and pos823 < ini[9] else None)


def borda64(segs):
    """As edições abrem o cap. 64 em «Se abrisses o céu» (NV 63,19b = Vulgata 64,1): o começo dele vai também no cap. 63."""
    if 63 not in segs or 64 not in segs:
        return False
    a, b = segs[63][0], segs[64][0]
    if 'νοιξ' not in C.sem_acento(b[:600]):
        return False
    fim = max(b.rfind('. ', 1200, 2200), b.rfind('· ', 1200, 2200))
    segs[63] = (a + '\n\n[começo do comentário ao v. seguinte, 63,19b (= Vulgata 64,1), repetido do cap. 64]\n\n' + b[:fim + 1 if fim > 0 else 2000].strip() + ' […]', segs[63][1])
    return True


NOTA_63 = 'Ao fim, o começo do comentário a 63,19b (= Vulgata 64,1), que a edição põe no cap. 64.'
NOTA_64 = 'Abre com o v. 63,19b da nossa numeração (= Vulgata 64,1), cujo começo vai também no cap. 63.'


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
