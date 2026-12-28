"""Magistério e Papas (citação curta), Catecismo, liturgia e São Josemaria sobre Lucas.

    timeout 100 ... python3 -I -X utf8 pesquisa/ferramentas/base/lc-mod-igreja.py
"""
import collections, glob, html, importlib, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _lucas_comum as C
M = importlib.import_module('lc-mod-comum')
CA = os.path.join(C.RAIZ, 'cache')
NOVOS = os.path.join(C.CACHE, 'modernos', 'papas')
os.makedirs(NOVOS, exist_ok=True)
J = 'https://www.vatican.va/content/john-paul-ii/pt/encyclicals/documents/hf_jp-ii_enc_'
URLS = {'redemptoris-mater': J + '25031987_redemptoris-mater.html', 'dives-in-misericordia': J + '30111980_dives-in-misericordia.html',
        'marialis-cultus': 'https://www.vatican.va/content/paul-vi/pt/apost_exhortations/documents/hf_p-vi_exh_19740202_marialis-cultus.html',
        'misericordiae-vultus': 'https://www.vatican.va/content/francesco/pt/bulls/documents/papa-francesco_bolla_20150411_misericordiae-vultus.html',
        'vat-ii-lumen-gentium': 'https://www.vatican.va/archive/hist_councils/ii_vatican_council/documents/vat-ii_const_19641121_lumen-gentium_po.html'}
for k, u in URLS.items():
    try:
        C.baixar(u, os.path.join('modernos', 'papas', k + '.html'), tentativas=2, timeout=40)
    except Exception as e:
        print('falhou', k, e)


def limpo(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'(?i)<br\s*/?>', ' ', h)))).strip()


def decod(p):
    b = open(p, 'rb').read()
    h = b.decode('utf-8', 'replace')
    return b.decode('latin-1') if h.count('\ufffd') > 30 else h


# ---------- Papas e Magistério (citação curta: até 3 frases)
REF = re.compile(r'(?<![\wÀ-ÿ])(?:Lc|Lucas|Luca|Luke|Luc|Lk)\.?\s*(\d{1,2})\s*[,:]\s*(\d{1,2}(?:\s*[-–]\s*\d{1,2})?)')
FALA = re.compile(r'(?i)lucas|luca|luke|evangelho|vangelo|gospel|jesus|ges[uù]|senhor|maria|pai|parábola|misericórdia')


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
    if os.path.isdir(f) or 'htm' not in b or 'denz' in f or 'trento' in f or b.startswith('cic') or (b.endswith('_po.html') and 'vat-ii' not in b) or b in nomes:
        continue
    nomes.add(b)
    h = re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', decod(f))
    if not REF.search(html.unescape(re.sub(r'<[^>]+>', '', h))):
        continue
    lidos += 1
    tit = limpo(' '.join(re.findall(r'(?is)<title>(.*?)</title>', h)[:1])) or b
    m = re.search(r'<link rel="canonical" href="([^"]+)"', h)
    u = URLS.get(b[:-5]) or (m.group(1) if m else 'cache/' + os.path.relpath(f, CA))
    if u.startswith('/'):
        u = 'https://www.vatican.va' + u
    ps = [limpo(p) for p in re.findall(r'(?is)<p[^>]*>(.*?)</p>', h)]
    notas = {}
    for p in ps:
        m = re.match(r'^\[?\(?(\d+)\)?\]?', p)
        if m and len(p) < 400 and REF.search(p):
            notas[m.group(1)] = p
    cant = None
    for p in ps:
        if len(p) < 80 or re.match(r'^(\[\d+\]|\(\d+\)|\d{1,3} )', p) or len(re.findall(r'(?:Ibid|Cf\.|\d{2,3} )', p)) >= 4 and len(REF.findall(p)) >= 2 and len(p) < 500:
            continue
        refs = [(int(m.group(1)), m.group(0), m.start()) for m in REF.finditer(p)]
        for mm in re.finditer(r'\[(\d+)\]|\((\d+)\)', p):
            k = mm.group(1) or mm.group(2)
            if k in notas:
                refs += [(int(m.group(1)), m.group(0) + ' [nota]', mm.start()) for m in REF.finditer(notas[k])]
        por_c = collections.Counter(c for c, _, _ in refs)
        for c, r, i in refs:
            if not 1 <= c <= 24 or (c, p[:150]) in vistos or c == cant:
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
        C.ausente(c, 'mod-papas', f'Papas: nenhum parágrafo que trate de Lc {c} nos documentos vistos (não é varredura completa do magistério).')
        continue
    por, partes, us = collections.Counter(), [], set()
    for pr, tit, u, p in sorted(achados[c], key=lambda x: (x[0], '/pt/' not in x[2], x[2])):
        por[u] += 1
        if por[u] <= 2 and len(partes) < 8:
            partes.append(f'**{tit}** — {u}\n\n«{p}»'); us.add(u)
        else:
            C.pista(c, 'mod-papas', f'{tit} — {u}')
    C.gravar(c, 'papas-sobre-lucas', f'Papas e Magistério: sobre Lucas {c}',
             {'Autor': 'Papas e Magistério (ver cada trecho)', 'Obra': 'encíclicas, cartas, exortações, audiências', 'Passagem': f'Lc {c}; {len(partes)} trecho(s)', 'Edição': 'vatican.va',
              'Fonte': ' ; '.join(sorted(us))[:1500], 'Cobre': 'só citação curta (até três frases) e o link', 'Oriental': 'não', 'Língua': 'pt / outras'},
             '\n\n'.join(partes), nota='Direitos autorais (LEV): só citação curta. O texto inteiro está no endereço.')
