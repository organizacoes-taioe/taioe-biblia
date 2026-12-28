"""Módulo comum do grupo `mod` de Ezequiel (não se roda sozinho): registro, citações, frases, medida do capítulo, versículo."""
import collections, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ezequiel_comum as C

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


# «Ezech. XXXIII, 11», «Ez. 18», «Hiezech.», «Iez.», «Ézéchiel», «Ezechiele». Nunca Ezechias, Esd./Ezr.
CIT = re.compile(r'(?<![\wÀ-ÿ])(?P<sig>(?:(?:Hi|I)?[Ee]zechiel(?:is|em|i|e|o)?|Ézéchiel|Ezéchiel|Ezéch|Ezequiel|Ezekiel|(?:Hi|I)ezech|Ezech|Ezek|Ezec|Ezeq|Eze|Ézéch|(?:Hi|I)ez|Éz|Ez)\.?)'
                 r'(?:(?<=\.)|(?=[\s,;:]))\s*[,;]?\s*\(?\s*(?:c(?:ap(?:ite|ut|itulo|\.)?|h(?:ap)?\.)\s*)?'
                 r'(?P<c>[IVXL]+(?![\wÀ-ÿ])|[ivxl]+(?![\wÀ-ÿ])|\d{1,2}(?!\d))(?:\s*[,.:]?\s*(?:v(?:ers)?\.\s*)?(?P<v>\d{1,2})(?!\d))?')


def numero(s):
    try:
        c = int(s) if s.isdigit() else C.romano(s)
    except (KeyError, ValueError):
        return None
    return c if 1 <= c <= 48 else None


def citacoes(t):
    """[(cap Vg, v|None, i, j, texto da citação)]"""
    out = []
    for m in CIT.finditer(t):
        c = numero(m.group('c'))
        if c:
            out.append((c, int(m.group('v')) if m.group('v') else None, m.start(), m.end(), ' '.join(m.group(0).split())))
    return out


def nossos(c, v):
    """Capítulo(s) nosso(s) e versículo da referência na numeração da Vulgata antiga."""
    if c == 20 and v and v >= 45:
        return [(21, v - 44)]
    if c == 21 and v:
        return [(21, v + 5)]
    return [(c, v)]


def rx(r):
    return re.compile(r.replace('u', '[uv]').replace('i', '[ij]').replace('ae', '(?:ae|æ|e|ę)').replace(' ', r'\s*[,;:.]?\s*'), re.I)


# frases célebres do latim antigo, com (cap nosso, versículo)
_F = [(1, 4, r'uentus turbinis'), (1, 10, r'facies hominis,? et facies leonis'), (1, 16, r'rota (in medio|intra) rot'), (1, 20, r'spiritus (erat )?uitae (erat )?in rotis'),
      (2, 9, r'inuolutus liber|liber inuolutus'), (3, 1, r'comede uolumen'), (3, 17, r'speculatorem (posui|dedi) te'), (33, 7, r'speculatorem (posui|dedi) te'), (3, 18, r'sanguinem (autem )?eius de manu tua requiram'),
      (8, 8, r'fode parietem'), (9, 4, r'signa (thau|tau)|thau super frontes|signum thau'), (9, 6, r'a sanctuario meo incipite'), (11, 19, r'auferam cor lapideum|euellam cor lapideum'), (36, 26, r'auferam cor lapideum'),
      (13, 5, r'non ascendistis ex aduerso|opposuistis murum pro domo israel'), (13, 18, r'consuunt puluillos'), (14, 14, r'noe,? (et )?daniel,? et (iob|job)'), (16, 3, r'pater tuus amorrh'), (16, 49, r'haec fuit iniquitas sodomae'),
      (18, 2, r'patres comederunt uuam acerbam'), (18, 4, r'anima (quae )?peccauerit,? ipsa morietur|omnes animae meae sunt'), (18, 20, r'filius non portabit iniquitatem patris'), (18, 23, r'numquid uoluntatis meae est mors impii'), (18, 31, r'facite uobis cor nouum'), (18, 21, r'(si )?impius egerit paenitentiam'),
      (33, 11, r'nolo mortem (peccatoris|impii|morientis)|sed ut (magis )?conuertatur (impius )?(a uia sua )?et uiuat'), (33, 12, r'impietas impii non nocebit'),
      (20, 25, r'praecepta non bona'), (22, 30, r'quaesiui de eis uirum'), (28, 12, r'tu signaculum similitudinis'), (28, 13, r'in deliciis paradisi dei'), (28, 14, r'tu cherub extentus'),
      (34, 2, r'uae pastoribus israel|pascebant semetipsos'), (34, 4, r'quod infirmum fuit non consolidastis'), (34, 16, r'quod perierat requiram'), (34, 23, r'suscitabo super e(a|os) pastorem unum'),
      (36, 25, r'effundam super uos aquam mundam'), (36, 26, r'cor nouum,? et spiritum nouum'), (37, 4, r'ossa arida'), (37, 9, r'a quatuor uentis,? ueni'), (37, 12, r'aperiam tumulos uestros'), (37, 22, r'rex unus erit omnibus'),
      (44, 2, r'porta haec clausa erit|erit (que )?clausa principi'), (47, 1, r'aquae egrediebantur subter limen'), (47, 9, r'omnia ad quae uenerit torrens'), (47, 12, r'folia eius (ad|in) medicinam')]
FRASES = [(c, v, rx(r)) for c, v, r in _F]
LITE = re.compile(r'turbinis|facies leonis|rot[ae]|[uv]olumen|in[uv]olutus|speculatorem|sanguinem|parietem|thau|signa tau|sanctuario meo|lapideum|ascendistis|murum pro|pul[uv]illos|daniel|amorrh|sodom|acerbam|peccauerit|peccaverit|animae meae|portabit|[uv]oluntatis|paenitentiam|poenitentiam|p[oe]nitentiam|cor no[uv]um|mortem|[uv]i[uv]at|non nocebit|non bona|quaesi|qu[aæ]si|signaculum|paradisi|extentus|pastor|semetipsos|consolidastis|perierat|aquam mundam|ossa arida|[uv]entis|tumulos|rex unus|porta|limen|torrens|medicinam', re.I)
NOME = re.compile(r'(?:Hi|I)?[Ee]zechiel|[Pp]rophet')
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
    q = max(p.get(c, 0), p.get(20, 0)) if c == 21 else p.get(c, 0)
    return q, max(p.values(), default=0), p
