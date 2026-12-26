"""Auxiliar dos scripts pv-gregos-* (Provérbios): baixa PDFs da PG do khazarzar (ou Wayback), extrai o texto e apaga o PDF.
Uso: importlib (nome com hífen):  G = importlib.util...; ver pv-gregos-origenes.py."""
import os, sys, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C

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


ORDEM_LXX = list(range(1, 25)) + [30] + list(range(25, 30)) + [31]  # ordem de leitura da LXX (Pr 30,1-14 vem logo depois de 24,22; 25-29 depois de 30)


def dp_lxx(blocos, primeiro=1, ordem=ORDEM_LXX):
    """Capítulo (hebraico, 1-31) de cada bloco, não decrescente NA ORDEM DE LEITURA DA LXX (1-24, 30, 25-29, 31), maximizando a soma dos pontos de C.pontuar."""
    S = []
    for b in blocos:
        p = C.pontuar(b)
        S.append([p.get(c, 0) for c in ordem])
    n, N, NEG = len(S), len(ordem), -10 ** 9
    dp = [[NEG] * N for _ in range(n)]
    bp = [[0] * N for _ in range(n)]
    for c in range(N):
        dp[0][c] = S[0][c] if ordem[c] >= primeiro else NEG
    for b in range(1, n):
        melhor, arg = NEG, 0
        for c in range(N):
            if dp[b - 1][c] > melhor:
                melhor, arg = dp[b - 1][c], c
            dp[b][c] = melhor + S[b][c]
            bp[b][c] = arg
    c = max(range(N), key=lambda x: dp[n - 1][x])
    cad = [0] * n
    for b in range(n - 1, -1, -1):
        cad[b] = c
        c = bp[b][c]
    return [ordem[x] for x in cad], S


def agrupar(blocos, caps):
    por = {}
    for b, c in zip(blocos, caps):
        por.setdefault(c, []).append(b)
    return por


def conferir_caps(por, rotulo):
    """Imprime os capítulos em que a pontuação da LXX do próprio trecho aponta outro capítulo (só aviso)."""
    ruim = []
    for c, bs in sorted(por.items()):
        p = C.pontuar(' '.join(bs))
        if p:
            m = max(p, key=p.get)
            if m != c and p.get(c, 0) * 2 < p[m]:
                ruim.append((c, m, p[m], p.get(c, 0)))
    print(f'  [{rotulo}] capítulos suspeitos (cap atribuído, cap da LXX, pontos, pontos do atribuído):', ruim)
    return ruim


def campos(autor, obra, passagem, edicao, fonte, cobre, lingua='grc', oriental='não'):
    return {'Autor': autor, 'Obra': obra, 'Passagem': passagem, 'Edição': edicao, 'Fonte': fonte, 'Cobre': cobre,
            'Oriental': oriental, 'Língua': lingua}


def gravar_por_cap(arquivo, titulo, por, mk_campos, nota=None, uso=None, juntar='\n\n'):
    """por: {cap: [texto,...]}; mk_campos(cap) -> campos. Grava jo/<ccc>/base/<arquivo>.md; devolve a lista de caps."""
    for cap, bs in sorted(por.items()):
        C.gravar(cap, arquivo, titulo, mk_campos(cap), juntar.join(bs), nota=nota, uso=uso)
    return sorted(por)


def por_marcas_cef(t, padrao=r'(?:ΚΕΦ|Κεφ)\.?\s*([^\s,.]*)'):
    """[(pos, cap, inferida)] das marcas «ΚΕΦ. Xʹ» (numeral grego), monótonas; marca ilegível ou que não avança é «inferida» (cap+1, a refinar em cortar_marcas)."""
    out, cur = [], 0
    for m in re.finditer(padrao, t):
        n = gr_num(m.group(1)) if m.group(1).strip('ʹ') else None
        if n is not None and cur < n <= 31:
            cur = n
            inf = False
        elif cur and (n is None or n <= cur):
            cur += 1
            inf = True
        else:
            continue
        out.append((m.start(), cur, inf))
    return out


def cortar_marcas(t, marcas):
    """{cap: [texto]}. O texto antes da 1.ª marca vai ao cap da 1.ª marca. Marca inferida: o cap é o da LXX (C.pontuar) entre o anterior e o seguinte."""
    segs = []
    for i, (pos, c, inf) in enumerate(marcas):
        a = 0 if i == 0 else pos
        b = marcas[i + 1][0] if i + 1 < len(marcas) else len(t)
        segs.append(['\n'.join(limpo(t[a:b])), c, inf])
    for i, sg in enumerate(segs):
        if not sg[2]:
            continue
        ant = segs[i - 1][1] if i else sg[1] - 1
        prox = next((x[1] for x in segs[i + 1:] if not x[2]), 32)
        p = C.pontuar(sg[0])
        cand = {c: v for c, v in p.items() if max(ant, 1) <= c < prox}
        if cand:
            sg[1] = max(cand, key=cand.get)
    por = {}
    for txt, c, _ in segs:
        por.setdefault(c, []).append(txt)
    return por
