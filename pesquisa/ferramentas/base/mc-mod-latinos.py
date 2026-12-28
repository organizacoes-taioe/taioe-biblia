#!/usr/bin/env python3
"""Passagens latinas (Padres) que comentam Marcos, fora dos comentários, sermões e tratados cortados inteiros: varredura do
Corpus Corporum em cache por sigla («Marc. VII, 31»), com o texto da Vulgata retomado e explicado. Teto 6 por autor e capítulo.

    systemd-run ... python3 -I -X utf8 pesquisa/ferramentas/base/mc-mod-latinos.py varrer K N
    systemd-run ... mc-mod-latinos.py gravar
"""
import collections, glob, importlib, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _marcos_comum as C
import _mateus_comum as MT
import _lucas_comum as LU
M = importlib.import_module('mc-mod-comum')

# comentários aos Evangelhos e coleções cortadas por mc-mod-sermoes.py
FORA = {6965, 7304, 7323, 7324, 7325, 8469, 8470, 8471, 8472, 7597, 8509, 8053, 11214}
BIBLIA = re.compile(r'^(Liber |Biblia|Epistola (Pauli|Petri|Joannis|Judae|Jacobi))')
COMENT = re.compile(r'(?i)(in|super) .{0,30}(evangeli.{0,30}(joan|ioan|matth|marc|luc)|matthae|lucam|marcum)|in joannem|homiliae in lucam')
TMP = os.path.join(C.CACHE, 'modernos')
ARQ = {}
for f in sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '**', 'cc_*.txt'), recursive=True)):
    m = re.search(r'cc_(\d+)\.txt$', f)
    if m:
        ARQ.setdefault(int(m.group(1)), f)
GRUPOS = {'agostinho': 'Santo Agostinho (354–430)', 'ambrosio': 'Santo Ambrósio (c. 340–397)', 'jeronimo': 'São Jerônimo (c. 347–420), fora do comentário',
          'gregorio-magno': 'São Gregório Magno (c. 540–604)', 'hilario': 'Santo Hilário de Poitiers (c. 310–367)', 'leao': 'São Leão Magno (m. 461)', 'cipriano': 'São Cipriano de Cartago (m. 258)', 'tertuliano': 'Tertuliano (c. 160–c. 225)',
          'bernardo': 'São Bernardo de Claraval (1090–1153)', 'padres': 'Outros Padres latinos (vários)'}
TETO = 8


def grupo(autor):
    for pref, g in (('Augustinus', 'agostinho'), ('Ambrosius Mediolanensis', 'ambrosio'), ('Hieronymus', 'jeronimo'), ('Cyprianus', 'cipriano'), ('Tertullianus', 'tertuliano'), ('Hilarius Pictav', 'hilario'), ('Leo I', 'leao'), ('Bernardus Claraev', 'bernardo')):
        if autor.startswith(pref):
            return g
    if re.match(r'Gregorius I(\s+(Magnus|PP)|$)', autor):
        return 'gregorio-magno'
    if autor.startswith(('Maximus Taurinensis', 'Petrus Chrysologus', 'Fulgentius', 'Caesarius', 'Cassiodorus', 'Beda', 'Zeno', 'Eucherius', 'Prosper', 'Joannes Cassianus', 'Isidorus Hisp', 'Chromatius', 'Gaudentius')):
        return 'padres'
    return None


CIT = re.compile(r'(?<![\wÀ-ÿ])(?:Marci|Marcum|Marcus|Marc|Mc|Mr)\b\.?\s*[,;]?\s*(?:c(?:ap(?:ite|ut|itulo|\.)?)\s*)?'
                 r'(?P<c>[IVXL]+(?![\wÀ-ÿ])|[ivxl]+(?![\wÀ-ÿ])|\d{1,2}(?!\d))(?:\s*[,.:]?\s*(?:v(?:ers)?\.\s*)?(?P<v>\d{1,2})(?!\d))?')
NOTA = re.compile(r'^\s*(_{5,}|\d+: \()')
EXPLICA = re.compile(r'(?i)hoc est\b|id est\b|quid est\b|quod (autem )?(dicit|ait|dicitur|dictum)|intellig|significat|quid autem|quomodo ergo|ostendit|figura|sensus|mystice|exponend|quaeritur')


def citacoes(t):
    out = []
    for m in CIT.finditer(t):
        s = m.group('c')
        try:
            c = int(s) if s.isdigit() else C.romano(s)
        except KeyError:
            continue
        if 1 <= c <= 16:
            out.append((c, int(m.group('v')) if m.group('v') else None, m.start(), m.end(), ' '.join(m.group(0).split())))
    return out


_VV = {}


def versiculo(c, texto):
    if not _VV:
        df = collections.Counter()
        for cap, vs in C.vulgata().items():
            for v, t in vs.items():
                s = {x[:5] for x in C.norm(t) if len(x) >= 5}
                _VV.setdefault(cap, {})[v] = s
                df.update(s)
        _VV['df'] = df
    rad = {x[:5] for x in C.norm(texto) if len(x) >= 5}
    melhor = (0, None)
    for v, s in _VV.get(c, {}).items():
        com = rad & s
        p = sum(1 / _VV['df'][r] ** .5 for r in com)
        if len(com) >= 2 and p > melhor[0]:
            melhor = (p, v)
    return melhor[1]


