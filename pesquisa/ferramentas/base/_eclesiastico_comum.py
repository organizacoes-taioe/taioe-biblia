"""Funções comuns dos scripts de pré-pesquisa do Eclesiástico (pesquisa/ferramentas/base/eo-*.py; cópia de _sabedoria_comum.py).

Não se roda sozinho; cada script de obra o importa:

    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import _eclesiastico_comum as C

- baixar(url, nome): baixa UMA vez para pesquisa/cache/eclesiastico/<nome> (fora do git; se o arquivo já estiver em outra pasta
  do cache, usa o de lá: Lápide, Dionísio, Glosa etc. estão nos mesmos volumes), pausa de 1 s entre requisições, novas
  tentativas; devolve o caminho. PDF grande: apagar depois de lido com apagar(nome).
- cc_texto(idno) / cc_linhas(idno): texto do Corpus Corporum (mlat.uzh.ch) pelo idno do texto.
- pdf_texto(nome): texto de um PDF do cache, por `pdftotext`; pdf_linhas(nome) tira o rodapé do khazarzar e normaliza ∆/µ.
- vulgata() / lema(texto): a Nova Vulgata do Eclesiástico («Liber Ecclesiasticus», vatican.va) e o (cap, v) citado no começo de um
  parágrafo, por sequências de 4 palavras (os comentadores citam a Vulgata antiga: baixar para n=3 se preciso);
  vulgata_antiga() / cap_vg(texto): a Vulgata antiga (latim velho, que Jerônimo não refez; thelatinlibrary.com, texto de
  Stuttgart), por capítulo, e o capítulo do trecho citado;
  lxx() / pontuar(texto): a LXX de Rahlfs (código `Sir`) e a pontuação por capítulo de um trecho grego.
  atribuir_dp(textos, kw=...): capítulo de cada trecho de uma sequência, por palavras-chave (KW_LAT vazio: passar o kw).
- gravar(cap, arquivo, titulo, campos, corpo, nota=None): grava eclesiastico/<ccc>/base/<arquivo>.md com o cabeçalho do
  COMO-PESQUISAR (seção «Pré-pesquisa»). ausente(cap, grupo, linha) / pista(...) + gravar_extras(grupo): os arquivos
  base/_ausentes-<grupo>.md e base/_pistas-<grupo>.md. finalizar(): apaga o que uma rodada anterior gravou e esta não.

Texto e numeração: o livro foi escrito em hebraico (restam cerca de dois terços), traduzido para o grego pelo neto do autor, e daí para o latim
velho da Vulgata, que Jerônimo não refez e que tem muitos versículos a mais. Os CAPÍTULOS coincidem na NV, na Vulgata antiga e na LXX deste módulo
(já na ordem latina: nos manuscritos gregos e em edições da LXX, Eclo 30,25–33,13a e 33,13b–36,16a estão trocados de lugar). Os VERSÍCULOS diferem muito:
a NV e a Vulgata contam os acréscimos latinos; a LXX é mais curta. Conferir sempre o versículo pelo conteúdo.
Rodar sempre com `python3 -I -X utf8`, e o que for pesado com
`systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 ...` (o notebook tem 6 GB de RAM).
"""
import html, os, re, subprocess, sys, time, unicodedata, urllib.request

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))  # .../pesquisa
CACHE = os.path.join(RAIZ, 'cache', 'eclesiastico')
_PRIMEIROS = ('sabedoria', 'cantico', 'eclesiastes', 'proverbios', 'jo', '2macabeus', '1macabeus', 'ester', 'judite', 'tobias', 'neemias', 'esdras', '2cronicas', '1cronicas', '2reis', '1reis', '2samuel', '1samuel', 'salmos', 'genesis', 'exodo')
_TODOS = sorted(x for x in (os.listdir(os.path.join(RAIZ, 'cache')) if os.path.isdir(os.path.join(RAIZ, 'cache')) else []) if x != 'eclesiastico' and os.path.isdir(os.path.join(RAIZ, 'cache', x)))
CACHES_OUTROS = [os.path.join(RAIZ, 'cache', x) for x in list(_PRIMEIROS) + [x for x in _TODOS if x not in _PRIMEIROS]]  # todas as pastas do cache
JOS = os.path.join(RAIZ, 'eclesiastico')  # nome antigo da variável, mantido
DATA = time.strftime('%Y-%m-%d')
CAPS = list(range(1, 52))
UA = 'Mozilla/5.0 (compatible; text-research)'
NUMERACAO = ('Eclo 1–51: os capítulos coincidem na Nova Vulgata, na Vulgata antiga e na LXX em ordem latina (nos manuscritos gregos, 30,25–33,13a e '
             '33,13b–36,16a estão trocados); a contagem dos versículos difere muito (acréscimos latinos). Conferir caso a caso, pelo conteúdo.')
