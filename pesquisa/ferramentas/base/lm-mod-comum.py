"""Módulo comum do grupo `mod` de Jeremias (não se roda sozinho): registro, citações, frases, medida do capítulo, versículo."""
import collections, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _lamentacoes_comum as C
C.CAPS = list(range(1, 6))

REL = os.path.join(C.RAIZ, 'cache', 'lamentacoes', 'relatorios')


def registrar(script, obra, caps, problemas, arquivos=None):
    os.makedirs(REL, exist_ok=True)
    p = os.path.join(REL, 'achados-mod.json')
    L = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []
    L = [x for x in L if x.get('script') != script]
    L.append({'script': script, 'obra': obra, 'caps': sorted(caps), 'arquivos': len(caps) if arquivos is None else arquivos, 'problemas': problemas})
    json.dump(L, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(os.path.join(REL, 'progresso-mod.md'), 'a', encoding='utf-8') as f:
        f.write(f'- {script}: {obra}; caps {sorted(caps)}; {problemas}\n')


CIT = re.compile(r'(?<![\wÀ-ÿ])(?P<sig>(?:Threnorum|Threnis|Threnor|Threni|Threnos|Thren|Trenorum|Tren|Lamentationum|Lamentationibus|Lamentationes|Lamentationis|Lamentat|Lament|Lamentações|Lamentaciones|Lamentazioni|Lamentations|Lam)\.?|(?:Lm|Thr)\.?(?=\s?\d))'
                 r'(?:(?<=\.)|(?=[\s,;:]))\s*[,;]?\s*(?:c(?:ap(?:ite|ut|itulo|\.)?|h(?:ap)?\.)\s*)?'
                 r'(?P<c>[IVXL]+(?![\wÀ-ÿ])|[ivxl]+(?![\wÀ-ÿ])|\d{1,2}(?!\d))(?:\s*[,.:]?\s*(?:v(?:ers)?\.\s*)?(?P<v>\d{1,2})(?!\d))?')


def numero(s):
    try:
        c = int(s) if s.isdigit() else C.romano(s)
    except (KeyError, ValueError):
        return None
    return c if 1 <= c <= 5 else None


def citacoes(t):
    """[(cap Vg, v|None, i, j, texto da citação)]"""
    out = []
    for m in CIT.finditer(t):
        c = numero(m.group('c'))
        if c:
            out.append((c, int(m.group('v')) if m.group('v') else None, m.start(), m.end(), ' '.join(m.group(0).split())))
    return out


def nossos(c, v):
    return [(c, v)]


def rx(r):
    return re.compile(r.replace('u', '[uv]').replace('i', '[ij]').replace('ae', '(?:ae|æ|e|ę)').replace(' ', r'\s*[,;:.]?\s*'), re.I)


_F = [(1, 1, r'quomodo sedet sola ciuitas'), (1, 12, r'o uos omnes,? qui transitis per uiam'), (1, 16, r'idcirco ego plorans'), (2, 13, r'cui comparabo te|magna est (enim )?(uelut|sicut) mare contritio'), (2, 14, r'prophetae tui uiderunt tibi (falsa|stulta)'), (3, 1, r'ego uir uidens paupertatem'), (3, 22, r'misericordiae domini,? quia non sumus consumpti'), (3, 25, r'bonus est dominus sperantibus'), (3, 26, r'bonum est praestolari cum silentio'), (3, 27, r'bonum est uiro,? cum portauerit iugum'), (3, 28, r'sedebit solitarius et tacebit'), (3, 30, r'dabit percutienti se maxillam'), (3, 41, r'leuemus corda nostra'), (4, 1, r'quomodo obscuratum est aurum'), (4, 4, r'paruuli petierunt panem'), (4, 20, r'spiritus (oris|uultus|faciei) nostr(i|ae),? (dominus )?christus'), (5, 16, r'cecidit corona capitis nostri'), (5, 21, r'conuerte nos,? domine,? ad te')]
FRASES = [(c, v, rx(r)) for c, v, r in _F]
LITE = re.compile(r'sedet sola|transitis|plorans|comparabo|contritio|paupertatem|consumpti|sperantibus|praestolari|iugum|solitarius|maxillam|corda nostra|obscuratum|petierunt|spiritus oris|spiritus vultus|spiritus uultus|spiritus faciei|corona capitis|converte|conuerte|prophetae tui', re.I)
NOME = re.compile(r'[IJ]erem|Hierem|Thren|[Pp]rophet')
EXPLICA = re.compile(r'(?i)hoc est\b|id est\b|quid est\b|quod (autem )?(dicit|ait|dicitur|dictum)|intellig|significat|prophetav|praedix|praedic|impletum|impleta|mystice|quid autem|quomodo ergo|ostendit|figura|sensus|c.est.à.dire|c.est-à-dire|es decir|cioè|that is\b|meaning')

_VV = {}


def versiculo(c, texto):
    """Versículo nosso (NV) do capítulo c que mais partilha palavras com o texto, ou None."""
    if not _VV:
        df = collections.Counter()
        for cap, vs in C.vulgata().items():
            for v, t in vs.items():
                s = {x[:5] for x in C.norm(t) if len(x) >= 5}
                _VV.setdefault(cap, {})[v] = s
                df.update(s)
        _VV['df'] = df
    rad = {x[:5] for x in C.norm(texto) if len(x) >= 5}
    melhor = (0, 0, None)
    for v, s in _VV.get(c, {}).items():
        com = rad & s
        p = sum(1 / _VV['df'][r] ** .5 for r in com)
        if len(com) >= 2 and p > melhor[0]:
            melhor = (p, len(com), v)
    return melhor[2]


def pontos(c, texto):
    """(pontos do capítulo nosso c no texto, maior pontuação de qualquer capítulo) pela Vulgata antiga."""
    p = C.cap_vg(texto, palavras=None)
    return p.get(c, 0), max(p.values(), default=0), p
