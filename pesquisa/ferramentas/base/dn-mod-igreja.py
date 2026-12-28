"""Papas e Magistério (citação curta), Catecismo, liturgia e São Josemaria sobre Jeremias.

    python3 -I -X utf8 pesquisa/ferramentas/base/dn-mod-igreja.py baixar     # audiências de João Paulo II e 3 documentos; repetir até «faltam 0»
    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/dn-mod-igreja.py

Audiências (cânticos de Jeremias nas Laudes, 2001–2003), de
vatican.va; mais os documentos de outros livros já em cache, o Catecismo (pt), as tabelas de Felix Just e o escriva.org.
"""
import collections, concurrent.futures as fut, datetime, glob, html, importlib.util, json, os, re, sys, time, urllib.request
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _daniel_comum as C
C.CAPS = list(range(1, 15))
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'dn-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
CA = os.path.join(C.RAIZ, 'cache')
NOVOS = os.path.join(C.CACHE, 'modernos', 'papas')
BASE = 'https://www.vatican.va/content/john-paul-ii/'
DOCS = {}


def alvo():
    T = dict(DOCS)
    for y in list(range(1987, 1991)) + list(range(2001, 2004)):
        for f in glob.glob(os.path.join(CA, '*', 'modernos*', 'papas', f'jp2-{y}*.html')):
            d = os.path.basename(f)[4:-5]
            T[f'jp2-{d}'] = f"https://www.vatican.va/content/john-paul-ii/{'it' if y < 2000 else 'pt'}/audiences/{y}/documents/hf_jp-ii_aud_{d}.html"
    return T


def limpo(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'(?i)<br\s*/?>', ' ', h)))).strip()


def decod(p):
    b = open(p, 'rb').read()
    h = b.decode('utf-8', 'replace')
    return b.decode('latin-1') if h.count('\ufffd') > 30 else h


# ---------- Papas e Magistério (citação curta: até 3 frases)
REF = re.compile(r'(?<![\wÀ-ÿ])(?:Dn|Dan|Daniel|Daniele)\.?\s*(\d{1,2})\s*[,.:]\s*(\d{1,3}(?:\s*[-–]\s*\d{1,3})?)')
CANT = re.compile(r'(?i)c[âa]ntico|cantico|canticle')
FALA = re.compile(r'(?i)daniel|profeta|prophet|c[âa]ntico|filho do homem|ressurrei|tr[êe]s jovens|susana|miguel')


def frases(p, m_ini):
    """Até três frases em volta da posição m_ini."""
    fs = re.split(r'(?<=[.!?»])\s+(?=[A-ZÀ-Ý«“"0-9])', p)
    pos, k = 0, 0
    for k, f in enumerate(fs):
        pos += len(f) + 1
        if pos > m_ini:
            break
    a = max(0, k - 1)
    return ' '.join(fs[a:a + 3])[:700]


