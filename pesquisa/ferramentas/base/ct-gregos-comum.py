"""Auxiliar dos scripts ct-gregos-* (Cântico): baixa PDFs da PG do khazarzar (ou Wayback), extrai o texto e apaga o PDF.
Uso: importlib (nome com hífen):  G = importlib.util...; ver ct-gregos-nissa.py."""
import os, sys, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _cantico_comum as C

KH = 'http://khazarzar.skeptik.net/pgm/PG_Migne/'
WB = ['', 'http://web.archive.org/web/2024id_/', 'http://web.archive.org/web/2023id_/']


def url(pasta, arq):
    import urllib.parse as up
    return KH + up.quote(pasta) + '/' + up.quote(arq)


def texto(pasta, arq, nome):
    """Texto bruto do PDF (cache .txt; PDF apagado). Devolve (texto, url) ou (None, url)."""
    u = url(pasta, arq)
    for outro in [C.CACHE] + C.CACHES_OUTROS:
        t = os.path.join(outro, nome + '.txt')
        if os.path.exists(t):
            return C.ler(t), u
    ult = None
    for pre in WB:
        try:
            q = C.baixar(pre + u, nome, minimo=3000, tentativas=2, timeout=300)
            if os.path.getsize(q) == 1048576:
                os.remove(q); ult = 'truncado 1 MiB'; continue
            t = C.pdf_texto(nome)
            C.apagar(nome)
            return t, u
        except Exception as e:  # noqa
            ult = e
    print('  não obtido:', pasta, arq, ult)
    return None, u


def limpo(t):
    out = []
    for l in t.replace('\f', '\n').split('\n'):
        s = l.replace('\xa0', ' ').strip()
        if not s or any(s.startswith(r) for r in C.RODAPE_KH):
            continue
        out.append(s.replace('∆', 'Δ').replace('µ', 'μ'))
    return out


def registrar(script, obra, caps, arquivos, problemas='', grupo='gregos'):
    p = os.path.join(C.CACHE, 'relatorios', f'achados-{grupo}.json')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    d = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []
    d = [x for x in d if x['script'] != script]
    d.append({'script': script, 'obra': obra, 'caps': sorted(set(caps)), 'arquivos': arquivos, 'problemas': problemas})
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(os.path.join(C.CACHE, 'relatorios', f'progresso-{grupo}.md'), 'a', encoding='utf-8') as f:
        f.write(f'- {script}: {obra}; caps {sorted(set(caps))[:3]}…({len(set(caps))}); {arquivos} arquivos. {problemas}\n')


# ---------------------------------------------------------------- cortes por capítulo
def gr_num(s):
    """Numeral grego com keraia (Αʹ, ιηʹ, κβʹ, μʹ) -> int, ou None."""
    s = C.sem_acento(s).lower().replace('∆', 'δ').replace('ς', 'ϛ').replace('ʹ', '').replace("'", '').replace('΄', '').replace(' ', '')
    val = dict(zip('αβγδεζηθ', (1, 2, 3, 4, 5, 7, 8, 9)))
    val.update(dict(zip('ικλμ', (10, 20, 30, 40))))
    val.update({'ϛ': 6, 'στ': 6})
    if s == 'στ':
        return 6
    n = 0
    for ch in s:
        if ch not in val:
            return None
        n += val[ch]
    return n or None