C.gravar_extras('mod-papas')
C.finalizar()
M.registrar('lc-mod-igreja:papas', 'Magistério e Papas', [c for c in C.CAPS if achados[c]], f'{lidos} documentos em cache citam Lucas (não é varredura do magistério); citação curta')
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
        for m in re.finditer(r'(?<![\wÀ-ÿ])Lc\s*(\d{1,2})\s*,\s*[\d\-–.]+', t):
            c = int(m.group(1))
            if 1 <= c <= 24:
                txt[c].append((num.group(1) if num else None, m.group(0), nome, t, m.start()))
C.pista(1, 'mod-catecismo', f'Catecismo 484–511 e 2676–2677 (Anunciação, Ave-Maria; Lc 1) — {CIC} (números de memória: conferir)')
C.pista(11, 'mod-catecismo', f'Catecismo 2759–2865: o Pai-Nosso (Lc 11,2-4) — {CIC} (de memória: conferir)')
C.pista(15, 'mod-catecismo', f'Catecismo 1439: o filho pródigo e o caminho da conversão — {CIC} (número de memória: conferir)')
C.pista(15, 'mod-dives', 'João Paulo II, Dives in misericordia, IV (nn. 5–6): a parábola do filho pródigo, seção inteira — https://www.vatican.va/content/john-paul-ii/pt/encyclicals/documents/hf_jp-ii_enc_30111980_dives-in-misericordia.html')
C.gravar_extras('mod-dives')
feitos_c = []
for c in C.CAPS:
    partes, pgs, feitos = [], set(), set()
    for num, ref, pg, t, i in sorted(txt[c], key=lambda x: int(x[0] or 9999)):
        if (num, t[:80]) in feitos:
            continue
        feitos.add((num, t[:80]))
        if len(partes) < 8:
            partes.append(f'**Catecismo{" n.º " + num if num else ""} ({ref})** — {CIC}{pg}\n\n«{frases(t, i)}»'); pgs.add(pg)
        else:
            C.pista(c, 'mod-catecismo', f'Catecismo{" n.º " + num if num else ""} cita {ref} — {CIC}{pg}')
    if partes:
        feitos_c.append(c)
        C.gravar(c, 'catecismo-sobre-lucas', f'Catecismo da Igreja Católica: Lucas {c}',
                 {'Autor': 'Catecismo da Igreja Católica', 'Obra': 'Catecismo (1992/1997), português', 'Passagem': f'Lc {c}; {len(partes)} número(s)', 'Edição': 'vatican.va', 'Fonte': ' ; '.join(CIC + p for p in sorted(pgs)),
                  'Cobre': 'citação curta de números que citam o capítulo', 'Oriental': 'não', 'Língua': 'pt'}, '\n\n'.join(partes), nota='Direitos autorais (LEV): só citação curta.')