achados = collections.defaultdict(list)
fontes = sorted(glob.glob(os.path.join(NOVOS, '*.html'))) + sorted(glob.glob(os.path.join(CA, '*', 'modernos*', 'papas', '*'))) + sorted(glob.glob(os.path.join(CA, '*', 'modernos*', 'vat', '**', '*.htm*'), recursive=True))
vistos, lidos, nomes = set(), 0, set()
for f in fontes:
    b = os.path.basename(f)
    if os.path.isdir(f) or 'htm' not in b or 'denz' in f or 'trento' in f or b.startswith('cic') or b.endswith('_po.html') or b in nomes:
        continue
    nomes.add(b)
    h = re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', decod(f))
    if not REF.search(html.unescape(re.sub(r'<[^>]+>', '', h))):
        continue
    lidos += 1
    tit = limpo(' '.join(re.findall(r'(?is)<title>(.*?)</title>', h)[:1])) or b
    m = re.search(r'<link rel="canonical" href="([^"]+)"', h)
    u = alvo().get(b[:-5]) or (m.group(1) if m else 'cache/' + os.path.relpath(f, CA))
    if u.startswith('/'):
        u = 'https://www.vatican.va' + u
    ps = [limpo(p) for p in re.findall(r'(?is)<p[^>]*>(.*?)</p>', h)]
    notas = {}
    for p in ps:
        m = re.match(r'^\[?\(?(\d+)\)?\]?', p)
        if m and len(p) < 400 and REF.search(p):
            notas[m.group(1)] = p
    # catequese sobre um cântico de Daniel
    cant = None
    if b.startswith('jp2-20'):
        cab, tudo = ' '.join(ps[:14]), ' '.join(ps)
        cont = collections.Counter(int(m.group(1)) for m in REF.finditer(tudo))
        top = cont.most_common(1)
        fixo = None   # conferidas pelo conteúdo: citam o capítulo só uma vez ou nenhuma
        if fixo:
            top = [(fixo, 2)]
        if top and top[0][1] >= 2 and re.search(r'(?i)c[âa]ntico|\bhino\b', cab) and re.search(r'Daniel|Dan |Dn ', cab):
            cant = top[0][0]
            corpo = [p for p in ps if len(p) > 200 and not p.startswith('×')]
            refs_c = ', '.join(dict.fromkeys(m.group(0) for m in REF.finditer(tudo) if int(m.group(1)) == cant))[:120]
            if corpo:
                achados[cant].append((0, f'João Paulo II, audiência geral, {tit} (catequese sobre um cântico de Daniel: {refs_c})', u, frases(corpo[0], 0)))
    for p in ps:
        if len(p) < 80 or re.match(r'^\[\d+\]', p):
            continue
        refs = [(int(m.group(1)), m.group(0), m.start()) for m in REF.finditer(p)]
        for mm in re.finditer(r'\[(\d+)\]|\((\d+)\)', p):
            k = mm.group(1) or mm.group(2)
            if k in notas:
                refs += [(int(m.group(1)), m.group(0) + ' [nota]', mm.start()) for m in REF.finditer(notas[k])]
        por_c = collections.Counter(c for c, _, _ in refs)
        for c, r, i in refs:
            if not 1 <= c <= 14 or (c, p[:150]) in vistos or c == cant:
                continue
            vistos.add((c, p[:150]))
            trata = bool(FALA.search(p[max(0, i - 350):i + 150])) or (por_c[c] >= 2 and "[nota]" not in r)
            prio = 1 if re.search(r'pastores|veritatis|dominum-et|salvifici|redemptoris-mater|verbum-domini|spe-salvi|deus-caritas', b) else 2 if b.startswith(('jp2-', 'b16-')) else 3
            if trata:
                achados[c].append((prio, f'{tit} ({r})', u, frases(p, i)))
            else:
                C.pista(c, 'mod-papas', f'{tit} ({r}), só cita — {u}')
for c in C.CAPS:
    if not achados[c]:
        C.ausente(c, 'mod-papas', f'Papas: nenhum parágrafo que trate de Dn {c} nos documentos vistos (não é varredura completa do magistério).')
        continue
    por, partes, us = collections.Counter(), [], set()
    for pr, tit, u, p in sorted(achados[c], key=lambda x: (x[0], '/pt/' not in x[2], x[2])):
        por[u] += 1
        if por[u] <= 2 and len(partes) < 12:
            partes.append(f'**{tit}** — {u}\n\n«{p}»'); us.add(u)
        else:
            C.pista(c, 'mod-papas', f'{tit} — {u}')
    C.gravar(c, 'papas-sobre-daniel', f'Papas e Magistério: sobre Daniel {c}',
             {'Autor': 'Papas e Magistério (ver cada trecho)', 'Obra': 'encíclicas, cartas, exortações, audiências', 'Passagem': f'Dn {c}; {len(partes)} trecho(s)', 'Edição': 'vatican.va',
              'Fonte': ' ; '.join(sorted(us))[:1500], 'Cobre': 'só citação curta (até três frases) e o link', 'Oriental': 'não', 'Língua': 'pt / outras'},
             '\n\n'.join(partes), nota='Direitos autorais (LEV): só citação curta. O texto inteiro está no endereço.')
