"""Módulo comum do grupo `mod` de Isaías (não se roda sozinho): registro, citações, frases, medida do capítulo, versículo."""
import collections, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _isaias_comum as C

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


# «Isai. XI, 2», «Isa. vii», «Is. LIII», «Isaiae cap. 6», «Esai.», «Is 53,4» (nos modernos)
CIT = re.compile(r'(?<![\wÀ-ÿ])(?P<sig>(?:Isaiae|Isaiæ|Isaiam|Isaias|Isaïe|Isaie|Isaías|Isaías|Isaiah|Isaia|Isai|Isa|Esaiae|Esaiæ|Esaias|Esaiam|Esaie|Ésaïe|Esaïe|Esai|Esa|Ies)\.?|Is\.|Is(?=\s\d{1,2}\s?[,:]\s?\d)|Iz(?=\s\d))'
                 r'(?:(?<=\.)|(?=[\s,;:]))(?!\s*Bar)\s*[,;]?\s*(?:c(?:ap(?:ite|ut|itulo|\.)?|h(?:ap)?\.)\s*)?'
                 r'(?P<c>[IVXL]+(?![\wÀ-ÿ])|[ivxl]+(?![\wÀ-ÿ])|\d{1,2}(?!\d))(?:\s*[,.:]?\s*(?:v(?:ers)?\.\s*)?(?P<v>\d{1,2})(?!\d))?')


def numero(s):
    try:
        c = int(s) if s.isdigit() else C.romano(s)
    except (KeyError, ValueError):
        return None
    return c if 1 <= c <= 66 else None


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
    if c == 64 and v == 1:
        return [(63, 19), (64, None)]
    if c == 64 and v:
        return [(64, v - 1)]
    return [(c, v)]


def rx(r):
    return re.compile(r.replace('u', '[uv]').replace('i', '[ij]').replace('ae', '(?:ae|æ|e|ę)').replace(' ', r'\s*[,;:.]?\s*'), re.I)


# frases célebres do latim antigo, com (cap nosso, versículo)
_F = [(1, 3, r'cognouit bos possessorem'), (1, 18, r'si fuerint peccata uestra (ut|quasi) coccinum'), (2, 2, r'erit in nouissimis diebus praeparatus mons'), (2, 4, r'conflabunt gladios suos in uomeres'),
      (5, 1, r'uinea facta est dilecto meo'), (5, 20, r'uae qui dicitis malum bonum'), (6, 1, r'uidi dominum sedentem super solium'), (6, 3, r'sanctus,? sanctus,? sanctus dominus deus exercituum'), (6, 5, r'uae mihi,? quia tacui'), (6, 10, r'excaeca cor populi huius'),
      (7, 9, r'nisi credideritis,? non (intelligetis|permanebitis)'), (7, 14, r'ecce uirgo (concipiet|in utero)'), (8, 14, r'lapidem (autem )?offensionis et in petram scandali'), (9, 6, r'paruulus (enim )?natus est nobis'), (9, 6, r'magni consilii angelus'),
      (11, 1, r'egredietur uirga de radice iesse'), (11, 2, r'requiescet super eum spiritus (domini|dei|sapientiae)'), (11, 9, r'repleta est terra scientia domini'), (12, 3, r'haurietis aquas in gaudio'), (14, 12, r'quomodo cecidisti de caelo,? lucifer'),
      (19, 1, r'ascendet? super nubem leuem'), (22, 22, r'dabo clauem domus dauid'), (25, 8, r'praecipitabit mortem in sempiternum'), (26, 18, r'a timore tuo,? domine,? (in utero )?concepimus'), (28, 16, r'mittam in fundamentis sion lapidem'), (28, 19, r'uexatio (sola )?(intellectum dabit|dat intellectum)|uexatio dabit intellectum'),
      (29, 13, r'populus (iste|hic) labiis me honorat|appropinquat populus iste ore suo'), (30, 15, r'in silentio et in spe erit fortitudo'), (33, 17, r'regem in decore suo uidebunt'), (35, 5, r'tunc aperientur oculi caecorum'), (38, 1, r'dispone domui tuae,? quia morieris'), (38, 10, r'in dimidio dierum meorum uadam'), (38, 15, r'recogitabo tibi omnes annos meos'),
      (40, 3, r'uox clamantis in deserto'), (40, 6, r'omnis caro foenum|omnis caro fenum'), (42, 1, r'ecce (seruus meus|puer meus),? (suscipiam|quem elegi)'), (42, 3, r'calamum quassatum non conteret'), (43, 25, r'ego sum ipse qui deleo iniquitates tuas'), (45, 8, r'rorate,? caeli,? desuper'), (45, 15, r'uere tu es deus absconditus'),
      (49, 15, r'numquid obliuisci potest mulier infantem'), (49, 16, r'in manibus meis descripsi te'), (50, 6, r'corpus meum dedi percutientibus'), (52, 7, r'quam (speciosi|pulchri) (super montes )?pedes'), (53, 3, r'uirum dolorum et scientem infirmitatem'), (53, 4, r'uere languores nostros ipse tulit'), (53, 5, r'ipse autem uulneratus est propter iniquitates'), (53, 7, r'sicut ouis ad occisionem ducetur|oblatus est quia ipse uoluit'), (53, 8, r'generationem eius quis enarrabit'),
      (54, 1, r'lauda,? sterilis,? quae non paris'), (55, 1, r'omnes sitientes,? uenite ad aquas'), (55, 8, r'non enim cogitationes meae cogitationes uestrae'), (56, 7, r'domus mea domus orationis uocabitur'), (58, 1, r'clama,? ne cesses'), (58, 7, r'frange esurienti panem tuum'), (59, 1, r'non est abbreuiata manus domini'), (60, 1, r'surge,? illuminare,? (ierusalem|hierusalem)'),
      (61, 1, r'spiritus domini super me,? eo quod unxerit'), (63, 1, r'quis est iste qui uenit de edom'), (63, 3, r'torcular calcaui solus'), (64, 1, r'utinam dirumperes caelos'), (64, 4, r'oculus non uidit,? deus,? absque te'), (66, 1, r'caelum sedes mea,? terra autem scabellum'), (66, 2, r'ad quem autem respiciam,? nisi ad pauperculum'), (66, 12, r'ad ubera portabimini'), (66, 13, r'quomodo si cui mater blandiatur'), (66, 24, r'uermis eorum non morietur')]
FRASES = [(c, v, rx(r)) for c, v, r in _F]
LITE = re.compile(r'possessorem|coccinum|uomeres|vomeres|dilecto meo|malum bonum|solium|exercituum|quia tacui|cor populi|credideritis|virgo|uirgo|scandali|natus est nobis|consilii|radice|requiescet|scientia domini|aquas in gaudio|lucifer|nubem lev|nubem leu|clav|clau|praecipitabit|concepimus|fundamentis|vexatio|uexatio|labiis|silentio|decore|caecorum|morieris|dimidio dierum|recogitabo|clamantis|foenum|fenum|puer meus|servus meus|seruus meus|quassatum|deleo|rorate|absconditus|oblivisci|obliuisci|descripsi|percutientibus|pedes|dolorum|languores|vulneratus|uulneratus|occisionem|ipse voluit|ipse uoluit|enarrabit|sterilis|sitientes|cogitationes|orationis|ne cesses|esurienti|abbreviata|abbreuiata|illuminare|unxerit|edom|torcular|dirumperes|oculus non|scabellum|pauperculum|ubera|blandiatur|non morietur', re.I)
NOME = re.compile(r'Isai|Isaï|Isaí|Isa[ií]as|Esai|Ésaï|[Pp]rophet')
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
