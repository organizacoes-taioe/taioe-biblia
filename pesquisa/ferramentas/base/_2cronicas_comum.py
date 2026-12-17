"""Funções comuns dos scripts de pré-pesquisa de II Crônicas (pesquisa/ferramentas/base/2cr-*.py).

Não se roda sozinho; cada script de obra o importa:

    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import _2cronicas_comum as C

- baixar(url, nome): baixa UMA vez para pesquisa/cache/2cronicas/<nome> (fora do git; se o arquivo já estiver em
  pesquisa/cache/1cronicas/, 2reis/, 1reis/, 2samuel/ ou 1samuel/, usa o de lá: Rábano, Glosa, Lápide etc. cobrem Reis e Paralipômenos), pausa de
  1 s entre requisições, novas tentativas; devolve o caminho. PDF grande: apagar depois de lido com apagar(nome) (o texto fica).
- cc_texto(idno) / cc_linhas(idno): texto do Corpus Corporum (mlat.uzh.ch) pelo idno do texto.
- pdf_texto(nome): texto de um PDF do cache, por `pdftotext -layout` (no Ubuntu não há PyMuPDF), guardado em
  <nome>.txt para não extrair de novo; pdf_linhas(nome) tira o rodapé do khazarzar e normaliza ∆/µ.
- vulgata() / lema(texto): a Nova Vulgata de II Crônicas (vatican.va) e o (cap, v) citado no começo de um parágrafo,
  por sequências de 4 palavras; lxx() / pontuar(texto): a LXX de Rahlfs (2 Paralipômenos, código `2Chr`) e a pontuação por capítulo de
  um trecho grego. atribuir_dp(textos): capítulo de cada trecho de uma sequência, por palavras-chave (KW_LAT, 36 capítulos).
- gravar(cap, arquivo, titulo, campos, corpo, nota=None): grava 2cronicas/<ccc>/base/<arquivo>.md com o cabeçalho do
  COMO-PESQUISAR (seção «Pré-pesquisa»). ausente(cap, grupo, linha) / pista(...) + gravar_extras(grupo): os arquivos
  base/_ausentes-<grupo>.md e base/_pistas-<grupo>.md. finalizar(): apaga o que uma rodada anterior gravou e esta não.

Numeração: a da Nova Vulgata. A Vulgata e a Clementina chamam o livro «II Paralipomenon» e a LXX «Παραλειπομένων Β»:
os Padres e Migne citam «II Par. N» / «2 Paral. N». Desvios conhecidos: hebr. 1,18 = Vg/LXX 2,1 e hebr. 2,1-17 = Vg 2,2-18; hebr. 13,23 = Vg 14,1 e hebr. 14,1-14 = Vg 14,2-15;
conferir caso a caso. Muito do livro é paralelo de 1-2 Rs (e 2 Cr 36 de Jr/Esd): a base de lá já existe. Rodar sempre com `python3 -I -X utf8`, e o que for pesado com
`systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 ...` (o notebook tem 6 GB de RAM).
"""
import html, os, re, subprocess, sys, time, unicodedata, urllib.request

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))  # .../pesquisa
CACHE = os.path.join(RAIZ, 'cache', '2cronicas')
CACHES_OUTROS = [os.path.join(RAIZ, 'cache', x) for x in ('1cronicas', '2reis', '1reis', '2samuel', '1samuel')]
JOS = os.path.join(RAIZ, '2cronicas')  # nome antigo da variável, mantido
DATA = time.strftime('%Y-%m-%d')
CAPS = list(range(1, 37))
UA = 'Mozilla/5.0 (pesquisa-biblia-taioe; contato: taioe.com.br)'
NUMERACAO = ('2 Cr 1–36: Nova Vulgata = hebraico; Vulgata e Clementina = «II Paralipomenon», LXX = 2 Paralipômenos (Παραλειπομένων Β). '
             'Desvios: hebr. 1,18 = Vg/LXX 2,1 (hebr. 2,1-17 = Vg 2,2-18); hebr. 13,23 = Vg/LXX 14,1 (hebr. 14,1-14 = Vg 14,2-15). '
             'A Oração de Manassés (Vg, apêndice; LXX, Odes) não está na NV. Gregos e siríacos citam a LXX; latinos, a Vulgata. Conferir caso a caso.')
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


