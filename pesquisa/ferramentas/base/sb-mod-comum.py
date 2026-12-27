"""Módulo comum do grupo `mod` da Sabedoria (não se roda sozinho): registro, citações e frases da Sabedoria."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _sabedoria_comum as C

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


# «Sap. N, v» e formas vernáculas; nunca «Eccli.» (Eclesiástico: «Sapientia Iesu filii Sirach»)
CIT = re.compile(r'(?<![\wÀ-ÿ])(?:Sap(?:ient(?:iae|ia|\.)?|\.)?|Sag(?:esse|\.)|Sab(?:idur[ií]a|\.)|Sapienza|Sg)(?![a-zà-ÿ])\.?\s*,?\s*(?:c(?:ap(?:ite|ut|\.)?|h(?:ap)?\.)\s*)?'
                 r'([IVXL]+(?![a-zA-Z])|[ivxl]+(?![a-zA-Z])|\d{1,2}(?!\d))(?:\s*[,.:]?\s*(\d{1,2})(?!\d))?')
# «Sapientia 3» sem vírgula pode ser nota; «Eccli. Sap.» e «Sirach» são o outro livro
ECCLI = re.compile(r'(Eccli|Ecclus|Sirach|Ecclesiastic\w*)\W{0,4}$')


def citacoes(t):
    """[(cap, v|None, i, j, texto da citação)]"""
    out = []
    for m in CIT.finditer(t):
        if ECCLI.search(t[max(0, m.start() - 20):m.start()]):
            continue
        s = m.group(1)
        try:
            c = int(s) if s.isdigit() else C.romano(s)
        except (KeyError, ValueError):
            continue
        if 1 <= c <= 19:
            out.append((c, int(m.group(2)) if m.group(2) else None, m.start(), m.end(), ' '.join(m.group(0).split())))
    return out


# frases célebres da Vulgata (e variantes do latim velho)
_F = [(1, 1, r'diligite iustitiam,? qui iudicatis'), (1, 4, r'in mal[eiuo]+lam animam non (intr|in)\w+ sapientia'), (1, 7, r'spiritus domini (re|im)pleuit orbem'), (1, 11, r'os (autem )?quod mentitur,? occidit'), (1, 13, r'deus mortem non fecit'),
      (2, 12, r'circumueniamus (ergo )?iustum|alligemus iustum'), (2, 20, r'morte turpissima condemnemus'), (2, 23, r'creauit hominem inexterminabilem'), (2, 24, r'inuidia (autem )?diaboli mors'),
      (3, 1, r'iustorum (autem )?animae in manu dei'), (3, 6, r'aurum in fornace probauit'), (4, 8, r'senectus (enim )?uenerabilis est,? non diuturna'), (4, 11, r'raptus est,? ne malitia mutaret'), (4, 13, r'consummatus in breui'),
      (5, 6, r'errauimus a uia ueritatis'), (5, 8, r'quid nobis profuit superbia'), (6, 7, r'exiguo (enim )?conceditur misericordia'), (6, 6, r'potentes (autem )?potenter tormenta'),
      (7, 7, r'optaui,? et datus est mihi sensus'), (7, 26, r'candor (est )?(enim )?lucis aeternae|speculum sine macula'), (7, 30, r'sapientiam (autem )?non (uincit|uincet) malitia'),
      (8, 1, r'(attingit|pertendit|adtingit) (enim )?a fine usque ad finem'), (8, 2, r'hanc amaui et exquisiui'), (8, 7, r'sobrietatem (enim )?et prudentiam docet|temperantiam (enim )?et prudentiam docet'), (8, 21, r'non (possem|posse|possum) esse continens|nemo (potest )?(esse )?(potest )?continens'),
      (9, 14, r'cogitationes (enim )?mortalium timidae'), (9, 15, r'corpus (enim )?quod corrumpitur,? aggrauat'), (11, 17, r'per quae (quis )?peccat,? (quis )?per haec (et )?(punitur|torquetur)'),
      (11, 21, r'in mensura,? (et )?numero,? et pondere'), (11, 25, r'nihil odisti (eorum )?quae fecisti'), (12, 1, r'quam bonus et suauis est,? domine,? spiritus'), (12, 18, r'cum tranquillitate iudicas'),
      (13, 1, r'uani (autem )?sunt omnes homines,? in quibus non subest'), (13, 5, r'(a|ex) magnitudine (enim )?(speciei|pulchritudinis) et creaturae'), (14, 7, r'benedictum (est )?(enim )?lignum,? per quod fit iustitia'),
      (15, 3, r'nosse (enim )?te,? consummata iustitia'), (16, 12, r'neque herba,? neque malagma'), (16, 20, r'omne delectamentum in se habentem'), (18, 14, r'(cum )?(enim )?quietum silentium (contineret|tenerent)|dum medium silentium')]
FRASES = [(c, v, re.compile(r.replace('u', '[uv]').replace('[uv][uv]', '[uv]{2}').replace('i', '[ij]').replace('ae', '(?:ae|æ|e|ę)').replace(' ', r'\s*[,;:]?\s*'), re.I)) for c, v, r in _F]
