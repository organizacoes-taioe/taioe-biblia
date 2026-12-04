"""Funções comuns dos scripts de pré-pesquisa do Êxodo (pesquisa/ferramentas/base/ex-*.py).

Não se roda sozinho; cada script de obra o importa:

    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import _exodo_comum as C

- baixar(url, nome): baixa UMA vez para pesquisa/cache/exodo/<nome> (fora do git), pausa de 1 s entre requisições,
  novas tentativas; devolve o caminho. PDF grande: apagar depois de lido com apagar(nome) (o texto extraído fica).
- cc_texto(idno) / cc_linhas(idno): texto do Corpus Corporum (mlat.uzh.ch) pelo idno do texto.
- pdf_texto(nome): texto de um PDF do cache, por `pdftotext -layout` (no Ubuntu não há PyMuPDF), guardado em
  <nome>.txt para não extrair de novo; pdf_linhas(nome) tira o rodapé do khazarzar e normaliza ∆/µ.
- vulgata() / lema(texto): a Nova Vulgata do Êxodo (vatican.va) e o (cap, v) citado no começo de um parágrafo,
  por sequências de 4 palavras; lxx() / pontuar(texto): a LXX de Rahlfs (Êxodo) e a pontuação por capítulo de um
  trecho grego. atribuir_dp(textos): capítulo de cada trecho de uma sequência, por palavras-chave (KW_LAT).
- gravar(cap, arquivo, titulo, campos, corpo, nota=None): grava exodo/<ccc>/base/<arquivo>.md com o cabeçalho do
  COMO-PESQUISAR (seção «Pré-pesquisa»). ausente(cap, grupo, linha) / pista(...) + gravar_extras(grupo): os arquivos
  base/_ausentes-<grupo>.md e base/_pistas-<grupo>.md. finalizar(): apaga o que uma rodada anterior gravou e esta não.

Numeração: a da Nova Vulgata (= hebraico); a Vulgata de Jerônimo e a LXX diferem em Êx 7–8 e 21–22, e a LXX
reordena Êx 35–40 (ver NUMERACAO). Rodar sempre com `python3 -I -X utf8`, e o que for pesado com
`systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 ...` (o notebook tem 6 GB de RAM).
"""
import html, os, re, subprocess, sys, time, unicodedata, urllib.request

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))  # .../pesquisa
CACHE = os.path.join(RAIZ, 'cache', 'exodo')
JOS = os.path.join(RAIZ, 'exodo')  # nome antigo da variável, mantido
DATA = time.strftime('%Y-%m-%d')
CAPS = list(range(1, 41))
UA = 'Mozilla/5.0 (pesquisa-biblia-taioe; contato: taioe.com.br)'
NUMERACAO = ('Êx 1–40: Nova Vulgata = hebraico. A Vulgata de Jerônimo e a Clementina numeram 7,26-29 como 8,1-4 e 8,1-28 como '
             '8,5-32; 21,37 como 22,1 e 22,1-30 como 22,2-31. A LXX tem os mesmos desvios e põe Êx 35–40 noutra ordem (36,8-38,20 '
             'reordenados, 38,21-31 como 37,19-21 e 39,1-10). Orígenes (Rufino) cita a LXX/Vetus Latina.')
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


# ---------------------------------------------------------------- Nova Vulgata do Êxodo (lema de parágrafos latinos)
URL_NV = 'https://www.vatican.va/archive/bible/nova_vulgata/documents/nova-vulgata_vt_exodus_lt.html'


def norm(s):
    s = s.lower().replace('j', 'i').replace('v', 'u').replace('æ', 'ae').replace('œ', 'oe')
    s = re.sub(r'\[col\. \w+\]', ' ', s)
    s = re.sub(r'\([^)]*\)', ' ', s)
    s = s.replace('ae', 'e').replace('oe', 'e')
    s = re.sub(r'[^a-z ]+', ' ', s)
    return s.split()


_VULG = {}


def vulgata():
    """{cap: {v: texto}} do Êxodo na Nova Vulgata."""
    if _VULG:
        return _VULG
    t = ler(baixar(URL_NV, 'nv-exodus.html'))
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


