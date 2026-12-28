"""Papas e Magistério (citação curta), Catecismo, liturgia e São Josemaria sobre Isaías.

    python3 -I -X utf8 pesquisa/ferramentas/base/is-mod-igreja.py baixar     # audiências de João Paulo II e 3 documentos; repetir até «faltam 0»
    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/is-mod-igreja.py

Audiências: cânticos de Isaías nas Laudes (2001–2003) e catequeses cristológicas (1987–1989, Cânticos do Servo), de
vatican.va; mais os documentos de outros livros já em cache, o Catecismo (pt), as tabelas de Felix Just e o escriva.org.
"""
import collections, concurrent.futures as fut, datetime, glob, html, importlib.util, json, os, re, sys, time, urllib.request
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _isaias_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'is-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
CA = os.path.join(C.RAIZ, 'cache')
NOVOS = os.path.join(C.CACHE, 'modernos', 'papas')
BASE = 'https://www.vatican.va/content/john-paul-ii/'
DOCS = {'dominum-et-vivificantem': 'pt/encyclicals/documents/hf_jp-ii_enc_18051986_dominum-et-vivificantem.html',
        'salvifici-doloris': 'pt/apost_letters/1984/documents/hf_jp-ii_apl_11021984_salvifici-doloris.html',
        'redemptoris-mater': 'pt/encyclicals/documents/hf_jp-ii_enc_25031987_redemptoris-mater.html'}


def quartas():
    for a, b in ((datetime.date(1987, 1, 1), datetime.date(1990, 12, 31)), (datetime.date(2001, 3, 28), datetime.date(2003, 10, 31))):
        d = a
        while d <= b:
            if d.weekday() == 2:
                yield d
            d += datetime.timedelta(1)


def alvo():
    T = {k: BASE + v for k, v in DOCS.items()}
    for d in quartas():
        T[f'jp2-{d:%Y%m%d}'] = BASE + f'it/audiences/{d.year}/documents/hf_jp-ii_aud_{d:%Y%m%d}.html' if d.year < 2000 else BASE + f'pt/audiences/{d.year}/documents/hf_jp-ii_aud_{d:%Y%m%d}.html'
    T.update(bento())
    return T


B16 = 'https://www.vatican.va/content/benedict-xvi/pt/'


def bento():
    """Audiências, homilias e Angelus de Bento XVI de dezembro e janeiro (índices anuais em cache) e três documentos."""
    T = {'b16-verbum-domini': B16 + 'apost_exhortations/documents/hf_ben-xvi_exh_20100930_verbum-domini.html',
         'b16-spe-salvi': B16 + 'encyclicals/documents/hf_ben-xvi_enc_20071130_spe-salvi.html',
         'b16-deus-caritas-est': B16 + 'encyclicals/documents/hf_ben-xvi_enc_20051225_deus-caritas-est.html'}
    for f in glob.glob(os.path.join(NOVOS, 'idx', '*.htm')):
        for u in re.findall(r'href="(/content/benedict-xvi/pt/(?:angelus|homilies|audiences)/\d{4}/documents/[^"]+\.html)"', open(f, encoding='utf-8', errors='replace').read()):
            d = re.search(r'_(20\d{6})', u)
            if d and d.group(1)[4:6] in ('12', '01'):
                T['b16-' + u.rsplit('/', 1)[1][:-5]] = 'https://www.vatican.va' + u
    return T


if sys.argv[1:] == ['indices']:
    D = os.path.join(NOVOS, 'idx')
    os.makedirs(D, exist_ok=True)

    def ind(x):
        g, a = x
        p = os.path.join(D, f'{g}-{a}.htm')
        if not os.path.exists(p):
            try:
                open(p, 'wb').write(urllib.request.urlopen(urllib.request.Request(f'{B16}{g}/{a}.index.html', headers={'User-Agent': C.UA}), timeout=20).read())
            except Exception as e:  # noqa
                print(g, a, e)

    with fut.ThreadPoolExecutor(4) as ex:
        list(ex.map(ind, [(g, a) for g in ('angelus', 'homilies', 'audiences') for a in range(2005, 2014)]))
    print(len(bento()))
    sys.exit()


