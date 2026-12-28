"""Módulo comum do grupo `mod` dos Doze (não se roda sozinho). Carrega os doze módulos _<livro>_comum e oferece um
objeto C «virtual» com capítulos globais 1..67 (Os 1 = 1 … Ml 3 = 67), que grava cada um na pasta do seu livro."""
import collections, importlib, json, os, re, sys, types
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

# pasta, abreviatura, nome, caps NV, caps Vg, siglas latinas/modernas (só com capítulo logo depois)
TAB = [('oseias', 'Os', 'Oseias', 14, 14, r'Oseae|Osee|Oseas|Osea|Osée|Oseias|Hoseae|Hosea|Os\.|Os(?=\s\d{1,2}\s?[,:])'),
       ('joel', 'Jl', 'Joel', 4, 3, r'Joelis|Joelem|Ioelis|Ioelem|Joël|Joel|Ioel|Gioele|Jl\.?(?=\s?\d)'),
       ('amos', 'Am', 'Amós', 9, 9, r'Amos|Amós|Am\.'),
       ('abdias', 'Ab', 'Abdias', 1, 1, r'Abdiae|Abdiam|Abdias|Abdia|Obadiah|Abd\.|Ab(?=\s1\s?,)'),
       ('jonas', 'Jn', 'Jonas', 4, 4, r'Jonae|Jonam|Jonas|Ionae|Ionas|Jonah|Giona|Jon\.|Ion\.|Gn(?!\w)(?<=NUNCA)'),
       ('miqueias', 'Mq', 'Miqueias', 7, 7, r'Michaeae|Michaeas|Michaeam|Michaea|Micheae|Micheas|Michea|Michée|Miqueas|Miqueias|Micah|Mich\.|Mq\.?(?=\s?\d)|Mic\.'),
       ('naum', 'Na', 'Naum', 3, 3, r'Nahumi|Nahum|Naum|Naúm|Nah\.'),
       ('habacuc', 'Hab', 'Habacuc', 3, 3, r'Habacuc|Habakkuk|Abacuc|Ambacum|Habac\.|Abac\.|Hab\.|Hab(?=\s?\d)'),
       ('sofonias', 'Sf', 'Sofonias', 3, 3, r'Sophoniae|Sophonias|Sophonie|Sofonías|Sofonia|Zephaniah|Sophon\.|Soph\.|Sof\.|Sf\.?(?=\s?\d)'),
       ('ageu', 'Ag', 'Ageu', 2, 2, r'Aggaei|Aggaeus|Aggaeum|Aggaei|Aggeus|Aggeo|Aggée|Haggai|Agg\.|Ag(?=\s?\d\s?,)'),
       ('zacarias', 'Zc', 'Zacarias', 14, 14, r'Zachariae|Zachariam|Zacharias|Zacharia|Zacharie|Zacarías|Zacarias|Zaccaria|Zechariah|Zacch\.|Zach\.|Zac\.|Zc\.?(?=\s?\d)'),
       ('malaquias', 'Ml', 'Malaquias', 3, 4, r'Malachiae|Malachiam|Malachias|Malachia|Malachie|Malaquías|Malaquias|Malachi|Malac\.|Mal\.|Ml\.?(?=\s?\d)')]
MOD = {t[0]: importlib.import_module(f'_{t[0]}_comum') for t in TAB}
BASE = MOD['oseias']
OFF, LOC = {}, {}
_g = 0
for pasta, ab, nome, n, nvg, sig in TAB:
    OFF[pasta] = _g
    for c in range(1, n + 1):
        LOC[_g + c] = (pasta, c)
    _g += n
AB = {t[0]: t[1] for t in TAB}
NOMES = {t[0]: t[2] for t in TAB}
NCAP = {t[0]: t[3] for t in TAB}
NVG = {t[0]: t[4] for t in TAB}


def G(pasta, c):
    return OFF[pasta] + c


# ------------------------------------------------------------ C virtual
C = types.SimpleNamespace()
for _n in ('baixar', 'ler', 'norm', 'cortar', 'cc_limpo', 'cc_texto', 'cc_corpo', 'ultima_col', 'romano', 'sem_acento', 'RAIZ', 'DATA', 'UA'):
    setattr(C, _n, getattr(BASE, _n))