# ---------------------------------------------------------------- LXX do Êxodo (Rahlfs 1935)
def _norm_gr(s):
    return re.findall(r'[α-ω]+', sem_acento(s).lower().replace('ς', 'σ'))


_LXX = {}


def lxx(codigos=('Exod',)):
    """{(cap, v): [palavras sem acento]} do Êxodo (github.com/eliranwong/LXX-Rahlfs-1935)."""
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
            m = re.match(r'「(\w+) (\d+):(\d+)', p[2])
            if m:
                marcas.append((int(p[0]), m.group(1), int(m.group(2)), int(m.group(3))))
    for k, (i, liv, c, v) in enumerate(marcas):
        if liv not in codigos:
            continue
        j = marcas[k + 1][0] if k + 1 < len(marcas) else i + 1
        _LXX[(c, v)] = _norm_gr(' '.join(palavras[x] for x in range(i, j) if x in palavras))
    return _LXX


_IDXG = {}


def pontuar(texto):
    """{cap: n.º de 4-gramas distintos do texto que estão na LXX do Êxodo nesse capítulo} (4-gramas de mais de 5 capítulos fora)."""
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
    1: ['obstetric', 'sephora', 'phua', 'pharao', 'masculum', 'in flumen', 'aedificaverunt urbes', 'luto et latere'],
    2: ['fiscella', 'scirpea', 'papyr', 'filia pharaonis', 'aegyptium', 'madian', 'iethro', 'raguel', 'sephora', 'gersam'],
    3: ['rubus', 'rubum', 'horeb', 'solve calceamentum', 'ego sum qui sum', 'qui est', 'lac et mel', 'vasa argentea'],
    4: ['virga', 'serpentem', 'leprosa', 'impeditioris linguae', 'aaron frater', 'sponsus sanguinum', 'circumcidit', 'petra acutissima'],
    5: ['paleas', 'paleae', 'lateres', 'sacrificemus', 'exactores', 'non dimittam'],
    6: ['nomen meum adonai', 'omnipotens', 'incircumcisus labiis', 'generationes', 'amram', 'iochabed', 'pactum meum'],
    7: ['deus pharaonis', 'virga in colubrum', 'malefic', 'magi', 'incantationes', 'in sanguinem', 'pisces'],
    8: ['ranae', 'ranas', 'sciniphes', 'digitus dei', 'muscae', 'muscarum', 'gessen', 'iter trium dierum'],
    9: ['pestis', 'iumenta', 'vesicae', 'pulvis', 'grando', 'grandinis', 'induravit', 'in hoc ipsum excitavi'],
    10: ['locusta', 'locustae', 'tenebrae', 'palpari', 'tribus diebus', 'ungula'],
    11: ['primogenit', 'clamor magnus', 'mutua', 'vasa aurea'],
    12: ['phase', 'pascha', 'agnum', 'agnus', 'azym', 'sanguis super postes', 'limen', 'lactucis', 'renes', 'calceamenta', 'os non comminuetis', 'percussor', 'ramesses', 'socoth'],
    13: ['sanctifica mihi', 'primogenit', 'columna nubis', 'columna ignis', 'ossa ioseph', 'per viam deserti', 'phylacteria', 'signum in manu'],
    14: ['mare rubrum', 'divisa est aqua', 'murus', 'curru', 'equum et ascensorem', 'phihahiroth', 'beelsephon', 'dominus pugnabit'],
    15: ['cantemus', 'canticum', 'equum et ascensorem', 'mara', 'amarae', 'lignum', 'elim', 'palmae', 'maria prophetissa', 'tympan', 'duodecim fontes'],
    16: ['manna', 'man hu', 'coturnic', 'gomor', 'ollas carnium', 'panem de caelo', 'sabbat', 'sin'],
    17: ['raphidim', 'petram', 'percuties petram', 'massa', 'meriba', 'amalec', 'manus moysi', 'hur', 'tentaverunt'],
    18: ['iethro', 'cognatus', 'tribunos', 'centuriones', 'consilium', 'iudicabant', 'graves causas'],
    19: ['sinai', 'regnum sacerdotale', 'gens sancta', 'peculium', 'aquilarum', 'nubes', 'tuba', 'fumabat', 'terminos', 'sanctificate'],
    20: ['decalog', 'non habebis deos', 'sculptile', 'non assumes', 'memento ut diem sabbati', 'honora patrem', 'non occides', 'non moechaberis', 'non furtum', 'non concupisces', 'altare de terra', 'gradus'],
    21: ['servum hebraeum', 'perforabit', 'subula', 'oculum pro oculo', 'dentem pro dente', 'bos cornupeta', 'mulierem praegnantem', 'qui percusserit'],
    22: ['fur', 'furem', 'perfodiens', 'maleficos non patieris', 'advenam', 'viduae', 'pupillo', 'usura', 'pignus', 'diis non detrahes', 'principi populi'],
    23: ['falsum testimonium', 'munera', 'septimo anno', 'tribus vicibus', 'haedum in lacte', 'angelum meum', 'crabron', 'paulatim'],
    24: ['sanguinem foederis', 'aspersit', 'septuaginta', 'sapphir', 'opus lapidis sapphirini', 'quadraginta diebus', 'tabulas lapideas', 'nadab', 'abiu'],
    25: ['arca', 'propitiatorium', 'cherubim', 'mensa', 'panes propositionis', 'candelabrum', 'lucernas', 'secundum exemplar', 'primitias'],
    26: ['tabernaculum', 'cortinas', 'saga cilicina', 'tabulas', 'vectes', 'velum', 'sancta sanctorum', 'bases argenteas'],
    27: ['altare', 'cratem', 'atrium', 'oleum de arboribus olivarum', 'lucerna ardeat semper'],
    28: ['vestes sanctas', 'superhumerale', 'rationale', 'doctrina et veritas', 'urim', 'thummim', 'tunica', 'tintinnabula', 'malogranata', 'lamina', 'sanctum domino', 'feminalia', 'lapides onychinos'],
    29: ['consecrabis', 'arietem', 'vitulum', 'manus impletionis', 'ungues', 'agnos anniculos', 'iuge sacrificium', 'auriculam'],
    30: ['altare ad adolendum', 'thymiama', 'incensum', 'pretium pro animabus', 'dimidium sicli', 'labium aeneum', 'oleum unctionis', 'myrrhae', 'stacte'],
    31: ['beseleel', 'ooliab', 'spiritu dei', 'sabbatum', 'signum est inter me', 'tabulas testimonii', 'digito dei'],
    32: ['vitulum', 'vitulus', 'conflatilem', 'inaures', 'dimitte me', 'confregit', 'levi', 'qui est domini', 'dele me', 'libro tuo', 'iratus'],
    33: ['angelum', 'tabernaculum foederis', 'facie ad faciem', 'ostende mihi gloriam', 'posteriora', 'foramine petrae', 'ornatum', 'amicus'],
    34: ['dolavit', 'tabulas lapideas', 'dominus dominus', 'misericors et clemens', 'visitat iniquitatem', 'cornuta', 'velamen', 'zelotes', 'haedum'],
    35: ['sabbatum', 'donaria', 'mente prompta', 'voluntarie', 'sapientes corde', 'beseleel'],
    36: ['plus offert', 'sufficiebant', 'cortinas', 'saga', 'tabulas', 'velum'],
    37: ['arcam', 'propitiatorium', 'mensam', 'candelabrum', 'altare thymiamatis', 'unguentum'],
    38: ['altare holocausti', 'labium', 'speculis mulierum', 'atrium', 'summa', 'talenta'],
    39: ['vestes', 'superhumerale', 'rationale', 'lamina', 'sanctum domino', 'benedixit'],
    40: ['erexit tabernaculum', 'prima die mensis primi', 'nubes operuit', 'gloria domini implevit', 'non poterat moyses ingredi', 'mansiones'],
}


def norm_lat(s, longo_s=False):
    s = sem_acento(s).lower().replace('v', 'u').replace('j', 'i')
    return s.replace('f', 's') if longo_s else s


def atribuir_dp(textos, longo_s=False, kw=None, primeiro=None):
    """Capítulo (1..40) de cada texto de uma sequência: o capítulo nunca recua, e a soma dos pontos (ocorrências de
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