C.gravar_extras('mod-papas')
C.finalizar()
M.registrar('dn-mod-igreja:papas', 'Magistério e Papas', [c for c in C.CAPS if achados[c]], f'{lidos} documentos citam Daniel; João Paulo II 1987–1990 (it) e 2001–2003 (pt), DeV, Salvifici doloris, Redemptoris Mater; Bento XVI: audiências, homilias e Angelus de dezembro e janeiro, Verbum Domini, Spe salvi, Deus caritas est')
print('papas', lidos, {c: len(achados[c]) for c in C.CAPS if achados[c]})
C._ESCRITOS.clear(); C._extras.clear()

# ---------- Catecismo (pt)
CIC = 'https://www.vatican.va/archive/cathechism_po/index_new/'
txt = collections.defaultdict(list)
pags = {}
for f in glob.glob(os.path.join(CA, '**', '*_po.html'), recursive=True):
    pags.setdefault(os.path.basename(f), f)
for nome, f in sorted(pags.items()):
    for p in re.findall(r'(?is)<p[^>]*>(.*?)</p>', decod(f)):
        t = limpo(p)
        num = re.match(r'^(\d{1,4})\.', t)
        for m in re.finditer(r'(?<![\wÀ-ÿ])Dn\s*(\d{1,2})\s*,\s*[\d\-–.]+', t):
            c = int(m.group(1))
            if 1 <= c <= 14:
                txt[c].append((num.group(1) if num else None, m.group(0), nome, t, m.start()))
destaque = {'440', '664', '992', '998', '2585'}
for c in C.CAPS:
    if not txt[c]:
        C.ausente(c, 'mod-catecismo', f'Catecismo: nenhuma referência «Dn {c}» no corpo das páginas pt em cache ({len(pags)} páginas; as notas de rodapé à parte podem faltar).')
        continue
    partes, pgs, feitos = [], set(), set()
    for num, ref, pg, t, i in sorted(txt[c], key=lambda x: (x[0] not in destaque, not FALA.search(x[3]), int(x[0] or 9999))):
        if (num, t[:80]) in feitos:
            continue
        feitos.add((num, t[:80]))
        if (FALA.search(t) or num in destaque) and len(partes) < 12:
            partes.append(f'**Catecismo{" n.º " + num if num else ""} ({ref})** — {CIC}{pg}\n\n«{frases(t, i)}»'); pgs.add(pg)
        else:
            C.pista(c, 'mod-catecismo', f'Catecismo{" n.º " + num if num else ""} cita {ref} — {CIC}{pg}')
    if partes:
        C.gravar(c, 'catecismo-sobre-daniel', f'Catecismo da Igreja Católica: Daniel {c}',
                 {'Autor': 'Catecismo da Igreja Católica', 'Obra': 'Catecismo (1992/1997), português', 'Passagem': f'Dn {c}; {len(partes)} número(s)', 'Edição': 'vatican.va', 'Fonte': ' ; '.join(CIC + p for p in sorted(pgs)),
                  'Cobre': 'citação curta dos números que tratam do texto', 'Oriental': 'não', 'Língua': 'pt'}, '\n\n'.join(partes), nota='Direitos autorais (LEV): só citação curta.')
C.gravar_extras('mod-catecismo')
C.finalizar()
M.registrar('dn-mod-igreja:catecismo', 'Catecismo', [c for c in C.CAPS if txt[c]], f'{len(pags)} páginas pt em cache')
print('cic', len(pags), {c: len(txt[c]) for c in C.CAPS if txt[c]})
C._ESCRITOS.clear(); C._extras.clear()

# ---------- Liturgia
L_DIR = os.path.join(CA, 'neemias', 'modernos', 'liturgia')
S_DIR = os.path.join(CA, '1reis', 'modernos', 'liturgia')
REFQ = re.compile(r'^(?:Dan|Dn|Daniel)\b\.?\s*(\d.*)$')
V = C.vulgata()