_ultimo = [0.0]


def _pausa():
    d = time.time() - _ultimo[0]
    if d < 1.0:
        time.sleep(1.0 - d)
    _ultimo[0] = time.time()


def caminho(nome):
    return os.path.join(CACHE, nome)


def baixar(url, nome, minimo=200, tentativas=4, timeout=240):
    """Baixa url para CACHE/nome se ainda não existir. Devolve o caminho."""
    p = caminho(nome)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if os.path.exists(p) and os.path.getsize(p) >= minimo:
        return p
    for outro in CACHES_OUTROS:
        q = os.path.join(outro, nome)
        if os.path.exists(q) and os.path.getsize(q) >= minimo:
            return q
    ultimo = None
    for i in range(tentativas):
        _pausa()
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                dados = r.read()
            if len(dados) < minimo:
                raise RuntimeError(f'resposta curta ({len(dados)} bytes)')
            with open(p + '.parte', 'wb') as f:
                f.write(dados)
            os.replace(p + '.parte', p)
            return p
        except Exception as e:  # noqa
            ultimo = e
            time.sleep(3 * (i + 1))
    raise RuntimeError(f'falhou {url}: {ultimo}')


def apagar(nome):
    """Apaga do cache um download grande já lido (o .txt extraído fica)."""
    p = caminho(nome)
    if os.path.exists(p):
        os.remove(p)


def ler(p, enc='utf-8'):
    with open(p, encoding=enc, errors='replace') as f:
        return f.read()


# ---------------------------------------------------------------- Corpus Corporum
def cc_texto(idno):
    p = baixar(f'https://mlat.uzh.ch/php_modules/download.php?idno={idno}&type=file-txt', f'cc_{idno}.txt', minimo=500)
    return ler(p)


def cc_url(idno):
    m = re.search(r'permalink: (\S+)', cc_texto(idno))
    return m.group(1) if m else f'https://mlat.uzh.ch/browser?text={idno}'


def cc_corpo(txt):
    i = txt.find('######')
    if i >= 0:
        txt = txt[txt.find('\n', i) + 1:]
    return txt


def cc_limpo(txt):
    """Corpo do Corpus Corporum com as marcas de coluna da PL em [col. 0587A] numa linha própria."""
    txt = cc_corpo(txt)
    txt = re.sub(r'^-{5,}\[page (\w+)\]-{5,}\s*$', lambda m: f'[col. {m.group(1)}]', txt, flags=re.M)
    txt = re.sub(r'\n{3,}', '\n\n', txt)
    return txt.strip('\n')


def cc_linhas(idno):
    return cc_limpo(cc_texto(idno)).split('\n')


COL_RE = re.compile(r'^\[col\. (\w+)\]$')


def ultima_col(linhas, i):
    for j in range(i, -1, -1):
        m = COL_RE.match(linhas[j].strip())
        if m:
            return m.group(1)
    return None


def cortar(linhas, a, b):
    """Linhas a..b-1, com a marca de coluna em vigor no começo, sem brancos nas pontas."""
    seg = list(linhas[a:b])
    while seg and not seg[0].strip():
        seg.pop(0)
    while seg and not seg[-1].strip():
        seg.pop()
    if seg and not COL_RE.match(seg[0].strip()):
        c = ultima_col(linhas, a)
        if c:
            seg.insert(0, f'[col. {c}]')
    return '\n'.join(seg)


def edicao_pl(vol, texto, sigla='PL'):
    cs = [m.group(1) for m in re.finditer(r'^\[col\. (\w+)\]$', texto, flags=re.M)]
    if not cs:
        return f'{sigla} {vol}'
    nums = [int(re.match(r'\d+', c).group(0)) for c in cs]
    a, b = min(nums), max(nums)
    return f'{sigla} {vol}, {a}' + (f'–{b}' if b != a else '')


ROM = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100}


def romano(s):
    s = s.upper().replace('.', '').strip()
    n = 0
    for i, c in enumerate(s):
        v = ROM[c]
        n += -v if i + 1 < len(s) and ROM[s[i + 1]] > v else v
    return n


# ---------------------------------------------------------------- PDFs (khazarzar e archive.org) por pdftotext
RODAPE_KH = ('Ερευνητικό έργο', 'Χρηµατοδότηση', 'Χρηματοδότηση', 'Εργαστήριο ∆ιαχείρισης', 'Εργαστήριο Διαχείρισης',
             'Πανεπιστήµιο Αιγαίου', 'Πανεπιστήμιο Αιγαίου', 'Επιτρέπεται η ελεύθερη')