if sys.argv[1:] == ['baixar']:
    os.makedirs(NOVOS, exist_ok=True)
    T = alvo()
    t0 = time.time()

    def uma(k):
        p, x = os.path.join(NOVOS, k + '.html'), os.path.join(NOVOS, k + '.404')
        if os.path.exists(p) or os.path.exists(x) or time.time() - t0 > 75:
            return
        try:
            d = urllib.request.urlopen(urllib.request.Request(T[k], headers={'User-Agent': C.UA}), timeout=20).read()
            open(p, 'wb').write(d)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                open(x, 'w').write('404')
        except Exception:
            pass

    with fut.ThreadPoolExecutor(4) as ex:
        list(ex.map(uma, T))
    print(len(T), 'faltam', sum(1 for k in T if not os.path.exists(os.path.join(NOVOS, k + '.html')) and not os.path.exists(os.path.join(NOVOS, k + '.404'))),
          '404:', len(glob.glob(os.path.join(NOVOS, '*.404'))))
    sys.exit()


def limpo(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'(?i)<br\s*/?>', ' ', h)))).strip()


def decod(p):
    b = open(p, 'rb').read()
    h = b.decode('utf-8', 'replace')
    return b.decode('latin-1') if h.count('\ufffd') > 30 else h


# ---------- Papas e Magistério (citação curta: até 3 frases)
REF = re.compile(r'(?<![\wÀ-ÿ])(?:Is|Isa|Isaías|Isaia|Isaiah|Isaïe|Esaïe|Iz)\.?\s*(\d{1,2})\s*[,.:]\s*(\d{1,2}(?:\s*[-–]\s*\d{1,2})?)')
CANT = re.compile(r'(?i)c[âa]ntico|cantico|canticle')
FALA = re.compile(r'(?i)isa[ií]|profeta|prophet|servo|c[âa]ntico')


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
    # catequese sobre um cântico de Isaías
    cant = None
    if b.startswith('jp2-20'):
        cab, tudo = ' '.join(ps[:14]), ' '.join(ps)
        cont = collections.Counter(int(m.group(1)) for m in REF.finditer(tudo))
        top = cont.most_common(1)
        fixo = {'jp2-20011031.html': 45, 'jp2-20030716.html': 66}.get(b)   # conferidas pelo conteúdo: citam o capítulo só uma vez ou nenhuma
        if fixo:
            top = [(fixo, 2)]
        if top and top[0][1] >= 2 and re.search(r'(?i)c[âa]ntico|\bhino\b', cab) and re.search(r'Isa[ií]as', cab):
            cant = top[0][0]
            corpo = [p for p in ps if len(p) > 200 and not p.startswith('×')]
            refs_c = ', '.join(dict.fromkeys(m.group(0) for m in REF.finditer(tudo) if int(m.group(1)) == cant))[:120]
            if corpo:
                achados[cant].append((0, f'João Paulo II, audiência geral, {tit} (catequese sobre um cântico de Isaías: {refs_c})', u, frases(corpo[0], 0)))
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
            if not 1 <= c <= 66 or (c, p[:150]) in vistos or c == cant:
                continue
            vistos.add((c, p[:150]))
            trata = bool(FALA.search(p[max(0, i - 350):i + 150])) or (por_c[c] >= 2 and "[nota]" not in r)
            prio = 1 if re.search(r'dominum-et|salvifici|redemptoris-mater|verbum-domini|spe-salvi|deus-caritas', b) else 2 if b.startswith(('jp2-', 'b16-')) else 3
            if trata:
                achados[c].append((prio, f'{tit} ({r})', u, frases(p, i)))
            else:
                C.pista(c, 'mod-papas', f'{tit} ({r}), só cita — {u}')
