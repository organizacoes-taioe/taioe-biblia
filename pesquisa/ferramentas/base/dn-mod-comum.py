"""Módulo comum do grupo `mod` de Jeremias (não se roda sozinho): registro, citações, frases, medida do capítulo, versículo."""
import collections, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _daniel_comum as C
C.CAPS = list(range(1, 15))

REL = os.path.join(C.CACHE, 'relatorios')


def registrar(script, obra, caps, problemas, arquivos=None):
    os.makedirs(REL, exist_ok=True)
    p = os.path.join(REL, 'achados-mod.json')
    L = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []
    L = [x for x in L if x.get('script') != script]
    L.append({'script': script, 'obra': obra, 'caps': sorted(caps), 'arquivos': len(caps) if arquivos is None else arquivos, 'problemas': problemas})
    json.dump(L, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(os.path.join(REL, 'progresso-mod.md'), 'a', encoding='utf-8') as f:
        f.write(f'- {script}: {obra}; caps {sorted(caps)}; {problemas}\n')


CIT = re.compile(r'(?<![\wÀ-ÿ])(?P<sig>(?:Danielis|Danielem|Daniele|Daniel|Danihelis|Danihel|Danih|Dan)\.?|Dn\.?(?=\s?\d))'
                 r'(?:(?<=\.)|(?=[\s,;:]))\s*[,;]?\s*(?:c(?:ap(?:ite|ut|itulo|\.)?|h(?:ap)?\.)\s*)?'
                 r'(?P<c>[IVXL]+(?![\wÀ-ÿ])|[ivxl]+(?![\wÀ-ÿ])|\d{1,2}(?!\d))(?:\s*[,.:]?\s*(?:v(?:ers)?\.\s*)?(?P<v>\d{1,3})(?!\d))?')


def numero(s):
    try:
        c = int(s) if s.isdigit() else C.romano(s)
    except (KeyError, ValueError):
        return None
    return c if 1 <= c <= 14 else None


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


_F = [(2, 34, r'(abscis[su]us|praecisus|excisus) est lapis|lapis (abscis[su]us )?(de monte )?sine manibus'), (2, 35, r'factus est (in )?mons (magnus|ingens)'), (2, 44, r'suscitabit deus (caeli|coeli|celi) regnum'), (3, 18, r'quod si noluerit,? notum sit tibi'), (3, 39, r'in animo contrito et (in )?spiritu humilitatis'), (3, 50, r'uentum roris flantem'), (3, 57, r'benedicite,? omnia opera domini,? domino'), (3, 92, r'species quarti similis filio dei'), (4, 24, r'peccata tua (in )?(eleemosynis|elemosynis) redime'), (5, 25, r'mane,? thecel,? (phares|pharsin)'), (6, 22, r'conclusit ora leonum|misit angelum suum et conclusit'), (7, 9, r'antiquus dierum sedit'), (7, 10, r'mil+ia mil+ium ministrabant ei'), (7, 13, r'cum nubibus (caeli|coeli|celi) (quasi |ut )?filius hominis'), (9, 5, r'peccauimus,? iniquitatem fecimus'), (9, 23, r'uir desideriorum'), (9, 24, r'septuaginta hebdomades'), (9, 27, r'abominatio(nem)? desolationis'), (10, 13, r'michael,? unus de principibus'), (12, 1, r'consurget michael'), (12, 2, r'qui dormiunt in terrae puluere'), (12, 3, r'fulgebunt quasi splendor firmamenti'), (12, 4, r'pertransibunt plurimi,? et multiplex erit scientia'), (13, 9, r'euerterunt sensum suum'), (13, 42, r'absconditorum es cognitor'), (13, 52, r'inueterate dierum malorum'), (13, 56, r'semen chanaan,? et non (juda|iuda)'), (14, 35, r'habacuc.{0,80}(prandium|lacum leonum)')]
FRASES = [(c, v, rx(r)) for c, v, r in _F]
LITE = re.compile(r'lapis|mons |suscitabit|noluerit|contrito|roris|benedicite|filio dei|eleemosynis|elemosynis|thecel|leonum|angelum suum|antiquus dierum|ministrabant|nubibus|iniquitatem fecimus|desideriorum|hebdomad|desolationis|michael|dormiunt|fulgebunt|pertransibunt|sensum suum|absconditorum|inveterate|inueterate|chanaan|habacuc', re.I)
NOME = re.compile(r'Daniel|Danihel|Susann|[Pp]rophet')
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