KHAZARZAR = 'https://khazarzar.skeptik.net/pgm/PG_Migne/'


def khazarzar_url(pasta, arquivo):
    import urllib.parse as up
    return KHAZARZAR + up.quote(pasta) + '/' + up.quote(arquivo)


def pdf_texto(nome, layout=False):
    """Texto do PDF CACHE/nome (pdftotext), guardado em CACHE/nome.txt."""
    p = caminho(nome)
    t = p + ('.layout' if layout else '') + '.txt'
    if not os.path.exists(t):
        args = ['pdftotext', '-enc', 'UTF-8'] + (['-layout'] if layout else []) + [p, t]
        subprocess.run(args, check=True)
    return ler(t)


def pdf_linhas(nome):
    out = []
    for l in pdf_texto(nome).split('\n'):
        s = l.replace('\xa0', ' ').replace('\f', '').strip()
        if not s or any(s.startswith(r) for r in RODAPE_KH) or re.fullmatch(r'\d{1,4}', s):
            continue
        s = s.replace('∆', 'Δ').replace('µ', 'μ')
        out.append(unicodedata.normalize('NFC', s))
    return out


def sem_acento(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c))


# ---------------------------------------------------------------- Nova Vulgata do Eclesiástico (lema de parágrafos latinos)
URL_NV = 'https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_vt_ecclesiasticus_lt.html'


def norm(s):
    s = s.lower().replace('j', 'i').replace('v', 'u').replace('æ', 'ae').replace('œ', 'oe')
    s = re.sub(r'\[col\. \w+\]', ' ', s)
    s = re.sub(r'\([^)]*\)', ' ', s)
    s = s.replace('ae', 'e').replace('oe', 'e')
    s = re.sub(r'[^a-z ]+', ' ', s)
    return s.split()


_VULG = {}


def vulgata():
    """{cap: {v: texto}} do Eclesiástico na Nova Vulgata."""
    if _VULG:
        return _VULG
    t = ler(baixar(URL_NV, 'nv-ecclesiasticus.html'))
    partes = re.split(r'<a name="(\d+)">', t)
    for k in range(1, len(partes), 2):
        cap, corpo = int(partes[k]), partes[k + 1]
        corpo = re.sub(r'^.*?</a>', '', corpo, count=1, flags=re.S)
        vs, atual = {}, None
        for linha in re.split(r'<br\s*/?>', corpo):
            linha = html.unescape(re.sub(r'<[^>]+>', ' ', linha)).replace('\xad', ' ').strip()
            if not linha:
                continue
            m = re.match(r'^(\d+)\s+(.*)$', linha)
            if m:
                atual = int(m.group(1))
                vs[atual] = m.group(2)
            elif atual:
                vs[atual] += ' ' + linha
        if vs:
            _VULG[cap] = vs
    return _VULG


_IDX = {}


def indice(n=4):
    if _IDX:
        return _IDX
    for cap, vs in vulgata().items():
        for v, txt in vs.items():
            w = norm(txt)
            for i in range(len(w) - n + 1):
                _IDX.setdefault(tuple(w[i:i + n]), set()).add((cap, v))
    return _IDX


def lema(texto, n=4, palavras=30, minimo=2):
    """(cap, v) do versículo citado no começo do texto, ou None."""
    w = norm(texto)[:palavras]
    idx, conta = indice(n), {}
    for i in range(len(w) - n + 1):
        for cv in idx.get(tuple(w[i:i + n]), ()):
            conta[cv] = conta.get(cv, 0) + 1
    if not conta:
        return None
    melhor = max(conta.items(), key=lambda x: (x[1], -x[0][0], -x[0][1]))
    return melhor[0] if melhor[1] >= minimo else None


# ---------------------------------------------------------------- Vulgata antiga do Eclesiástico (a que os comentadores latinos citam)
_VGA = {}


def vulgata_antiga():
    """{cap: texto} da Vulgata antiga do Eclesiástico (texto de Stuttgart, thelatinlibrary.com), sem números de versículo."""
    if _VGA:
        return _VGA
    t = ler(baixar('https://www.thelatinlibrary.com/bible/sirach.shtml', 'vg-ecclesiasticus.shtml', minimo=20000), enc='latin-1')
    partes = re.split(r'<A NAME="(\d+)">', t)
    for k in range(1, len(partes), 2):
        cap = int(partes[k])
        if cap > 51:  # o 52 é a oração de Salomão (apêndice das Vulgatas medievais)
            continue
        x = html.unescape(re.sub(r'<[^>]+>', ' ', partes[k + 1]))
        x = ' '.join(re.sub(r'\[?\b\d+\b\]?', ' ', x).split())
        if cap == 1:  # o prólogo do tradutor vem antes do versículo 1
            x = x[x.index('omnis sapientia a Deo'):]
        _VGA[cap] = x
    return _VGA


