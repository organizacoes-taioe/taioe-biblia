"""Módulo comum do grupo `mod` do Eclesiástico (não se roda sozinho): registro, Vulgata antiga por versículo, siglas e frases."""
import collections, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastico_comum as C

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


_V = {}


def vg_versos():
    """{(cap, v): texto} da Vulgata antiga (Stuttgart, thelatinlibrary), com o número do versículo."""
    if _V:
        return _V
    C.vulgata_antiga()
    t = C.ler(C.baixar('https://www.thelatinlibrary.com/bible/sirach.shtml', 'vg-ecclesiasticus.shtml', minimo=20000), enc='latin-1')
    partes = re.split(r'<A NAME="(\d+)">', t)
    for k in range(1, len(partes), 2):
        cap = int(partes[k])
        if cap > 51:
            continue
        vs = re.split(r'<FONT size=2>(\d+)</FONT>', partes[k + 1])
        for j in range(1, len(vs), 2):
            _V[(cap, int(vs[j]))] = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', vs[j + 1])).split())
    return _V


# «Eccli. XV, 14», «Ecclus.», «Sir.», «in Ecclesiastico, cap. 3»; «Eccl./Eccle.» é ambíguo (Eclesiastes): só vale confirmado pelo texto
CIT = re.compile(r'(?<![\wÀ-ÿ])(?P<sig>Eccli(?:us)?|Ecclus|Ecclesiastic(?:i|o|us|um)|Ecclésiastique|Eclesi[aá]stico|Sirac(?:h|idis|ides)?|Sir(?=\.)|Si(?=\s\d)|Eccle|Eccl)'
                 r'\.?\s*[,;]?\s*(?:c(?:ap(?:ite|ut|itulo|\.)?|h(?:ap)?\.)\s*)?'
                 r'(?P<c>[IVXL]+(?![a-zA-Z])|[ivxl]+(?![a-zA-Z])|\d{1,2}(?!\d))(?:\s*[,.:]?\s*(?:v(?:ers)?\.\s*)?(?P<v>\d{1,2})(?!\d))?')


def numero(s):
    try:
        c = int(s) if s.isdigit() else C.romano(s)
    except (KeyError, ValueError):
        return None
    return c if 1 <= c <= 51 else None


def citacoes(t):
    """[(cap, v|None, i, j, texto da citação, ambígua)]"""
    out = []
    for m in CIT.finditer(t):
        c = numero(m.group('c'))
        if c:
            out.append((c, int(m.group('v')) if m.group('v') else None, m.start(), m.end(), ' '.join(m.group(0).split()), m.group('sig') in ('Eccl', 'Eccle')))
    return out


def rx(r):
    return re.compile(r.replace('u', '[uv]').replace('i', '[ij]').replace('ae', '(?:ae|æ|e|ę)').replace(' ', r'\s*[,;:]?\s*'), re.I)


# frases próprias do Eclesiástico (latim antigo e variantes)
_F = [(1, 1, r'omnis sapientia a domino deo est'), (2, 1, r'accedens ad seruitutem (dei|domini)'), (2, 5, r'homines uero receptibiles|receptibiles in camino'), (2, 14, r'uae duplici corde'),
      (3, 22, r'altiora te ne (quaesieris|scrutatus)'), (3, 27, r'qui amat periculum,? (in illo )?(peribit|incidet)'), (3, 33, r'ignem ardentem (re)?stinguit aqua|sicut aqua (ex)?stinguit ignem,? ita (e?leemosyna)'),
      (5, 8, r'non tardes conuerti|ne tardes conuerti'), (6, 14, r'amicus fidelis protectio'), (7, 40, r'memorare nouissima tua'), (10, 9, r'quid superbit (terra|puluis)'), (10, 14, r'initium superbiae hominis'), (10, 15, r'initium omnis peccati (est )?superbia'),
      (11, 30, r'ante mortem (ne|non) laudes'), (13, 1, r'(qui )?teti?gerit picem|qui tangit picem'), (15, 9, r'non est speciosa laus in ore peccatoris'), (15, 14, r'in manu consilii (sui|tui)'), (15, 18, r'ante (hominem|te) uita et mors|apposuit (tibi )?aquam et ignem'),
      (18, 1, r'qui uiuit in aeternum creauit omnia simul'), (18, 30, r'post concupiscentias tuas non eas'), (19, 1, r'qui (spernit|contemnit) (modica|minima),? paulatim (decidet|defluet|decidit|cadit)'), (21, 1, r'peccasti,? (fili,? )?(ne|non) (adii?cias|addas) iterum'),
      (22, 6, r'musica in luctu importuna'), (23, 9, r'iurationi non assuescat'), (24, 5, r'ex ore altissimi prodi'), (24, 14, r'ab initio et ante saecula creata sum'), (24, 24, r'mater pulchrae dilectionis'), (24, 29, r'qui edunt me,? adhuc esurient'), (24, 31, r'qui elucidant me'),
      (25, 33, r'a muliere initium factum est peccati'), (27, 6, r'uasa figuli probat fornax'), (28, 2, r'(relinque|remitte) proximo tuo nocenti'), (30, 24, r'miserere animae tuae,? placens'), (31, 8, r'beatus (uir|diues),? qui inuentus est sine macula'), (31, 10, r'(qui )?potuit transgredi,? et non est transgressus'),
      (32, 24, r'sine consilio nihil facias'), (33, 29, r'multam (enim )?malitiam docuit otiositas'), (35, 21, r'oratio (humiliantis se|humilis) nubes penetra'), (36, 1, r'miserere nostri,? deus omnium'), (38, 1, r'honora medicum'), (38, 4, r'altissimus (de terra creauit|creauit de terra) (medicinam|medicamenta)'),
      (39, 21, r'non est dicere:? quid est hoc'), (40, 1, r'iugum graue super filios adae'), (41, 1, r'o mors,? quam amara est memoria'), (42, 14, r'melior est (enim )?iniquitas uiri quam (mulier benefaciens|benefaciens mulier)'), (44, 1, r'laudemus uiros gloriosos'),
      (44, 16, r'ecce sacerdos magnus,? qui in diebus suis placuit'), (45, 1, r'dilectus deo et hominibus,? moyses'), (48, 1, r'surrexit elias propheta,? quasi ignis'), (50, 6, r'quasi stella matutina in medio nebulae')]
FRASES = [(c, v, rx(r)) for c, v, r in _F]