MARCA = re.compile(r'\b(quid|id est|hoc est|scilicet|uidelicet|intellig\w*|significa\w*|designa\w*|appella\w*|uocat|ostendi\w*|insinua\w*|nisi|quia|quasi)\b')
COMUM = set('domin dicit eius eorum meum meam tuum tuam suum suam quia quam quod enim autem sicut omnis omnes super erunt fuit est sunt populu israe terra dicen facie'.split())
G3 = {}
for c_, t_ in C.vulgata_antiga().items():
    w_ = C.norm(t_)
    G3[c_] = {tuple(w_[i:i + 3]) for i in range(len(w_) - 2)}


def comenta(c, txt):
    w = C.norm(txt)
    g3 = G3.get(c, set())
    pos = [i for i in range(len(w) - 2) if tuple(w[i:i + 3]) in g3]
    if not pos:
        return False
    grupos = [[pos[0]]]
    for i in pos[1:]:
        if i - grupos[-1][-1] <= 6:
            grupos[-1].append(i)
        else:
            grupos.append([i])
    for gr in grupos:
        if len(gr) < 2:
            continue
        cit = {x[:5] for x in w[gr[0]:gr[-1] + 3] if len(x) >= 4} - COMUM
        dep = w[gr[-1] + 3:gr[-1] + 123]
        # o que vem depois não pode ser só a continuação da citação
        livres = [x for k, x in enumerate(dep) if gr[-1] + 3 + k not in set(pos)]
        if len(livres) < 25:
            continue
        retoma = len(cit & {x[:5] for x in livres})
        marcas = len(MARCA.findall(' '.join(livres[:70])))
        if retoma >= 3 or (retoma >= 2 and marcas >= 1) or (retoma >= 1 and marcas >= 3):
            return True
    return False


def recorte(L, a, b, i, limite=2200):
    if sum(len(x) + 1 for x in L[a:b + 1]) <= limite:
        return a, b
    x, y, soma = i, i, len(L[i])
    while soma < limite and (x > a or y < b):
        if x > a:
            x -= 1; soma += len(L[x]) + 1
        if y < b and soma < limite:
            y += 1; soma += len(L[y]) + 1
    return x, y


def varrer(idno, f, achados):
    with open(f, encoding='utf-8', errors='replace') as fh:
        cab = fh.read(900).split('\n')
    if len(cab) < 5 or cab[3].startswith('Stack'):
        return
    autor, obra = cab[3].strip(), cab[4].strip()
    g = grupo(autor)
    if not g or BIBLIA.match(obra) or COMENT.search(obra):
        return
    t = C.ler(f)
    pl = 'Patrologia Latina' in t[:300]
    L = C.cc_limpo(t).split('\n')
    pular = set()
    if idno == 7334:   # sermões 51–94 já inteiros
        a = next(i for i, l in enumerate(L) if re.match(r'^\s*SERMO XCV ?\.', l))
        b = next(i for i, l in enumerate(L) if re.match(r'^\s*SERMO XCVIII ?\.', l))
        pular = range(a, b)
    n, i = len(L), 0
    while i < n:
        if not L[i].strip():
            i += 1; continue
        j = i
        while j + 1 < n and L[j + 1].strip():
            j += 1
        a, b, i = i, j, j + 1
        if a in pular:
            continue
        blk = L[a:b + 1]
        cru = '\n'.join(blk)
        if len(cru) < 200 or NOTA.match(blk[0]):
            continue
        txt = re.sub(r'\s+', ' ', re.sub(r'\[col\. \w+\]', ' ', cru)).strip()
        notas = []
        k2 = b + 1
        while k2 < n and not L[k2].strip():
            k2 += 1
        if k2 < n and NOTA.match(L[k2]):
            k3 = k2
            while k3 + 1 < n and L[k3 + 1].strip():
                k3 += 1
            notas = L[k2:k3 + 1]
        cand = {}
        if 'Marc' in txt or 'Mc' in txt:
            for c, v, p, q, nome in citacoes(txt):
                cand.setdefault(c, (v, nome, p, q))
        for nl in notas:
            mn = re.match(r'^\s*(\d+): \(', nl)
            if not mn or 'Marc' not in nl:
                continue
            q = txt.find(f'[{mn.group(1)}]')
            if q >= 0:
                for c, v, _, _, nome in citacoes(nl):
                    cand.setdefault(c, (v, nome + ' (nota de Migne)', q, q))
        for c, (v, nome, p, q) in cand.items():
            janela = txt[max(0, p - 600):q + 600]
            pts = C.cap_vg(janela, palavras=None)
            pc, mx = pts.get(c, 0), max(pts.values(), default=0)
            explica = len(EXPLICA.findall(janela))
            outro = max(max(MT.cap_vg(janela, palavras=None).values(), default=0), max(LU.cap_vg(janela, palavras=None).values(), default=0))
            trata = pc >= 3 and pc >= mx and pc >= outro and explica >= 1 and (explica >= 2 or comenta(c, txt[max(0, p - 500):p + 2500]))
            seg = ''
            if trata:
                x, y = recorte(L, a, b, a)
                seg = C.cortar(L, x, y + 1)
                if len(seg) > 2600:
                    ini = max(0, int(len(seg) * p / max(1, len(txt))) - 900)
                    seg = ('[…] ' if ini else '') + seg[ini:ini + 2400] + ' […]'
                if C.cap_vg(seg, palavras=None).get(c, 0) < 2:
                    trata = False
                    seg = ''
            achados.append(dict(g=g, c=c, v=v or versiculo(c, janela), via='«%s»' % nome, autor=autor, obra=obra, col=C.ultima_col(L, a), idno=idno, txt=seg, pl=pl,
                                trata=trata, score=min(pc, 25) + 3 * min(explica, 4), chave=re.sub(r'\W+', '', janela)[100:300]))