for c in C.CAPS:
    if not achados[c]:
        C.ausente(c, 'mod-papas', f'Papas: nenhum parágrafo que trate de Is {c} nos documentos vistos (não é varredura completa do magistério).')
        continue
    por, partes, us = collections.Counter(), [], set()
    for pr, tit, u, p in sorted(achados[c], key=lambda x: (x[0], '/pt/' not in x[2], x[2])):
        por[u] += 1
        if por[u] <= 2 and len(partes) < 8:
            partes.append(f'**{tit}** — {u}\n\n«{p}»'); us.add(u)
        else:
            C.pista(c, 'mod-papas', f'{tit} — {u}')
    C.gravar(c, 'papas-sobre-isaias', f'Papas e Magistério: sobre Isaías {c}',
             {'Autor': 'Papas e Magistério (ver cada trecho)', 'Obra': 'encíclicas, cartas, exortações, audiências', 'Passagem': f'Is {c}; {len(partes)} trecho(s)', 'Edição': 'vatican.va',
              'Fonte': ' ; '.join(sorted(us))[:1500], 'Cobre': 'só citação curta (até três frases) e o link', 'Oriental': 'não', 'Língua': 'pt / outras'},
             '\n\n'.join(partes), nota='Direitos autorais (LEV): só citação curta. O texto inteiro está no endereço.')
C.gravar_extras('mod-papas')
C.finalizar()
M.registrar('is-mod-igreja:papas', 'Magistério e Papas', [c for c in C.CAPS if achados[c]], f'{lidos} documentos citam Isaías; João Paulo II 1987–1990 (it) e 2001–2003 (pt), DeV, Salvifici doloris, Redemptoris Mater; Bento XVI: audiências, homilias e Angelus de dezembro e janeiro, Verbum Domini, Spe salvi, Deus caritas est')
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
        for m in re.finditer(r'(?<![\wÀ-ÿ])Is\s*(\d{1,2})\s*,\s*[\d\-–.]+', t):
            c = int(m.group(1))
            if 1 <= c <= 66:
                txt[c].append((num.group(1) if num else None, m.group(0), nome, t, m.start()))
destaque = {'712', '713', '714', '601', '64', '1502', '1831', '436', '555', '608', '615', '623', '716', '719', '1211', '1293', '2809'}
for c in C.CAPS:
    if not txt[c]:
        C.ausente(c, 'mod-catecismo', f'Catecismo: nenhuma referência «Is {c}» no corpo das páginas pt em cache ({len(pags)} páginas; as notas de rodapé à parte podem faltar).')
        continue
    partes, pgs, feitos = [], set(), set()
    for num, ref, pg, t, i in sorted(txt[c], key=lambda x: (x[0] not in destaque, not FALA.search(x[3]), int(x[0] or 9999))):
        if (num, t[:80]) in feitos:
            continue
        feitos.add((num, t[:80]))
        if (FALA.search(t) or num in destaque) and len(partes) < 8:
            partes.append(f'**Catecismo{" n.º " + num if num else ""} ({ref})** — {CIC}{pg}\n\n«{frases(t, i)}»'); pgs.add(pg)
        else:
            C.pista(c, 'mod-catecismo', f'Catecismo{" n.º " + num if num else ""} cita {ref} — {CIC}{pg}')
    if partes:
        C.gravar(c, 'catecismo-sobre-isaias', f'Catecismo da Igreja Católica: Isaías {c}',
                 {'Autor': 'Catecismo da Igreja Católica', 'Obra': 'Catecismo (1992/1997), português', 'Passagem': f'Is {c}; {len(partes)} número(s)', 'Edição': 'vatican.va', 'Fonte': ' ; '.join(CIC + p for p in sorted(pgs)),
                  'Cobre': 'citação curta dos números que tratam do texto', 'Oriental': 'não', 'Língua': 'pt'}, '\n\n'.join(partes), nota='Direitos autorais (LEV): só citação curta.')
C.gravar_extras('mod-catecismo')
C.finalizar()
M.registrar('is-mod-igreja:catecismo', 'Catecismo', [c for c in C.CAPS if txt[c]], f'{len(pags)} páginas pt em cache')
print('cic', len(pags), {c: len(txt[c]) for c in C.CAPS if txt[c]})
C._ESCRITOS.clear(); C._extras.clear()