def versos(ref):
    cap, out = None, []
    for seg in re.split(r'[;,+]|\band\b', ref):
        seg = seg.strip()
        m = re.match(r'^(?:(\d+):)?(\d+)[a-z]*(?:\s*[—–-]+\s*(?:(\d+):)?(\d+)[a-z]*)?', seg)
        if not m:
            continue
        cap = int(m.group(1)) if m.group(1) else cap
        a = int(m.group(2))
        if cap not in V:
            continue
        if m.group(3):
            c2 = int(m.group(3))
            out += [(cap, v) for v in sorted(V[cap]) if v >= a] + [(c2, v) for v in range(1, int(m.group(4)) + 1)]
            cap = c2
        else:
            out += [(cap, v) for v in range(a, int(m.group(4) or a) + 1)]
    return out


def tabela(p):
    for m in re.finditer(r'<tr[^>]*>(.*?)</tr>', C.ler(p), re.S | re.I):
        yield [limpo(x) for x in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', m.group(1), re.S | re.I)]


reg = collections.defaultdict(list)


def por(ref, rot):
    m = REFQ.match(ref)
    d = collections.OrderedDict()
    for c, v in versos(m.group(1)):
        if c in V and v in V[c]:
            d.setdefault(c, []).append(f'{c},{v} {V[c][v]}')
    for c, t in d.items():
        reg[c].append((rot, ref, t))


nomes = []
for d in (L_DIR, S_DIR):
    nomes += [p for p in glob.glob(os.path.join(d, 'Index*.htm*'))]
feitos = set()
for p in nomes:
    if os.path.basename(p) in feitos:
        continue
    feitos.add(os.path.basename(p))
    for r in tabela(p):
        for k, cel in enumerate(r):
            if REFQ.match(cel):
                por(cel, f'Lecionário ({os.path.basename(p)}): ' + ' | '.join(x for j, x in enumerate(r) if j != k))
                break
p = os.path.join(L_DIR, 'OfficeOfReadings-Biblical-Index.html')
Ls = [l.strip() for l in html.unescape(re.sub(r'<[^>]+>', '\n', C.ler(p))).split('\n') if l.strip()]
for i, l in enumerate(Ls):
    if REFQ.match(l) and i + 1 < len(Ls):
        por(l, f'Liturgia das Horas, Ofício das Leituras (tabela: {Ls[i - 1]} | {Ls[i + 1]})')
EXTRA = collections.defaultdict(list)
AUD = 'https://www.vatican.va/content/john-paul-ii/pt/audiences/'
EXTRA[3].append('Laudes do domingo (semanas I e III) e festas: cântico «Benedicite» (Dn 3,57-88); semanas II e IV: Dn 3,52-57 (de memória: conferir no Saltério)')
for c in C.CAPS:
    if not reg[c] and c not in EXTRA:
        C.ausente(c, 'mod-liturgia', f'Liturgia: Dn {c} não aparece nas tabelas do Lecionário nem do Ofício (Felix Just, em cache).')
        continue
    corpo = '\n\n'.join(f'**{rot}: {ref}**\n\n' + '\n'.join(t) for rot, ref, t in reg[c]) or '(sem leitura nas tabelas)'
    for x in EXTRA.get(c, []):
        corpo += f'\n\n**Indicação: {x}**'
    C.gravar(c, 'liturgia', f'Liturgia: onde Dn {c} é lido ou rezado',
             {'Autor': 'Liturgia da Igreja', 'Obra': 'Lecionário da Missa (1981) e Ofício das Leituras', 'Passagem': f'Dn {c}: {len(reg[c])} leitura(s)', 'Edição': 'tabelas de Felix Just, S.J.; texto latino: Nova Vulgata',
              'Fonte': 'https://catholic-resources.org/Lectionary/ (tabelas em cache) ; ' + C.URL_NV, 'Cobre': 'os versículos lidos (sub-versículos inteiros)', 'Oriental': 'não', 'Língua': 'la'},
             corpo, uso='só base litúrgica')
C.gravar_extras('mod-liturgia')
M.registrar('dn-mod-igreja:liturgia', 'Liturgia', [c for c in C.CAPS if reg[c] or c in EXTRA], f'tabelas {sorted(feitos)} + Ofício; Missal antigo e antífonas só indicadas')
print('lit', {c: len(reg[c]) for c in C.CAPS}, feitos)


# comuns, santos, defuntos, rituais
com = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(CA, 'sabedoria', 'modernos', 'liturgia', '*.htm'))):
    nome = os.path.basename(f)[:-4]
    for r in re.findall(r'(?is)<tr[^>]*>(.*?)</tr>', C.ler(f)):
        s = ' | '.join(x for x in (' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', x)).split()) for x in re.findall(r'(?is)<t[dh][^>]*>(.*?)</t[dh]>', r)) if x)
        for c in {int(x) for x in re.findall(r'\b(?:Dan|Dn|Daniel)\.?\s*(\d+):', s)}:
            com[c].append(f'**{nome}** (catholic-resources.org/Lectionary/{nome}.htm): {s[:450]}')