if sys.argv[1] == 'varrer':
    k, N = int(sys.argv[2]), int(sys.argv[3])
    ach = []
    itens = [(i, f) for i, f in sorted(ARQ.items()) if i not in FORA]
    for z, (idno, f) in enumerate(itens):
        if z % N == k:
            varrer(idno, f, ach)
    os.makedirs(TMP, exist_ok=True)
    json.dump(ach, open(os.path.join(TMP, f'latinos-{k}.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print(len(ach), sum(x['trata'] for x in ach))
else:
    ach = []
    for f in sorted(glob.glob(os.path.join(TMP, 'latinos-[0-9].json'))):
        ach += json.load(open(f, encoding='utf-8'))
    por = collections.defaultdict(list)
    for x in ach:
        por[(x['g'], x['c'])].append(x)
    contagem = collections.defaultdict(dict)
    vistos = set()
    for g, autor in GRUPOS.items():
        for c in C.CAPS:
            itens = sorted(por.get((g, c), []), key=lambda x: (not x['trata'], -x['score'], x['idno']))
            sel, resto, obras, autores = [], [], collections.Counter(), collections.Counter()
            for x in itens:
                ch = (c, x['chave'])
                if ch in vistos:
                    continue
                if x['trata'] and len(sel) < TETO and obras[x['idno']] < 2 and (g != 'padres' or autores[x['autor']] < 2):
                    sel.append(x); obras[x['idno']] += 1; autores[x['autor']] += 1; vistos.add(ch)
                else:
                    resto.append(x)
            resto.sort(key=lambda x: (not x['trata'], -x['score']))
            for x in resto[:3]:
                C.pista(c, 'mod-latinos', f'{x["autor"]}, {x["obra"]}, col. {x["col"]} (cc {x["idno"]}): {x["via"]}' + (f' (v. {x["v"]})' if x['v'] else ''))
            if len(resto) > 3:
                C.pista(c, 'mod-latinos', f'{autor}: mais {len(resto) - 3} lugar(es) que citam ou tratam Mc {c}, fora do teto.')
            if not sel:
                continue
            sel.sort(key=lambda x: (x['v'] or 99, x['autor'], x['obra']))
            partes = [f'**[{x["autor"]}, {x["obra"]}, {"PL " if x["pl"] else ""}col. {x["col"]} (cc {x["idno"]}); Mc {c}' + (f',{x["v"]}' if x['v'] else '') + f'; achado por {x["via"]}]**\n\n' + x['txt'] for x in sel]
            C.gravar(c, f'{g}-passagens', f'{autor}: passagens sobre Marcos {c}',
                     {'Autor': autor, 'Obra': 'passagens em: ' + '; '.join(sorted({x['obra'] for x in sel}))[:600], 'Passagem': f'Mc {c}; {len(sel)} trecho(s)', 'Edição': 'Patrologia Latina e outras (texto do Corpus Corporum; colunas no rótulo)',
                      'Fonte': 'https://mlat.uzh.ch/ : idno ' + ', '.join(map(str, sorted({x['idno'] for x in sel}))), 'Cobre': f'só os parágrafos que tratam de Mc {c} (corte APROXIMADO)', 'Oriental': 'não', 'Língua': 'latim'},
                     '\n\n'.join(partes), nota='Escolha por máquina: capítulo pela sigla e pelo texto citado (Vulgata antiga); versículo do rótulo é o mais provável. Alguns trechos podem só citar. Obras espúrias aparecem com o nome que têm na PL.')
            contagem[g][c] = len(sel)
    C.gravar_extras('mod-latinos')
    C.finalizar()
    for g in GRUPOS:
        M.registrar(f'mc-mod-latinos:{g}', GRUPOS[g] + ' (passagens)', list(contagem[g]), f'{sum(contagem[g].values())} trechos; escolha e corte por máquina', len(contagem[g]))
    print({g: (len(v), sum(v.values())) for g, v in contagem.items()}, len(ach))