# ---------------------------------------------------------------- Nova Vulgata de II Crônicas (lema de parágrafos latinos)
URL_NV = 'https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_vt_ii-paralipomenon_lt.html'


def norm(s):
    s = s.lower().replace('j', 'i').replace('v', 'u').replace('æ', 'ae').replace('œ', 'oe')
    s = re.sub(r'\[col\. \w+\]', ' ', s)
    s = re.sub(r'\([^)]*\)', ' ', s)
    s = s.replace('ae', 'e').replace('oe', 'e')
    s = re.sub(r'[^a-z ]+', ' ', s)
    return s.split()


_VULG = {}


def vulgata():
    """{cap: {v: texto}} de II Crônicas na Nova Vulgata."""
    if _VULG:
        return _VULG
    t = ler(baixar(URL_NV, 'nv-2par.html'))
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


# ---------------------------------------------------------------- LXX de 2 Paralipômenos (Rahlfs 1935)
def _norm_gr(s):
    return re.findall(r'[α-ω]+', sem_acento(s).lower().replace('ς', 'σ'))


_LXX = {}


def lxx(codigos=('2Chr',)):
    """{(cap da NV, v da LXX): [palavras sem acento]} de 2 Paralipômenos (github.com/eliranwong/LXX-Rahlfs-1935)."""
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
        _LXX[(c, v)] = (_LXX[(c, v)] + t) if (c, v) in _LXX else t
    return _LXX


_IDXG = {}


