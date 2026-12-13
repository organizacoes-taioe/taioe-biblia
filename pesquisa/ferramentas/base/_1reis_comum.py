"""Funções comuns dos scripts de pré-pesquisa de I Reis (pesquisa/ferramentas/base/2sm-*.py).

Não se roda sozinho; cada script de obra o importa:

    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import _1reis_comum as C

- baixar(url, nome): baixa UMA vez para pesquisa/cache/1reis/<nome> (fora do git; se o arquivo já estiver em
  pesquisa/cache/2samuel/ ou 1samuel/, usa o de lá: Rábano, Glosa, Lápide etc. cobrem os quatro livros dos Reis), pausa de 1 s entre requisições,
  novas tentativas; devolve o caminho. PDF grande: apagar depois de lido com apagar(nome) (o texto extraído fica).
- cc_texto(idno) / cc_linhas(idno): texto do Corpus Corporum (mlat.uzh.ch) pelo idno do texto.
- pdf_texto(nome): texto de um PDF do cache, por `pdftotext -layout` (no Ubuntu não há PyMuPDF), guardado em
  <nome>.txt para não extrair de novo; pdf_linhas(nome) tira o rodapé do khazarzar e normaliza ∆/µ.
- vulgata() / lema(texto): a Nova Vulgata de I Reis (vatican.va) e o (cap, v) citado no começo de um parágrafo,
  por sequências de 4 palavras; lxx() / pontuar(texto): a LXX de Rahlfs (3 Reinos, código `1/3Kgs`) e a pontuação por capítulo de um
  trecho grego. atribuir_dp(textos): capítulo de cada trecho de uma sequência, por palavras-chave (KW_LAT, 22 capítulos).
- gravar(cap, arquivo, titulo, campos, corpo, nota=None): grava 1reis/<ccc>/base/<arquivo>.md com o cabeçalho do
  COMO-PESQUISAR (seção «Pré-pesquisa»). ausente(cap, grupo, linha) / pista(...) + gravar_extras(grupo): os arquivos
  base/_ausentes-<grupo>.md e base/_pistas-<grupo>.md. finalizar(): apaga o que uma rodada anterior gravou e esta não.

Numeração: a da Nova Vulgata (= hebraico). A Vulgata de Jerônimo e a Clementina chamam o livro «III Regum» (3 Reis) e a LXX
«Βασιλειῶν Γ» (3 Reinos): os Padres e Migne citam «III Reg. N» / «3 Reg. N». Desvios: hebr. 5,1-14 = Vg 4,21-34; hebr.
22,43b-53 = Vg 22,44-54; a LXX troca os caps. 20 e 21 e tem acréscimos; conferir caso a caso. Rodar sempre com `python3 -I -X utf8`,
e o que for pesado com `systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 ...` (o notebook tem 6 GB de RAM).
"""
import html, os, re, subprocess, sys, time, unicodedata, urllib.request

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))  # .../pesquisa
CACHE = os.path.join(RAIZ, 'cache', '1reis')
CACHES_OUTROS = [os.path.join(RAIZ, 'cache', x) for x in ('2samuel', '1samuel')]
JOS = os.path.join(RAIZ, '1reis')  # nome antigo da variável, mantido
DATA = time.strftime('%Y-%m-%d')
CAPS = list(range(1, 23))
UA = 'Mozilla/5.0 (pesquisa-biblia-taioe; contato: taioe.com.br)'
NUMERACAO = ('1 Rs 1–22: Nova Vulgata = hebraico; Vulgata e Clementina = «III Regum» (3 Reis), LXX = 3 Reinos (Βασιλειῶν Γ). '
             'Desvios: hebr. 5,1-14 = Vg 4,21-34 (5,15 = Vg 5,1); hebr. 22,43b-53 = Vg 22,44-54; na LXX os caps. 20 e 21 trocam de '
             'lugar e há acréscimos (2,35a-o; 2,46a-l; 12,24a-z). Gregos e siríacos citam a LXX; latinos, a Vulgata. Conferir caso a caso.')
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


# ---------------------------------------------------------------- Nova Vulgata de I Reis (lema de parágrafos latinos)
URL_NV = 'https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_vt_i-regum_lt.html'