# ---------- Liturgia
L_DIR = os.path.join(CA, 'neemias', 'modernos', 'liturgia')
S_DIR = os.path.join(CA, '1reis', 'modernos', 'liturgia')
REFQ = re.compile(r'^(?:Is|Isa|Isaiah)\b\.?\s*(\d.*)$')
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
# cântico confirmado pela catequese de João Paulo II (aberta e gravada em cache); o DIA do Saltério só quando a audiência o diz
for c, x, d, dia in ((2, 'Is 2,2-5', '20020904', None), (12, 'Is 12,1-6', '20020417', None), (26, 'Is 26', '20021002', None), (33, 'Is 33,13-16', '20021030', None), (38, 'Is 38 (Ezequias)', '20020227', None),
                     (40, 'Is 40,10-17', '20021120', None), (42, 'Is 42,10-16', '20030402', 'quarta semana do Saltério (a audiência o diz)'), (45, 'Is 45,15-25', '20011031', 'sexta-feira da primeira semana (a audiência o diz)'),
                     (61, 'Is 61,10–62,5', '20030618', None), (66, 'Is 66,10-14', '20030716', None)):
    EXTRA[c].append(f'Liturgia das Horas, Laudes: cântico {x} (confirmado: {AUD}{d[:4]}/documents/hf_jp-ii_aud_{d}.html); ' + (dia or 'dia do Saltério: não conferido'))
DO = 'https://github.com/DivinumOfficium/divinum-officium/blob/master/web/www/horas/Latin/Psalterium/Special/Major%20Special.txt'
ANT = (((11,), 'Adv Ant 19', '«O radix Jesse, qui stas in signum populorum» (19/12; Is 11,10)'), ((22,), 'Adv Ant 20', '«O clavis David … qui aperis, et nemo claudit» (20/12; Is 22,22)'),
       ((9,), 'Adv Ant 21', '«O Oriens … veni, et illumina sedentes in tenebris» (21/12; Is 9,1, Vg 9,2)'), ((28,), 'Adv Ant 22', '«O Rex gentium … lapisque angularis» (22/12; Is 28,16)'),
       ((7, 33), 'Adv Ant 23', '«O Emmanuel, Rex et legifer noster» (23/12; Is 7,14 e 33,22)'), ((45,), 'Adv Versum 3', '«Rorate, caeli, desuper, et nubes pluant iustum» (versículo do Advento; Is 45,8)'))
for cs, sec, x in ANT:
    for c in cs:
        EXTRA[c].append(f'Ofício antigo (Divinum Officium, [{sec}]; texto conferido): {x} — {DO}')
EXTRA[6].append('Ordinário da Missa: «Sanctus, Sanctus, Sanctus Dominus, Deus Sabaoth» (Is 6,3), texto conferido — https://github.com/DivinumOfficium/divinum-officium/blob/master/web/www/missa/Latin/Ordo/Ordo.txt')
for c in C.CAPS:
    if not reg[c] and c not in EXTRA:
        C.ausente(c, 'mod-liturgia', f'Liturgia: Is {c} não aparece nas tabelas do Lecionário nem do Ofício (Felix Just, em cache).')
        continue
    corpo = '\n\n'.join(f'**{rot}: {ref}**\n\n' + '\n'.join(t) for rot, ref, t in reg[c]) or '(sem leitura nas tabelas)'
    for x in EXTRA.get(c, []):
        corpo += f'\n\n**Indicação: {x}**'
    C.gravar(c, 'liturgia', f'Liturgia: onde Is {c} é lido ou rezado',
             {'Autor': 'Liturgia da Igreja', 'Obra': 'Lecionário da Missa (1981) e Ofício das Leituras', 'Passagem': f'Is {c}: {len(reg[c])} leitura(s)', 'Edição': 'tabelas de Felix Just, S.J.; texto latino: Nova Vulgata',
              'Fonte': 'https://catholic-resources.org/Lectionary/ (tabelas em cache) ; ' + C.URL_NV, 'Cobre': 'os versículos lidos (sub-versículos inteiros)', 'Oriental': 'não', 'Língua': 'la'},
             corpo, uso='só base litúrgica')