_IDXA = {}


def cap_vg(texto, n=3, palavras=40, minimo=2):
    """Capítulo NOSSO do trecho da Vulgata antiga citado no começo do texto (sequências de n palavras), ou None.
    Com palavras=None pontua o texto inteiro e devolve {cap: pontos} (para medir o capítulo dominante de um trecho)."""
    if not _IDXA.get(n):
        d = _IDXA.setdefault(n, {})
        for cap, t in vulgata_antiga().items():
            w = norm(t)
            for i in range(len(w) - n + 1):
                d.setdefault(tuple(w[i:i + n]), set()).add(cap)
    idx, w, conta, vistos = _IDXA[n], norm(texto), {}, set()
    if palavras:
        w = w[:palavras]
    for i in range(len(w) - n + 1):
        g = tuple(w[i:i + n])
        if g in vistos:
            continue
        vistos.add(g)
        caps = idx.get(g, ())
        if len(caps) <= 2:
            for c in caps:
                conta[c] = conta.get(c, 0) + 1
    if palavras is None:
        return conta
    if not conta:
        return None
    melhor = max(conta.items(), key=lambda x: (x[1], -x[0]))
    return melhor[0] if melhor[1] >= minimo else None


# ---------------------------------------------------------------- LXX do Eclesiástico (Rahlfs 1935)
def _norm_gr(s):
    return re.findall(r'[α-ω]+', sem_acento(s).lower().replace('ς', 'σ'))


_LXX = {}


def lxx(codigos=('Sir',), de=1, ate=51):
    """{(cap, v): [palavras sem acento]} do Eclesiástico (github.com/eliranwong/LXX-Rahlfs-1935)."""
    if _LXX:
        return _LXX
    pv = baixar('https://raw.githubusercontent.com/eliranwong/LXX-Rahlfs-1935/master/01_wordlist_unicode/alignment_with_OSSP/E-verse.csv',
                'lxx_E-verse.csv', minimo=1000)
    pt = baixar('https://raw.githubusercontent.com/eliranwong/LXX-Rahlfs-1935/master/01_wordlist_unicode/text_accented.csv',
                'lxx_text_accented.csv', minimo=100000)
    palavras = {}
    for l in ler(pt).split('\n'):
        p = l.split('\t')
        if len(p) == 3:
            palavras[int(p[0])] = p[2]
    marcas = []
    for l in ler(pv).split('\n'):
        p = l.split('\t')
        if len(p) == 3:
            m = re.match(r'「(\S+) (\d+):(\d+)', p[2])
            if m:
                marcas.append((int(p[0]), m.group(1), int(m.group(2)), int(m.group(3))))
    for k, (i, liv, c, v) in enumerate(marcas):
        if liv not in codigos or c < de or c > ate:
            continue
        c -= de - 1
        j = marcas[k + 1][0] if k + 1 < len(marcas) else i + 1
        t = _norm_gr(' '.join(palavras[x] for x in range(i, j) if x in palavras))
        _LXX[(c, v)] = (_LXX[(c, v)] + t) if (c, v) in _LXX else t
    return _LXX


_IDXG = {}


def pontuar(texto):
    """{cap: n.º de 4-gramas distintos do texto que estão na LXX do Eclesiástico nesse capítulo} (4-gramas de mais de 5 capítulos fora)."""
    if not _IDXG:
        for cod in ('Sir',):
            _LXX.clear()
            for (c, v), pal in lxx((cod,)).items():
                for k in range(len(pal) - 3):
                    _IDXG.setdefault(tuple(pal[k:k + 4]), set()).add(c)
        _LXX.clear()
    pal, vistos, pont = _norm_gr(texto), set(), {}
    for k in range(len(pal) - 3):
        g = tuple(pal[k:k + 4])
        if g in vistos:
            continue
        vistos.add(g)
        caps = _IDXG.get(g)
        if caps and len(caps) <= 5:
            for c in caps:
                pont[c] = pont.get(c, 0) + 1
    return pont


# ---------------------------------------------------------------- palavras-chave por capítulo (latim da Vulgata e dos Padres)
KW_LAT = {}  # Eclesiástico: cortar pelo lema; quem usar atribuir_dp passa o seu kw={cap: [palavras]}