C.gravar_extras('mod-catecismo')
C.finalizar()
M.registrar('lc-mod-igreja:catecismo', 'Catecismo', feitos_c, f'{len(pags)} páginas pt em cache; pistas 484–511, 2759–2865, 1439')
print('cic', len(pags), {c: len(txt[c]) for c in feitos_c})
C._ESCRITOS.clear(); C._extras.clear()

# ---------- Liturgia
L_DIR = os.path.join(CA, 'neemias', 'modernos', 'liturgia')
S_DIR = os.path.join(CA, '1reis', 'modernos', 'liturgia')
REFQ = re.compile(r'^(?:Lk|Luke)\b\.?\s*(\d.*)$')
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
FESTAS = {1: 'Anunciação (1,26-38); Visitação e Assunção (1,39-56); São João Batista (1,57-66.80); Magnificat e Benedictus no Ofício', 2: 'Natal (2,1-20); Apresentação (2,22-40); Sagrada Família C (2,41-52); Nunc dimittis nas Completas', 3: 'Batismo do Senhor C; 2º e 3º do Advento C', 4: '1º da Quaresma C', 9: '2º da Quaresma C (a Transfiguração)', 13: '3º da Quaresma C', 15: '4º da Quaresma C (o filho pródigo); 24º do Comum C', 19: 'Domingo de Ramos (entrada, C); 31º do Comum C', 22: 'Domingo de Ramos C: a Paixão (22,14–23,56)', 23: 'Domingo de Ramos C: a Paixão (22,14–23,56)', 24: 'Vigília Pascal C; 3º da Páscoa A (Emaús); Ascensão C'}
for c in C.CAPS:
    if not reg[c]:
        C.ausente(c, 'mod-liturgia', f'Liturgia: Lc {c} não aparece nas tabelas do Lecionário nem do Ofício (Felix Just, em cache).')
        continue
    u = list(dict.fromkeys((rot, ref) for rot, ref, t in reg[c]))
    corpo = '\n'.join(f'- {rot}: {ref}' for rot, ref in u)
    if c in FESTAS:
        corpo += f'\n\n**Festas e solenidades (de memória: conferir na tabela acima):** {FESTAS[c]}'
    C.gravar(c, 'liturgia', f'Liturgia: onde Lc {c} é lido',
             {'Autor': 'Liturgia da Igreja', 'Obra': 'Lecionário da Missa (1981) e Ofício das Leituras', 'Passagem': f'Lc {c}: {len(u)} indicação(ões)', 'Edição': 'tabelas de Felix Just, S.J.',
              'Fonte': 'https://catholic-resources.org/Lectionary/ (tabelas em cache)', 'Cobre': 'indicações de uso (domingos e férias; o texto é o do próprio Evangelho)', 'Oriental': 'não', 'Língua': 'en'}, corpo, uso='só base litúrgica')
C.gravar_extras('mod-liturgia')
C.finalizar()
M.registrar('lc-mod-igreja:liturgia', 'Liturgia', [c for c in C.CAPS if reg[c]], f'tabelas {sorted(feitos)} + Ofício; Missal antigo não visto')
print('lit', {c: len(reg[c]) for c in C.CAPS})
C._ESCRITOS.clear(); C._extras.clear()

com = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(CA, 'sabedoria', 'modernos', 'liturgia', '*.htm'))):
    nome = os.path.basename(f)[:-4]
    for r in re.findall(r'(?is)<tr[^>]*>(.*?)</tr>', C.ler(f)):
        s = ' | '.join(x for x in (' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', x)).split()) for x in re.findall(r'(?is)<t[dh][^>]*>(.*?)</t[dh]>', r)) if x)
        for c in {int(x) for x in re.findall(r'\b(?:Lk|Luke)\.?\s*(\d+):', s)}:
            if c <= 24:
                com[c].append(f'- **{nome}**: {s[:250]}')
for c in sorted(com):
    u = list(dict.fromkeys(com[c]))
    C.gravar(c, 'liturgia-comuns', f'Liturgia: Lucas {c} nos comuns, santos, defuntos e rituais',
             {'Autor': 'Liturgia da Igreja', 'Obra': 'Lecionário (comuns, defuntos, santoral, rituais, votivas)', 'Passagem': f'Lc {c}; {len(u)} indicação(ões)', 'Edição': 'tabelas de Felix Just, S.J.', 'Fonte': 'https://catholic-resources.org/Lectionary/ (tabelas 2002USL)',
              'Cobre': 'indicações de uso', 'Oriental': 'não', 'Língua': 'en'}, '\n'.join(u[:25]) + (f'\n- (mais {len(u) - 25})' if len(u) > 25 else ''), uso='só base litúrgica')
C.finalizar()
M.registrar('lc-mod-igreja:liturgia-comuns', 'Liturgia (comuns)', list(com), 'tabelas 2002USL')
C._ESCRITOS.clear(); C._extras.clear()

# ---------- São Josemaria
base = os.path.join(CA, 'base', 'escriva')
P = json.load(open(os.path.join(base, 'pontos.json'), encoding='utf-8'))
cit = [x for x in json.load(open(os.path.join(base, 'citacoes.json'), encoding='utf-8')) if x['livro'] == 'lc']
achou = collections.defaultdict(dict)
for x in cit:
    achou[x['cap']].setdefault(x['p'], set()).update(x['versos'])
for c in C.CAPS:
    if not achou[c]:
        C.ausente(c, 'mod-escriva', f'São Josemaria: nenhum ponto do índice bíblico (escriva.org) cita Lc {c}.')
        continue
    sel = sorted(achou[c].items(), key=lambda kv: (not kv[1], min(kv[1] or {99}), kv[0]))
    todos = len(sel)
    for i, vs in sel[8:]:
        C.pista(c, 'mod-escriva', f'{P[i].get("rotulo")} (Lc {c},{",".join(map(str, sorted(vs)))}) — {P[i]["url"]}')
    sel = sel[:8]
    partes = [f'**{P[i].get("rotulo")} (Lc {c},{",".join(map(str, sorted(vs)))}) — {P[i]["url"]}**\n\n' + '\n\n'.join(P[i].get('paragrafos', [])) for i, vs in sel]
    C.gravar(c, 'escriva-pontos-que-citam-lucas', f'São Josemaria: pontos que citam Lucas {c}',
             {'Autor': 'São Josemaria Escrivá (1902–1975)', 'Obra': 'obras no escriva.org', 'Passagem': f'Lc {c}; {len(partes)} de {todos} ponto(s)', 'Edição': 'escriva.org (espanhol)', 'Fonte': ' ; '.join(P[i]['url'] for i, _ in sel),
              'Cobre': 'pontos inteiros que citam o capítulo (direitos autorais: citação curta)', 'Oriental': 'não', 'Língua': 'es'},
             '\n\n'.join(partes), nota='Edição moderna com direitos autorais: citação curta.')
C.gravar_extras('mod-escriva')
M.registrar('lc-mod-igreja:escriva', 'São Josemaria', [c for c in C.CAPS if achou[c]], 'índice bíblico do escriva.org')
print('jm', {c: len(achou[c]) for c in C.CAPS if achou[c]})
C.finalizar()