C.CACHE = os.path.join(C.RAIZ, 'cache', 'doze')
C.JOS = None
C.CAPS = list(range(1, _g + 1))
C.URL_NV = 'https://www.vatican.va/archive/bible/nova_vulgata/documents/ (Profetas Menores)'
C.rot = lambda g: f'{AB[LOC[g][0]]} {LOC[g][1]}'
C.nome = lambda g: f'{NOMES[LOC[g][0]]} {LOC[g][1]}'
C.pasta = lambda g: LOC[g][0]
C.base_de = lambda g: os.path.join(C.RAIZ, LOC[g][0], f'{LOC[g][1]:03d}', 'base')
_VV = {}


def vulgata():
    if not _VV:
        for p, m in MOD.items():
            for c, vs in m.vulgata().items():
                if c <= NCAP[p]:
                    _VV[G(p, c)] = vs
    return _VV


C.vulgata = vulgata
C.vulgata_antiga = lambda: {g: ' '.join(vs[v] for v in sorted(vs)) for g, vs in vulgata().items()}
_IDX = {}


def cap_vg(texto, n=3, palavras=40, minimo=2):
    if not _IDX:
        for c, t in C.vulgata_antiga().items():
            w = C.norm(t)
            for i in range(len(w) - n + 1):
                _IDX.setdefault(tuple(w[i:i + n]), set()).add(c)
    w, conta, vistos = C.norm(texto), {}, set()
    if palavras:
        w = w[:palavras]
    for i in range(len(w) - n + 1):
        g = tuple(w[i:i + n])
        if g in vistos:
            continue
        vistos.add(g)
        caps = _IDX.get(g, ())
        if len(caps) <= 2:
            for c in caps:
                conta[c] = conta.get(c, 0) + 1
    if palavras is None:
        return conta
    if not conta:
        return None
    m = max(conta.items(), key=lambda x: (x[1], -x[0]))
    return m[0] if m[1] >= minimo else None


C.cap_vg = cap_vg


def gravar(g, arquivo, titulo, campos, corpo, nota=None, uso=None):
    p, c = LOC[g]
    return MOD[p].gravar(c, arquivo.replace('sobre-doze', 'sobre-' + p).replace('citam-doze', 'citam-' + p), titulo, campos, corpo, nota=nota, uso=uso)


def pista(g, grupo, linha):
    MOD[LOC[g][0]].pista(LOC[g][1], grupo, linha)


def ausente(g, grupo, linha):
    MOD[LOC[g][0]].ausente(LOC[g][1], grupo, linha)


class _Todos:
    def __init__(self, nome):
        self.nome = nome

    def clear(self):
        for m in MOD.values():
            getattr(m, self.nome).clear()


C.gravar, C.pista, C.ausente = gravar, pista, ausente
C.gravar_extras = lambda grupo: [m.gravar_extras(grupo) for m in MOD.values()]
C.finalizar = lambda: [m.finalizar() for m in MOD.values()]
C._ESCRITOS, C._extras = _Todos('_ESCRITOS'), _Todos('_extras')

# ------------------------------------------------------------ citações
REL = os.path.join(C.CACHE, 'relatorios')


