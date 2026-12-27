"""Módulo comum do grupo `mod` do Cântico (não se roda sozinho): registro de progresso e achados."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _cantico_comum as C

REL = os.path.join(C.CACHE, 'relatorios')


def registrar(script, obra, caps, problemas, arquivos=None):
    os.makedirs(REL, exist_ok=True)
    p = os.path.join(REL, 'achados-mod.json')
    L = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []
    L = [x for x in L if x.get('script') != script]
    L.append({'script': script, 'obra': obra, 'caps': sorted(caps), 'arquivos': len(caps) if arquivos is None else arquivos, 'problemas': problemas})
    json.dump(L, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    q = os.path.join(REL, 'progresso-mod.md')
    ls = open(q, encoding='utf-8').read().split('\n') if os.path.exists(q) else []
    ls = [x for x in ls if x and not x.startswith(f'- {script}:')]
    ls.append(f'- {script}: caps {sorted(caps)}; {problemas}')
    open(q, 'w', encoding='utf-8').write('\n'.join(ls) + '\n')


# ---------------------------------------------------------------- citações (numeração da Vulgata antiga → a nossa)
def nosso(c, v):
    """(cap, v) da Vulgata antiga → (cap, v) nosso. v pode ser None."""
    if v is None:
        return c, None
    if c == 1:
        return 1, v + 1
    if c == 5 and v >= 17:
        return 6, v - 16
    if c == 6:
        return (7, 1) if v >= 12 else (6, v + 1)
    if c == 7:
        return 7, v + 1
    return c, v


# «Cant. II, 4», «Cant. cant. 2, 4», «Cantic. i. 3», «Cantar 8», «Cantares, cap. 2», «Cantique, chap. II»
CIT = re.compile(r'(?<![\wÀ-ÿ])(?:(?:Cant(?:icum|ic)?\.?\s*(?:[Cc]ant(?:icorum|ic)?\.?)?)|Cant(?:ica|iques?|ar(?:es)?|\.)(?:\s+(?:[Cc]antic\w*|des [Cc]antiques))?)(?![a-zà-ÿ])'
                 r'\s*[,.]?\s*\(?\s*(?:(?P<mod>Ct)\s*)?(?:(?:cap|cp|chap|c)\.?\s*)?\b(VIII|VII|VI|IV|V|III|II|I|viij|vij|viii|vii|vi|iv|v|iii|ij|ii|i|[1-8])\b(?![’\'])'
                 r'(?:\s*[,.:;]?\s*(?:[Vv]{1,2}\.?\s*)?(\d{1,2}))?')


def citacoes(t):
    """[(cap, v, início, fim, texto da citação)] já na numeração nossa."""
    out = []
    for m in CIT.finditer(t):
        s = m.group(2)
        c = int(s) if s.isdigit() else C.romano(s.replace('j', 'i').replace('J', 'I'))
        v = int(m.group(3)) if m.group(3) else None
        if v is not None and v > 17:
            v = None
        if not m.group('mod'):
            c, v = nosso(c, v)
        if 1 <= c <= 8:
            out.append((c, v, m.start(), m.end(), ' '.join(m.group(0).split())))
    return out


# frases célebres (latim normalizado em minúsculas, u/v tal como vier)
FRASES = [(1, 2, r'[ou]sculetur me osculo'), (1, 3, r'trahe me,? post te'), (1, 3, r'oleum effusum nomen tuum'), (1, 4, r'introduxit me rex in (cellaria|cellam [uv]inariam)'), (1, 5, r'nigra sum,? sed (formosa|speciosa)'),
          (1, 7, r'si ignoras te'), (1, 7, r'indica mihi,? quem diligit anima mea'), (2, 1, r'ego flos campi'), (2, 2, r'sicut lilium inter spinas'), (2, 4, r'ordina[uv]it in me c?h?aritatem|ordinate in me c?h?aritatem'),
          (2, 5, r'[uv]ulnerata c?h?aritate|fulcite me floribus|amore langueo'), (2, 6, r'lae[uv]a ejus sub capite meo|lae[uv]a eius sub capite meo'), (2, 8, r'saliens in montibus'), (2, 11, r'jam enim hiems transiit|iam enim hiems transiit'),
          (2, 15, r'capite nobis [uv]ulpes'), (2, 16, r'dilectus meus mihi,? et ego illi'), (3, 1, r'in lectulo meo per noctes'), (3, 4, r'tenui eum,? nec dimittam'), (3, 6, r'quae est ista quae ascendit (per|de) deserto?um?'),
          (3, 11, r'(egredimini|[uv]idete),? filiae (sion|jerusalem),? (et )?[uv]idete regem'), (4, 7, r'tota pulchra es'), (4, 8, r'[uv]eni de libano'), (4, 9, r'[uv]ulnerasti cor meum'), (4, 12, r'hortus conclusus'),
          (4, 16, r'surge,? aquilo'), (5, 2, r'ego dormio,? (et|sed) cor meum [uv]igilat'), (5, 3, r'expoliavi me tunica mea|exui me tunicam? meam?'), (5, 6, r'anima mea liquefacta est'), (5, 10, r'dilectus meus candidus et rubicundus'),
          (5, 16, r'totus desiderabilis'), (6, 3, r'terribilis ut castrorum acies ordinata'), (6, 9, r'una est columba mea'), (6, 10, r'quae est ista,? quae progreditur'), (7, 1, r're[uv]ertere,? re[uv]ertere,? su(la|na)m(it|)is'),
          (7, 7, r'quam pulchra es et quam decora'), (8, 3, r'lae[uv]a ejus sub capite meo,? et dextera'), (8, 5, r'quae est ista quae ascendit de deserto,? deliciis affluens|sub arbore malo'), (8, 6, r'fortis est ut mors dilectio|pone me ut signaculum'), (8, 7, r'aquae multae non potuerunt')]
RFRASES = [(c, v, re.compile(r.replace(' ', r'\s*[,;:]?\s*'))) for c, v, r in FRASES]