def partir(t, tam=1500):
    """Parte o texto (linhas) em pedaços de ~tam caracteres, no fim de frase quando possível."""
    ls = limpo(t) if isinstance(t, str) else t
    txt = ' '.join(ls)
    out, i = [], 0
    while i < len(txt):
        j = min(len(txt), i + tam)
        if j < len(txt):
            k = max(txt.rfind('. ', i + tam // 2, j + 200), txt.rfind('· ', i + tam // 2, j + 200))
            if k != -1:
                j = k + 1
        out.append(txt[i:j].strip())
        i = j
    return [x for x in out if x]


# ---------------------------------------------------------------- alinhamento por lema (versículos da LXX em ordem)
def _n(s):
    s = re.sub(r"[`´᾿῾'’~^\[\]<>⟨⟩{}|\-]", '', s)  # sinais de edição de papiro
    s = C.sem_acento(s).lower().replace('ς', 'σ').replace('χ', 'κ')
    return re.findall(r'[α-ω]+', s)


def palavras(txt):
    """[(palavra normalizada, posição no texto)]."""
    out = []
    for m in re.finditer(r'\S+', txt):
        for p in _n(m.group(0)):
            out.append((p, m.start()))
    return out


def ancoras(txt, janela=30):
    """Cadeia monótona [(pos, cap, v, pontos)] de versículos da LXX citados no texto, na ordem do livro."""
    P = palavras(txt)
    w = [p for p, _ in P]
    ig = {}
    for i in range(len(w) - 2):
        ig.setdefault((w[i], w[i + 1], w[i + 2]), []).append(i)
    cand = []
    for (c, v), pal in sorted(C.lxx().items()):
        q = [x.replace('χ', 'κ') for x in pal]
        gs = {tuple(q[k:k + 3]) for k in range(len(q) - 2)}
        hits = sorted((i, g) for g in gs for i in ig.get(g, ()))
        k = 0
        minimo = 1 if len(gs) <= 2 else 2 if len(gs) <= 8 else 3
        while k < len(hits):
            j, vistos = k, set()
            while j < len(hits) and hits[j][0] - hits[k][0] <= janela + len(q):
                vistos.add(hits[j][1]); j += 1
            if len(vistos) >= minimo:
                cand.append((hits[k][0], c * 100 + v, len(vistos) * len(vistos) / len(gs) + len(vistos)))
                k = j
            else:
                k += 1
    cand.sort()
    best, back = [], []
    for i, (pos, cv, s) in enumerate(cand):
        b, a = s, -1
        for j in range(i):
            if cand[j][1] <= cv and cand[j][0] < pos and best[j] + s > b:
                # saltos grandes para a frente custam: comentário corrido não pula capítulos
                b, a = best[j] + s, j
        best.append(b); back.append(a)
    i = max(range(len(cand)), key=best.__getitem__)
    cad = []
    while i >= 0:
        pos, cv, s = cand[i]
        cad.append((P[pos][1], cv // 100, cv % 100, round(s, 1)))
        i = back[i]
    return cad[::-1]


def cortar_por_ancoras(txt, cad, recuo=True, forcar=None):
    """{cap: texto}. Corte no 1.º versículo ancorado de cada capítulo (recuado ao começo da frase). forcar={cap: posição}."""
    ini = {}
    for pos, c, v, s in cad:
        ini.setdefault(c, pos)
    ini.update(forcar or {})
    caps = sorted(ini)
    cortes = []
    for n, c in enumerate(caps):
        p = ini[c]
        if n == 0:
            p = 0
        elif recuo and not (forcar and c in forcar):
            k = max(txt.rfind(x, max(0, p - 250), p) for x in ('. ', '.\n', '· ', '·\n', '; ', ';\n'))
            if k >= 0:
                p = k + 1
        cortes.append(p)
    cortes.append(len(txt))
    return {c: txt[cortes[n]:cortes[n + 1]].strip() for n, c in enumerate(caps)}


def conferir(por, n=170):
    for c, t in sorted(por.items()):
        a = ' '.join(t.split())
        print(f'--- {c} ({len(t)}) pont={dict(sorted(C.pontuar(t).items(), key=lambda x: -x[1])[:3])}\n  INI: {a[:n]}\n  FIM: {a[-n:]}')


def campos(autor, obra, passagem, edicao, fonte, cobre, lingua='grc', oriental='sim'):
    return {'Autor': autor, 'Obra': obra, 'Passagem': passagem, 'Edição': edicao, 'Fonte': fonte, 'Cobre': cobre,
            'Oriental': oriental, 'Língua': lingua}


def filtro_ocr():
    """Devolve grega(linha): a linha do OCR da PG é grega (palavras acentuadas e conhecidas), não latim mal lido."""
    import unicodedata
    # vocabulário grego limpo (LXX e outros comentários do cache), para reconhecer linha grega
    voc = {w for v in C.lxx().values() for w in _n(' '.join(v))}
    for f in ('cache/tobias/teodoreto-Explanatio-in-Canticum-canticorum.pdf.txt', 'cache/tobias/nissa-In-Canticum-canticorum.pdf.txt', 'cache/cantico/procopio-catena-cant.pdf.txt'):
        voc |= set(_n(C.ler(os.path.join(C.RAIZ, f))))
    voc = {w.replace('χ', 'κ') for w in voc}


    def diac(w):
        return any(unicodedata.combining(c) for c in unicodedata.normalize('NFD', w))


    def grega(l):
        ws = re.findall(r'[^\s\W\d_]{2,}', unicodedata.normalize('NFC', l))
        if len(ws) < 2:
            return False
        d = sum(diac(w) and re.match(r'[Ͱ-Ͽἀ-῿]+$', w) is not None for w in ws) / len(ws)
        ns = [_n(w) for w in ws]
        ok = [bool(x) and all(y in voc for y in x) for x in ns]
        longas = [o for o, x in zip(ok, ns) if sum(map(len, x)) >= 4]
        v = sum(ok) / len(ws)
        if not longas:
            return d >= 0.8 and v >= 0.7
        vl = sum(longas) / len(longas)
        return (vl >= 0.5 and v >= 0.45) or (d >= 0.7 and vl >= 0.25 and v >= 0.45)

    return grega
