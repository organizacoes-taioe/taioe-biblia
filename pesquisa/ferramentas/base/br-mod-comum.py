"""Módulo comum do grupo `mod` de Jeremias (não se roda sozinho): registro, citações, frases, medida do capítulo, versículo."""
import collections, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _baruc_comum as C
C.CAPS = list(range(1, 7))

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


CIT = re.compile(r'(?<![\wÀ-ÿ])(?P<sig>(?:Baruch|Baruc|Barus|Bar)\.?|Br\.?(?=\s?\d))'
                 r'(?:(?<=\.)|(?=[\s,;:]))\s*[,;]?\s*(?:c(?:ap(?:ite|ut|itulo|\.)?|h(?:ap)?\.)\s*)?'
                 r'(?P<c>[IVXL]+(?![\wÀ-ÿ])|[ivxl]+(?![\wÀ-ÿ])|\d{1,2}(?!\d))(?:\s*[,.:]?\s*(?:v(?:ers)?\.\s*)?(?P<v>\d{1,2})(?!\d))?')


def numero(s):
    try:
        c = int(s) if s.isdigit() else C.romano(s)
    except (KeyError, ValueError):
        return None
    return c if 1 <= c <= 6 else None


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


_F = [(3, 14, r'disce,? ubi sit (prudentia|sapientia)'), (3, 24, r'o israel,? quam magna est domus (dei|domini)'), (3, 36, r'hic (est )?deus noster,? (et )?non ((ae|e)stimabitur|deputabitur|hominibus conu|hominibus conv|deputabitur) al(ius|ter)'), (3, 38, r'(in terr(is|a)|super terram) (uisus|uisa) (est|sit)|cum hominibus (conuersatus|conuersata) est'), (4, 1, r'hic (est )?liber mandatorum dei'), (5, 1, r'exue te,? (ierusalem|hierusalem),? stola luctus'), (5, 5, r'exsurge,? (ierusalem|hierusalem),? et sta in excelso'), (6, 3, r'uidebitis (in babylonia )?deos aureos')]
FRASES = [(c, v, rx(r)) for c, v, r in _F]
LITE = re.compile(r'disce|magna est domus|stimabitur|visus est|uisus est|conversatus|conuersatus|liber mandatorum|stola|exsurge|deos aureos', re.I)
NOME = re.compile(r'Baruch|Baruc|[IJ]erem|Hierem|[Pp]rophet')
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