def norm(s):
    s = s.lower().replace('j', 'i').replace('v', 'u').replace('æ', 'ae').replace('œ', 'oe')
    s = re.sub(r'\[col\. \w+\]', ' ', s)
    s = re.sub(r'\([^)]*\)', ' ', s)
    s = s.replace('ae', 'e').replace('oe', 'e')
    s = re.sub(r'[^a-z ]+', ' ', s)
    return s.split()


_VULG = {}


def vulgata():
    """{cap: {v: texto}} de I Reis na Nova Vulgata."""
    if _VULG:
        return _VULG
    t = ler(baixar(URL_NV, 'nv-1reg.html'))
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


# ---------------------------------------------------------------- LXX de 3 Reinos (Rahlfs 1935)
def _norm_gr(s):
    return re.findall(r'[α-ω]+', sem_acento(s).lower().replace('ς', 'σ'))


_LXX = {}


def lxx(codigos=('1/3Kgs',)):
    """{(cap da NV, v da LXX): [palavras sem acento]} de 3 Reinos (github.com/eliranwong/LXX-Rahlfs-1935)."""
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
        if liv not in codigos:
            continue
        j = marcas[k + 1][0] if k + 1 < len(marcas) else i + 1
        t = _norm_gr(' '.join(palavras[x] for x in range(i, j) if x in palavras))
        c = {20: 21, 21: 20}.get(c, c)  # a LXX troca os caps. 20 e 21: aqui volta ao capítulo hebraico (NV)
        _LXX[(c, v)] = (_LXX[(c, v)] + t) if (c, v) in _LXX else t
    return _LXX


_IDXG = {}