for c in sorted(com):
    C.gravar(c, 'liturgia-comuns', f'Liturgia: Daniel {c} nos comuns, santos, defuntos e rituais',
             {'Autor': 'Liturgia da Igreja', 'Obra': 'Lecionário (comuns, defuntos, santoral, rituais, votivas)', 'Passagem': f'Dn {c}; {len(com[c])} indicação(ões)', 'Edição': 'tabelas de Felix Just, S.J.', 'Fonte': 'https://catholic-resources.org/Lectionary/',
              'Cobre': 'indicações de uso (não o texto inteiro)', 'Oriental': 'não', 'Língua': 'en'}, '\n\n'.join(dict.fromkeys(com[c])), uso='só base litúrgica')
C.gravar_extras('mod-liturgia')
C.finalizar()
C._ESCRITOS.clear(); C._extras.clear()

# ---------- São Josemaria
base = os.path.join(CA, 'base', 'escriva')
P = json.load(open(os.path.join(base, 'pontos.json'), encoding='utf-8'))
cit = [x for x in json.load(open(os.path.join(base, 'citacoes.json'), encoding='utf-8')) if x['livro'] == 'dn']
achou = collections.defaultdict(dict)
for x in cit:
    achou[x['cap']].setdefault(x['p'], set()).update(x['versos'])
for c in C.CAPS:
    if not achou[c]:
        C.ausente(c, 'mod-escriva', f'São Josemaria: nenhum ponto do índice bíblico (escriva.org) cita Dn {c}.')
        continue
    partes = [f'**{P[i].get("rotulo")} (Dn {c},{",".join(map(str, sorted(vs)))}) — {P[i]["url"]}**\n\n' + '\n\n'.join(P[i].get('paragrafos', [])) for i, vs in sorted(achou[c].items())]
    C.gravar(c, 'escriva-pontos-que-citam-daniel', f'São Josemaria: pontos que citam Daniel {c}',
             {'Autor': 'São Josemaria Escrivá (1902–1975)', 'Obra': 'obras no escriva.org', 'Passagem': f'Dn {c}; {len(partes)} ponto(s)', 'Edição': 'escriva.org (espanhol)', 'Fonte': ' ; '.join(P[i]['url'] for i in sorted(achou[c])),
              'Cobre': 'pontos inteiros que citam o capítulo (direitos autorais: citação curta)', 'Oriental': 'não', 'Língua': 'es'},
             '\n\n'.join(partes), nota='Edição moderna com direitos autorais: citação curta.')
C.gravar_extras('mod-escriva')
M.registrar('dn-mod-igreja:escriva', 'São Josemaria', [c for c in C.CAPS if achou[c]], 'índice bíblico do escriva.org')
print('jm', {c: len(achou[c]) for c in C.CAPS if achou[c]})
C.finalizar()
