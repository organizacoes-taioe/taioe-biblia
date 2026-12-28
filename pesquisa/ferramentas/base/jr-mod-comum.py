"""Módulo comum do grupo `mod` de Jeremias (não se roda sozinho): registro, citações, frases, medida do capítulo, versículo."""
import collections, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jeremias_comum as C
C.CAPS = list(range(1, 53))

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


# «Jer. XXXI, 31», «Jerem. vii», «Ier. 17», «Hierem.», «Jeremiae cap. 1», «Jr 31,31» (modernos). Nunca Lam./Thren./Baruc.
CIT = re.compile(r'(?<![\wÀ-ÿ])(?P<sig>(?:Jeremiae|Jeremiæ|Ieremiae|Ieremiæ|Hieremiae|Hieremiæ|Hieremiam|Hieremias|Jeremiam|Jeremias|Ieremias|Jérémie|Jeremías|Jeremia|Jeremiah|Geremia|Hieremie|Jeremie|Ierem|Hierem|Jerem|Jér|Jer|Ier|Hier|Ger)\.?|Jr\.?(?=\s?\d))'
                 r'(?:(?<=\.)|(?=[\s,;:]))(?!\s*(?:Thren|Lam))\s*[,;]?\s*(?:c(?:ap(?:ite|ut|itulo|\.)?|h(?:ap)?\.)\s*)?'
                 r'(?P<c>[IVXL]+(?![\wÀ-ÿ])|[ivxl]+(?![\wÀ-ÿ])|\d{1,2}(?!\d))(?:\s*[,.:]?\s*(?:v(?:ers)?\.\s*)?(?P<v>\d{1,2})(?!\d))?')


def numero(s):
    try:
        c = int(s) if s.isdigit() else C.romano(s)
    except (KeyError, ValueError):
        return None
    return c if 1 <= c <= 52 else None


def citacoes(t):
    """[(cap Vg, v|None, i, j, texto da citação)]"""
    out = []
    for m in CIT.finditer(t):
        c = numero(m.group('c'))
        if c:
            out.append((c, int(m.group('v')) if m.group('v') else None, m.start(), m.end(), ' '.join(m.group(0).split())))
    return out


def nossos(c, v):
    """Capítulo(s) nosso(s) e versículo da referência na numeração da Vulgata."""
    if c == 9 and v == 1:
        return [(8, 23), (9, None)]
    if c == 9 and v:
        return [(9, v - 1)]
    return [(c, v)]


def rx(r):
    return re.compile(r.replace('u', '[uv]').replace('i', '[ij]').replace('ae', '(?:ae|æ|e|ę)').replace(' ', r'\s*[,;:.]?\s*'), re.I)


# frases célebres do latim antigo, com (cap nosso, versículo)
_F = [(1, 5, r'priusquam te formarem|antequam exires de uulua'), (1, 6, r'nescio loqui,? quia puer'), (1, 10, r'ut euellas et destruas|constitui te (hodie )?super gentes'), (1, 11, r'uirgam uigilantem'),
      (2, 13, r'fontem aquae uiuae|cisternas dissipatas'), (2, 21, r'ego (autem )?plantaui te uineam electam'), (3, 1, r'fornicata es cum amatoribus multis'), (3, 15, r'dabo uobis pastores (iuxta|secundum) cor meum'),
      (4, 3, r'nouate uobis noua(le|lia)'), (4, 4, r'circumcidimini domino|auferte praeputia cordium'), (5, 8, r'equi amatores'), (6, 14, r'pax,? pax,? (et|cum) non (esset|erat|est) pax'), (6, 16, r'state super uias|interrogate de semitis antiquis'),
      (7, 4, r'templum domini,? templum domini'), (7, 11, r'spelunca latronum'), (8, 7, r'miluus in caelo cognouit|turtur et hirundo'), (8, 22, r'numquid resina non est in galaad'), (9, 1, r'quis dabit capiti meo aquam'), (9, 21, r'ascendit mors per fenestras'), (9, 23, r'non glorietur sapiens in sapientia sua'),
      (10, 23, r'non est (in )?hominis? uia eius|non est in homine uia eius'), (10, 24, r'corripe me,? domine'), (11, 19, r'quasi agnus mansuetus|mittamus lignum in panem eius'), (12, 1, r'quare uia impiorum prosperatur'), (13, 23, r'si mutare potest aethiops'),
      (15, 10, r'uae mihi,? mater mea'), (15, 19, r'si separaueris pretiosum a uili'), (16, 16, r'mittam (eis )?piscatores multos'), (17, 5, r'maledictus homo qui confidit in homine'), (17, 7, r'benedictus uir qui confidit in domino'), (17, 9, r'prauum est cor (hominis|omnium)'), (18, 6, r'sicut lutum in manu figuli'),
      (20, 7, r'seduxisti me,? domine'), (20, 9, r'quasi ignis exaestuans'), (20, 14, r'maledicta dies in qua natus sum'), (23, 5, r'suscitabo dauid germen iustum'), (23, 6, r'dominus iustus noster'), (23, 23, r'deus e uicino ego sum'), (23, 24, r'caelum et terram ego impleo'), (23, 29, r'uerba mea sunt quasi ignis|quasi malleus conterens petram'),
      (29, 11, r'ego (enim )?cogito cogitationes (pacis|quas)|cogitationes pacis et non afflictionis'), (31, 3, r'in caritate perpetua dilexi te'), (31, 15, r'uox in (rama|excelso) audita est|rachel plorantis filios'), (31, 18, r'conuerte me,? et conuertar'), (31, 22, r'femina circumdabit uirum|mulier circumdabit uirum'), (31, 29, r'patres comederunt uuam acerbam'),
      (31, 31, r'feriam domui israel(?: et domui iuda)? foedus (nouum|pactum)|consummabo (super )?domum israel.{0,60}testamentum nouum'), (31, 33, r'dabo legem meam in uisceribus eorum|in corde eorum scribam (eam|illas)'), (32, 39, r'dabo eis cor unum et uiam unam'), (38, 6, r'proiecerunt eum in lacum'), (39, 18, r'erit tibi anima tua in salutem'), (50, 23, r'malleus uniuersae terrae'), (51, 6, r'fugite de medio babylonis'), (51, 7, r'calix aureus babylon'), (51, 9, r'curauimus babylonem')]
FRASES = [(c, v, rx(r)) for c, v, r in _F]
LITE = re.compile(r'formarem|vulva|uulua|nescio loqui|euellas|evellas|super gentes|vigilantem|uigilantem|cisternas|aquae viuae|aquae uiuae|vineam|uineam|amatoribus|pastores|nouale|novale|noualia|novalia|circumcidimini|praeputia|amatores|pax,? pax|semitis|templum domini|latronum|miluus|resina|capiti meo|fenestras|glorietur sapiens|via eius|uia eius|corripe|mansuetus|lignum in panem|impiorum|aethiops|mater mea|pretiosum|piscatores|confidit|pravum|prauum|figuli|seduxisti|exaestuans|maledicta dies|germen|iustus noster|vicino|uicino|ego impleo|malleus|cogitationes|perpetua|rachel|convertar|conuertar|circumdabit|acerbam|foedus|testamentum nouum|testamentum novum|visceribus|uisceribus|scribam|cor unum|in lacum|in salutem|babylon', re.I)
NOME = re.compile(r'[IJ]erem|Hierem|[Pp]rophet')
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