def pontuar(texto):
    """{cap: n.º de 4-gramas distintos do texto que estão na LXX de 2 Paralipômenos nesse capítulo} (4-gramas de mais de 5 capítulos fora)."""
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
    1: ['gabaon', 'tabernaculum foederis', 'da mihi sapientiam', 'sapientiam et scientiam', 'altare aeneum', 'currus', 'equi de aegypto', 'mille hostias'],
    2: ['hiram', 'aedificare domum nomini', 'caelum et caeli caelorum', 'ligna cedrina', 'artificem', 'proselytos', 'latomorum', 'libano'],
    3: ['monte moria', 'area ornan', 'cherubim', 'uelum', 'columnas', 'iachin', 'booz', 'sancta sanctorum', 'auro mundissimo'],
    4: ['altare aereum', 'mare fusile', 'duodecim boues', 'luteres', 'candelabra', 'mensas', 'phialas', 'huram'],
    5: ['intulerunt arcam', 'duas tabulas', 'nubes', 'impleuit domum', 'tubis', 'quoniam bonus', 'uectes', 'non poterant sacerdotes stare'],
    6: ['oratio', 'caelum et caeli caelorum te non capiunt', 'exaudi de caelo', 'propitiare', 'peccauerint tibi', 'surge domine deus in requiem', 'christi tui', 'basim aeneam'],
    7: ['ignis descendit de caelo', 'si clausero caelum', 'humiliatus', 'conuersus fuerit populus meus', 'elegi et sanctificaui', 'dedicatione', 'septem diebus', 'in prouerbium'],
    8: ['thadmor', 'filia pharaonis', 'ophir', 'tributarios', 'per singulos dies', 'ciuitates', 'bethoron', 'asiongaber'],
    9: ['regina saba', 'aenigmatibus', 'beati uiri tui', 'thronum de ebore', 'sescentorum sexaginta sex', 'tharsis', 'pauos', 'simias'],
    10: ['roboam', 'sichem', 'iugum', 'scorpionibus', 'minimus digitus', 'hieroboam', 'quae nobis pars in dauid', 'aduram'],
    11: ['semeia', 'nolite ascendere', 'ciuitates muratas', 'sacerdotes et leuitae', 'maacha', 'daemonum', 'uitulorum', 'mahalath'],
    12: ['sesac', 'dereliquit legem', 'humiliati sunt', 'scuta aurea', 'aerea', 'sciant distantiam', 'lubim', 'troglodytae'],
    13: ['abia', 'pactum salis', 'uitulos aureos', 'insidias', 'clamauerunt ad dominum', 'clangebant', 'nolite pugnare contra dominum', 'semeron'],
    14: ['asa', 'excelsa', 'lucos', 'zara', 'aethiops', 'distantia', 'maresa', 'gerara'],
    15: ['azarias filius oded', 'dominus uobiscum quia fuistis cum eo', 'si quaesieritis', 'absque deo uero', 'iurauerunt', 'maacham', 'simulacrum', 'priapi'],
    16: ['baasa', 'benadad', 'hanani', 'oculi domini contemplantur', 'medicos', 'dolore pedum', 'rama', 'aromatibus'],
    17: ['iosaphat', 'docebant', 'librum legis', 'audaciam', 'formido domini', 'excelsa', 'tributa'],
    18: ['michaeas', 'achab', 'ramoth galaad', 'spiritus mendax', 'oues absque pastore', 'sedecias', 'maxillam', 'quadringentos'],
    19: ['iehu', 'impio praebes auxilium', 'iudices', 'non est apud dominum', 'personarum acceptio', 'amarias', 'zabadias'],
    20: ['iahaziel', 'non est uestra pugna', 'cum ignoremus quid agere', 'oculos nostros', 'uallis benedictionis', 'cantores', 'moab', 'ammon', 'seir', 'asiongaber'],
    21: ['ioram', 'elia', 'litterae', 'uentris', 'libna', 'arabes', 'lucernam', 'edom recessit'],
    22: ['ochozias', 'athalia', 'iosabeth', 'ioas', 'iehu', 'semen regium', 'nemrod'],
    23: ['ioiada', 'athalia', 'testimonium', 'uiuat rex', 'mathan', 'baal', 'scuta', 'centuriones'],
    24: ['ioas', 'gazophylacium', 'arcam', 'zacharias', 'lapidauerunt', 'uideat dominus et requirat', 'centum triginta', 'collectam'],
    25: ['amasias', 'centum talentis', 'homo dei', 'deos filiorum seir', 'carduus', 'cedro', 'ualle salinarum', 'ioas rex israel'],
    26: ['ozias', 'zachariae', 'machinas', 'turibulum', 'lepra', 'adoleret incensum', 'domo separata', 'agriculturae'],
    27: ['ioatham', 'portam domus domini', 'filios ammon', 'direxerat uias suas', 'ophel', 'sedecim annorum'],
    28: ['achaz', 'oded', 'samariam', 'captiuos', 'thelgathphalnasar', 'diis damasci', 'clausit ianuas', 'idumaei'],
    29: ['ezechias', 'aperuit ualuas', 'sanctificamini', 'mundauerunt', 'hircos pro peccato', 'canticum', 'holocausta', 'cymbalis'],
    30: ['phase', 'cursores', 'nolite indurare', 'mense secundo', 'dominus bonus propitiabitur', 'aser', 'irridentes', 'subsannantes'],
    31: ['confregerunt statuas', 'primitias', 'decimas', 'aceruos', 'core', 'cubicula', 'per ordinem'],
    32: ['sennacherib', 'brachium carneum', 'angelum', 'fontes', 'aegrotauit', 'signum', 'babylonis', 'eleuatum est cor', 'gion'],
    33: ['manasses', 'catenis', 'babylonem', 'egit paenitentiam', 'oratio eius', 'amon', 'hortum', 'pythones'],
    34: ['iosias', 'helcias', 'librum legis', 'olda', 'prophetissa', 'sciderunt', 'saphan', 'pactum'],
    35: ['phase', 'iosias', 'nechao', 'mageddo', 'charchamis', 'hieremias', 'lamentationes', 'cantores et cantatrices'],
    36: ['ioachaz', 'ioachim', 'iechonias', 'sedecias', 'nabuchodonosor', 'mittebat', 'sabbata', 'septuaginta annos', 'cyrus', 'hieremiae'],
}


def norm_lat(s, longo_s=False):
    s = sem_acento(s).lower().replace('v', 'u').replace('j', 'i')
    return s.replace('f', 's') if longo_s else s


def atribuir_dp(textos, longo_s=False, kw=None, primeiro=None):
    """Capítulo (1..36) de cada texto de uma sequência: o capítulo nunca recua, e a soma dos pontos (ocorrências de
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