def pontuar(texto):
    """{cap: n.º de 4-gramas distintos do texto que estão na LXX de 3 Reinos nesse capítulo} (4-gramas de mais de 5 capítulos fora)."""
    if not _IDXG:
        for (c, v), pal in lxx().items():
            for k in range(len(pal) - 3):
                _IDXG.setdefault(tuple(pal[k:k + 4]), set()).add(c)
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
KW_LAT = {
    1: ['abisag', 'sunamitis', 'adonias', 'adonia', 'calefaciebat', 'nathan', 'bethsabee', 'sadoc', 'banaias', 'gihon', 'mulam', 'uiuat rex salomon', 'cornua altaris', 'iuxta fontem rogel'],
    2: ['confortare et esto uir', 'semei', 'canitiem', 'abisag', 'adonias', 'abiathar', 'anathoth', 'ioab', 'cornu altaris', 'berzellai', 'cedron', 'achis', 'mater regis', 'thronum ad dexteram'],
    3: ['filiam pharaonis', 'gabaon', 'mille hostias', 'postula quod uis', 'cor docile', 'puer paruulus', 'duae mulieres meretrices', 'diuidite infantem', 'mater eius', 'commota sunt uiscera', 'sapientiam dei'],
    4: ['principes', 'praefectos', 'sicut arena', 'sub uite sua et sub ficu', 'tria milia parabolas', 'quinque milia', 'carmina', 'hyssopo', 'cedro quae est in libano', 'aedificauit', 'equorum'],
    5: ['hiram', 'cedros', 'libano', 'ligna abiegna', 'rates', 'tributum', 'lapides grandes', 'latomi', 'giblii', 'triginta milia', 'sapientiam salomoni'],
    6: ['quadringentesimo octogesimo', 'mense ziu', 'malleus et securis', 'oraculum', 'cherubim', 'sanctum sanctorum', 'laquearia', 'auro purissimo', 'olea', 'septem annis', 'mense bul'],
    7: ['domum saltus libani', 'porticum', 'iachin', 'booz', 'mare fusile', 'duodecim boues', 'luteres', 'hiram de tyro', 'malogranata', 'lilii', 'bases', 'thronum'],
    8: ['arcam foederis', 'duae tabulae lapideae', 'nubes impleuit', 'gloria domini', 'caelum et caeli caelorum', 'non te capiunt', 'exaudi', 'orauit', 'extendit manus', 'alienigena', 'dedicauerunt', 'scenopegia', 'oratione'],
    9: ['apparuit dominus secundo', 'sibilabit', 'in parabolam', 'chabul', 'gazer', 'mello', 'tributarios', 'classem', 'ophir', 'asiongaber', 'sibilabunt'],
    10: ['regina saba', 'aenigmatibus', 'non erat ultra in ea spiritus', 'beati serui', 'aromata', 'ligna thyina', 'sexcentorum sexaginta sex', 'thronum de ebore', 'sex gradus', 'leunculi', 'tharsis', 'simias', 'pauos'],
    11: ['mulieres alienigenas', 'septingentae', 'concubinae trecentae', 'astharthen', 'moloch', 'chamos', 'auerterunt cor', 'adad', 'razon', 'ieroboam', 'ahias silonites', 'pallio nouo', 'duodecim partes', 'sisac'],
    12: ['roboam', 'sichem', 'iugum grauissimum', 'minimus digitus', 'scorpionibus', 'senum', 'iuuenum', 'ieroboam', 'uitulos aureos', 'bethel', 'dan', 'ecce dii tui israel', 'adoram', 'semeias'],
    13: ['uir dei de iuda', 'iosias nomine', 'altare scissum', 'aruit manus', 'ne comedas panem', 'propheta senex', 'leo', 'asinus', 'cadauer', 'mendax', 'frater mi'],
    14: ['abia filius', 'ahias', 'caligauerunt oculi', 'uxor ieroboam', 'transfigura', 'mingentem ad parietem', 'stercora', 'roboam', 'naama ammanitis', 'sesac', 'clypeos aureos', 'aereos', 'effeminati'],
    15: ['abiam', 'asa', 'maacha', 'simulacrum priapi', 'baasa', 'rama', 'benadad', 'nadab', 'lucernam', 'excelsa autem non abstulit', 'doluit pedes', 'gabaa'],
    16: ['iehu filium hanani', 'ela', 'zambri', 'amri', 'thersa', 'samariam', 'semer', 'achab', 'iezabel', 'ethbaal', 'baal', 'lucum', 'hiel', 'iericho', 'abiram', 'segub'],
    17: ['elias thesbites', 'ros et pluuia', 'torrente carith', 'corui', 'sarephta', 'uidua', 'hydria farinae', 'lecythus olei', 'pugillum', 'puer', 'insufflauit', 'expandit se', 'tres uices'],
    18: ['abdias', 'centum prophetas', 'in speluncis', 'tu es qui conturbas israel', 'carmeli', 'quadringenti quinquaginta', 'usquequo claudicatis', 'clamate uoce maiori', 'forsitan dormit', 'ignis domini', 'duodecim lapides', 'nubecula', 'uestigium hominis', 'accinctis lumbis'],
    19: ['bersabee', 'iuniperum', 'subcinericium', 'uas aquae', 'ambulauit in fortitudine cibi', 'quadraginta diebus', 'horeb', 'quid hic agis', 'spiritus grandis', 'commotio', 'sibilus aurae tenuis', 'septem milia', 'non curuauerunt', 'eliseum', 'pallium', 'duodecim iuga'],
    20: ['benadad', 'triginta duo reges', 'non glorietur accinctus', 'deus montium', 'aphec', 'funes in capitibus', 'frater meus benadad', 'fodere', 'percute me', 'leo', 'anima tua erit pro anima'],
    21: ['naboth', 'iezrahelites', 'uineam', 'hortum olerum', 'hereditatem patrum', 'iezabel', 'litteras', 'filios belial', 'benedixit deum et regem', 'lapidauerunt', 'occidisti insuper et possedisti', 'canes', 'sanguinem tuum', 'humiliatus est', 'cilicio'],
    22: ['michaeas', 'iemla', 'iosaphat', 'ramoth galaad', 'sedecias', 'cornua ferrea', 'spiritus mendax', 'exercitum caeli', 'sicut oues non habentes pastorem', 'ad dexteris et sinistris', 'aquam tribulationis', 'casu', 'inter pulmonem', 'canes', 'ochozias'],
}


def norm_lat(s, longo_s=False):
    s = sem_acento(s).lower().replace('v', 'u').replace('j', 'i')
    return s.replace('f', 's') if longo_s else s


def atribuir_dp(textos, longo_s=False, kw=None, primeiro=None):
    """Capítulo (1..22) de cada texto de uma sequência: o capítulo nunca recua, e a soma dos pontos (ocorrências de
    palavras-chave, no máximo 4 por palavra) é a maior possível. `primeiro`: capítulo do primeiro texto."""
    kw = kw or KW_LAT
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