def norm_lat(s, longo_s=False):
    s = sem_acento(s).lower().replace('v', 'u').replace('j', 'i')
    return s.replace('f', 's') if longo_s else s


def atribuir_dp(textos, longo_s=False, kw=None, primeiro=None):
    """Capítulo de cada texto de uma sequência: o capítulo nunca recua, e a soma dos pontos (ocorrências de
    palavras-chave, no máximo 4 por palavra) é a maior possível. `primeiro`: capítulo do primeiro texto."""
    kw = kw or KW_LAT
    if not kw:
        raise ValueError('atribuir_dp no Eclesiástico precisa de kw={cap: [palavras]}')
    N = max(kw)
    nk = {c: [norm_lat(k, longo_s) for k in ks] for c, ks in kw.items()}
    S = []
    for t in textos:
        nt = norm_lat(t, longo_s)
        S.append([sum(min(nt.count(k), 4) for k in nk.get(c, [])) for c in range(1, N + 1)])
    n, NEG = len(S), -10 ** 9
    dp = [[NEG] * N for _ in range(n)]
    bp = [[0] * N for _ in range(n)]
    for c in range(N):
        dp[0][c] = S[0][c] if (primeiro is None or c + 1 == primeiro) else NEG
    for b in range(1, n):
        melhor, arg = NEG, 0
        for c in range(N):
            if dp[b - 1][c] > melhor:
                melhor, arg = dp[b - 1][c], c
            dp[b][c] = melhor + S[b][c]
            bp[b][c] = arg
    c = max(range(N), key=lambda x: dp[n - 1][x])
    cadeia = [0] * n
    for b in range(n - 1, -1, -1):
        cadeia[b] = c
        c = bp[b][c]
    return [x + 1 for x in cadeia]


# ---------------------------------------------------------------- gravação
ORDEM = ['Autor', 'Obra', 'Passagem', 'Edição', 'Fonte', 'Cobre', 'Oriental', 'Língua', 'Baixado']


def pasta_base(cap):
    p = os.path.join(JOS, f'{cap:03d}', 'base')
    os.makedirs(p, exist_ok=True)
    return p


_ESCRITOS = {}


def gravar(cap, arquivo, titulo, campos, corpo, nota=None, uso=None):
    """campos: Autor, Obra, Passagem, Edição, Fonte, Cobre, Oriental, Língua (Baixado é posto aqui).
    uso='só pista (fora da comunhão com Roma; não vai ao site)' para os siríacos proibidos."""
    campos = dict(campos)
    if not campos.get('Baixado'):
        campos['Baixado'] = f"{DATA}, por pesquisa/ferramentas/base/{os.path.basename(sys.argv[0])}"
    linhas = [f'# {titulo}'] + [f'- {k}: {campos[k]}' for k in ORDEM]
    if uso:
        linhas.append(f'- Uso: {uso}')
    txt = '\n'.join(linhas) + '\n\n'
    if nota:
        txt += '> ' + nota.replace('\n', '\n> ') + '\n\n'
    txt += corpo.strip('\n') + '\n'
    nome = arquivo if arquivo.endswith('.md') else arquivo + '.md'
    p = os.path.join(pasta_base(cap), nome)
    with open(p, 'w', encoding='utf-8', newline='\n') as f:
        f.write(txt)
    _ESCRITOS.setdefault(nome, set()).add(cap)
    return p


def finalizar():
    for nome, caps in _ESCRITOS.items():
        for cap in CAPS:
            p = os.path.join(JOS, f'{cap:03d}', 'base', nome)
            if cap not in caps and os.path.exists(p):
                os.remove(p)
                print(f'  (apagado o arquivo obsoleto {cap:03d}/base/{nome})')


_extras = {}


def ausente(cap, grupo, linha):
    _extras.setdefault(('ausentes', cap, grupo), []).append(linha)


def pista(cap, grupo, linha):
    _extras.setdefault(('pistas', cap, grupo), []).append(linha)


def gravar_extras(grupo):
    """Grava base/_ausentes-<grupo>.md e base/_pistas-<grupo>.md de todos os capítulos (sobrescreve)."""
    for tipo, tit in (('ausentes', 'Ausentes'), ('pistas', 'Pistas')):
        for cap in CAPS:
            linhas = _extras.get((tipo, cap, grupo), [])
            p = os.path.join(pasta_base(cap), f'_{tipo}-{grupo}.md')
            if linhas:
                with open(p, 'w', encoding='utf-8', newline='\n') as f:
                    f.write(f'# {tit} ({grupo})\n\n' + '\n'.join(f'- {l}' for l in linhas) + '\n')
            elif os.path.exists(p):
                os.remove(p)