def registrar(script, obra, caps, problemas, arquivos=None):
    os.makedirs(REL, exist_ok=True)
    p = os.path.join(REL, 'achados-mod.json')
    L = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []
    L = [x for x in L if x.get('script') != script]
    caps = [C.rot(c) for c in sorted(caps)]
    L.append({'script': script, 'obra': obra, 'caps': caps, 'arquivos': len(caps) if arquivos is None else arquivos, 'problemas': problemas})
    json.dump(L, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(os.path.join(REL, 'progresso-mod.md'), 'a', encoding='utf-8') as f:
        f.write(f'- {script}: {obra}; {len(caps)} caps; {problemas}\n')


SIGLAS = '|'.join(f'(?P<l{i}>{t[5]})' for i, t in enumerate(TAB))
NUM = r'(?P<c>[IVXL]+(?![\wÀ-ÿ])|[ivxl]+(?![\wÀ-ÿ])|\d{1,2}(?!\d))(?:\s*[,.:]?\s*(?:v(?:ers)?\.\s*)?(?P<v>\d{1,2})(?!\d))?'
CIT = re.compile(r'(?<![\wÀ-ÿ])(?P<sig>' + SIGLAS + r')\.?(?:(?<=\.)|(?=[\s,;:]))\s*[,;]?\s*(?:c(?:ap(?:ite|ut|itulo|\.)?|h(?:ap)?\.)\s*)?' + NUM)


def numero(s):
    try:
        return int(s) if s.isdigit() else C.romano(s)
    except (KeyError, ValueError):
        return None


def citacoes(t):
    """[((pasta, cap Vg), v|None, i, j, texto)]"""
    out = []
    for m in CIT.finditer(t):
        k = next(i for i in range(len(TAB)) if m.group(f'l{i}'))
        p = TAB[k][0]
        c = numero(m.group('c'))
        if c and 1 <= c <= NVG[p]:
            out.append(((p, c), int(m.group('v')) if m.group('v') else None, m.start(), m.end(), ' '.join(m.group(0).split())))
    return out


def nv(p, c, v):
    """Referência na numeração da Vulgata antiga → nossa (cap, v)."""
    if p == 'oseias':
        if c == 1 and v and v >= 10:
            return 2, v - 9
        if c == 2 and v:
            return 2, v + 2
        if c == 11 and v == 12:
            return 12, 1
        if c == 13 and v == 16:
            return 14, 1
        if c in (12, 14) and v:
            return c, v + 1
    if p == 'joel':
        if c == 2 and v and v >= 28:
            return 3, v - 27
        if c == 3:
            return 4, v
    if p == 'miqueias':
        if c == 5 and v:
            return (4, 14) if v == 1 else (5, v - 1)
    if p == 'naum':
        if c == 1 and v == 15:
            return 2, 1
        if c == 2 and v:
            return 2, v + 1
    if p == 'jonas':
        if c == 1 and v == 17:
            return 2, 1
        if c == 2 and v:
            return 2, v + 1
    if p == 'zacarias':
        if c == 1 and v and v >= 18:
            return 2, v - 17
        if c == 2 and v:
            return 2, v + 4
    if p == 'malaquias' and c == 4:
        return 3, v + 18 if v else None
    return c, v


def nossos(c0, v):
    p, c = c0
    c, v = nv(p, c, v)
    return [(G(p, c), v)] if 1 <= c <= NCAP[p] else []


def rx(r):
    return re.compile(r.replace('u', '[uv]').replace('i', '[ij]').replace('ae', '(?:ae|æ|e|ę)').replace(' ', r'\s*[,;:.]?\s*'), re.I)


# frases célebres do latim antigo, com (livro, cap, v)
_F = [('oseias', 1, 2, r'uxorem fornicationum'), ('oseias', 2, 16, r'ducam eam in solitudinem|loquar ad cor eius'), ('oseias', 2, 21, r'sponsabo te mihi in (sempiternum|fide)'), ('oseias', 6, 3, r'uiuificabit nos post duos dies|in die tertia suscitabit nos'),
      ('oseias', 6, 6, r'misericordiam uolo,? et non sacrificium'), ('oseias', 11, 1, r'ex (a|ae)gypto uocaui filium meum'), ('oseias', 13, 14, r'ero mors tua,? o mors|de manu mortis liberabo eos'),
      ('joel', 2, 12, r'conuertimini ad me in toto corde'), ('joel', 2, 13, r'scindite corda uestra'), ('joel', 3, 1, r'effundam (de )?spiritu(m)? meu(m|o) super omnem carnem'), ('joel', 3, 5, r'omnis qui(cumque)? inuocauerit nomen domini'),
      ('amos', 5, 21, r'odi et proieci festiuitates uestras'), ('amos', 8, 11, r'non famem panis,? neque sitim aquae'), ('amos', 9, 11, r'suscitabo tabernaculum dauid'),
      ('jonas', 1, 12, r'tollite me,? et mittite in mare'), ('jonas', 2, 1, r'in uentre (piscis|ceti) tribus diebus'), ('jonas', 3, 4, r'adhuc (quadraginta|tres) dies,? et niniue'),
      ('miqueias', 5, 1, r'et tu,? beth?lehem (ephrata|domus ephrata|terra iuda)'), ('miqueias', 6, 8, r'indicabo tibi,? o homo,? quid sit bonum'), ('miqueias', 7, 18, r'quis deus similis tui'),
      ('naum', 2, 1, r'ecce super montes pedes euangelizantis'), ('habacuc', 2, 4, r'iustus (autem )?(meus )?(in|ex) fide (sua|mea)? ?uiuet'), ('habacuc', 3, 2, r'in medio duorum animalium|domine,? audiui auditionem tuam'),
      ('sofonias', 3, 14, r'lauda,? filia sion'), ('ageu', 2, 7, r'ueniet desideratus cunctis gentibus'), ('ageu', 2, 9, r'magna erit (gloria )?domus istius nouissimae'),
      ('zacarias', 3, 1, r'iesum sacerdotem magnum'), ('zacarias', 9, 9, r'exsulta satis,? filia sion|ecce rex tuus (uenit|ueniet) tibi'), ('zacarias', 11, 12, r'appenderunt mercedem meam triginta argenteos'), ('zacarias', 12, 10, r'aspicient ad me,? quem (confixerunt|transfixerunt)|uidebunt in quem (transfixerunt|compunxerunt)'),
      ('zacarias', 13, 1, r'fons patens domui dauid'), ('zacarias', 13, 7, r'percute pastorem,? et dispergentur'),
      ('malaquias', 1, 11, r'ab ortu (enim )?solis usque ad occasum.{0,60}(oblatio munda|magnum (est )?nomen meum)|oblatio munda'), ('malaquias', 3, 1, r'ecce (ego )?mitto angelum meum,? (et|qui) praeparabit'), ('malaquias', 3, 20, r'orietur uobis timentibus nomen meum sol iustitiae')]
FRASES = [(G(p, c), v, rx(r)) for p, c, v, r in _F]
LITE = re.compile(r'fornication|solitudinem|sponsabo|duos dies|die tertia|sacrificium|[eę]gypto|mors tua|liberabo|toto corde|scindite|effundam|inuocauerit|invocaverit|festiuitates|festivitates|famem panis|tabernaculum dauid|tabernaculum david|in mare|ceti|piscis|niniue|ninive|beth?lehem|quid sit bonum|similis tui|euangelizantis|evangelizantis|fide|animalium|auditionem|lauda|desideratus|nouissimae|novissimae|sacerdotem magnum|filia sion|rex tuus|argenteos|confixerunt|transfixerunt|fons patens|percute pastorem|ab ortu|oblatio munda|angelum meum|sol iustitiae', re.I)
PROFETAS = r'Ose[ae]|Joel|Ioel|Amos|Abdia|Jonas|Jonae|Ionas|Ionae|Michae|Michea|Nahum|Naum|Habacuc|Abacuc|Sophoni|Aggae|Aggeus|Zachari|Malachi'
NOME = re.compile(PROFETAS + r'|[Pp]rophet')
EXPLICA = re.compile(r'(?i)hoc est\b|id est\b|quid est\b|quod (autem )?(dicit|ait|dicitur|dictum)|intellig|significat|prophetav|praedix|praedic|impletum|impleta|mystice|quid autem|quomodo ergo|ostendit|figura|sensus|c.est.à.dire|c.est-à-dire|es decir|cioè|that is\b|meaning')
_DF = {}


def versiculo(c, texto):
    if not _DF:
        df = collections.Counter()
        for cap, vs in vulgata().items():
            for v, t in vs.items():
                s = {x[:5] for x in C.norm(t) if len(x) >= 5}
                _DF.setdefault(cap, {})[v] = s
                df.update(s)
        _DF['df'] = df
    rad = {x[:5] for x in C.norm(texto) if len(x) >= 5}
    melhor = (0, 0, None)
    for v, s in _DF.get(c, {}).items():
        com = rad & s
        p = sum(1 / _DF['df'][r] ** .5 for r in com)
        if len(com) >= 2 and p > melhor[0]:
            melhor = (p, len(com), v)
    return melhor[2]


def pontos(c, texto):
    p = C.cap_vg(texto, palavras=None)
    return p.get(c, 0), max(p.values(), default=0), p