C.gravar_extras('mod-liturgia')
M.registrar('is-mod-igreja:liturgia', 'Liturgia', [c for c in C.CAPS if reg[c] or c in EXTRA], f'tabelas {sorted(feitos)} + Ofício; Missal antigo e antífonas só indicadas')
print('lit', {c: len(reg[c]) for c in C.CAPS}, feitos)


# comuns, santos, defuntos, rituais
com = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(CA, 'sabedoria', 'modernos', 'liturgia', '*.htm'))):
    nome = os.path.basename(f)[:-4]
    for r in re.findall(r'(?is)<tr[^>]*>(.*?)</tr>', C.ler(f)):
        s = ' | '.join(x for x in (' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', x)).split()) for x in re.findall(r'(?is)<t[dh][^>]*>(.*?)</t[dh]>', r)) if x)
        for c in {int(x) for x in re.findall(r'\b(?:Isa?|Isaiah)\.?\s*(\d+):', s)}:
            com[c].append(f'**{nome}** (catholic-resources.org/Lectionary/{nome}.htm): {s[:450]}')
for c in sorted(com):
    C.gravar(c, 'liturgia-comuns', f'Liturgia: Isaías {c} nos comuns, santos, defuntos e rituais',
             {'Autor': 'Liturgia da Igreja', 'Obra': 'Lecionário (comuns, defuntos, santoral, rituais, votivas)', 'Passagem': f'Is {c}; {len(com[c])} indicação(ões)', 'Edição': 'tabelas de Felix Just, S.J.', 'Fonte': 'https://catholic-resources.org/Lectionary/',
              'Cobre': 'indicações de uso (não o texto inteiro)', 'Oriental': 'não', 'Língua': 'en'}, '\n\n'.join(dict.fromkeys(com[c])), uso='só base litúrgica')
C.gravar_extras('mod-liturgia')
C.finalizar()
C._ESCRITOS.clear(); C._extras.clear()

# ---------- São Josemaria
base = os.path.join(CA, 'base', 'escriva')
P = json.load(open(os.path.join(base, 'pontos.json'), encoding='utf-8'))
cit = [x for x in json.load(open(os.path.join(base, 'citacoes.json'), encoding='utf-8')) if x['livro'] == 'is']
achou = collections.defaultdict(dict)
for x in cit:
    achou[x['cap']].setdefault(x['p'], set()).update(x['versos'])
for c in C.CAPS:
    if not achou[c]:
        C.ausente(c, 'mod-escriva', f'São Josemaria: nenhum ponto do índice bíblico (escriva.org) cita Is {c}.')
        continue
    partes = [f'**{P[i].get("rotulo")} (Is {c},{",".join(map(str, sorted(vs)))}) — {P[i]["url"]}**\n\n' + '\n\n'.join(P[i].get('paragrafos', [])) for i, vs in sorted(achou[c].items())]
    C.gravar(c, 'escriva-pontos-que-citam-isaias', f'São Josemaria: pontos que citam Isaías {c}',
             {'Autor': 'São Josemaria Escrivá (1902–1975)', 'Obra': 'obras no escriva.org', 'Passagem': f'Is {c}; {len(partes)} ponto(s)', 'Edição': 'escriva.org (espanhol)', 'Fonte': ' ; '.join(P[i]['url'] for i in sorted(achou[c])),
              'Cobre': 'pontos inteiros que citam o capítulo (direitos autorais: citação curta)', 'Oriental': 'não', 'Língua': 'es'},
             '\n\n'.join(partes), nota='Edição moderna com direitos autorais: citação curta.')
C.gravar_extras('mod-escriva')
M.registrar('is-mod-igreja:escriva', 'São Josemaria', [c for c in C.CAPS if achou[c]], 'índice bíblico do escriva.org')
print('jm', {c: len(achou[c]) for c in C.CAPS if achou[c]})
C.finalizar()
