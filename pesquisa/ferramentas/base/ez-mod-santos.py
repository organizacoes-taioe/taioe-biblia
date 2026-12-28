"""Santos e autores modernos sobre Ezequiel, nos textos em cache: Francisco de Sales, Teresa, João da Cruz, Teresinha, Montfort,
Vianney, Belarmino, Granada, Bossuet, Newman, Afonso (OCR; a concordância do IntraText é do ez-mod-afonso.py).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ez-mod-santos.py varrer K N
    systemd-run ... ez-mod-santos.py gravar

Janela em volta da citação («Ez.», «Ezech.», «Ézéchiel»…) ou de frase célebre (APROXIMADO; OCR não corrigido).
"""
import collections, glob, hashlib, html, importlib.util, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _ezequiel_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'ez-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
CA = os.path.join(C.RAIZ, 'cache')
D = os.path.join(C.CACHE, 'modernos', 'santos')

# (autor, rótulo da obra, fonte, caminho)
F = []


def mais(autor, padrao, obra, fonte):
    for p in sorted(glob.glob(os.path.join(CA, padrao))):
        n = os.path.basename(p)
        o, u = obra, fonte
        m = re.search(r'fr(\d\d)fran', n)
        if m:
            o, u = f'{obra}, éd. d’Annecy t. {int(m.group(1))}', f'https://archive.org/details/oeuvresdesaintfr{m.group(1)}fran'
        m = re.search(r'obrascue(\d\d)', n)
        if m:
            o, u = f'{obra} t. {int(m.group(1))}', f'https://archive.org/details/obrascue{m.group(1)}luisuoft'
        m = re.search(r'resoratoiresd(\d\d)', n)
        if m:
            o, u = f'{obra} t. {int(m.group(1))}', f'https://archive.org/details/uvresoratoiresd{m.group(1)}boss'
        if '{n}' in o:
            o = o.replace('{n}', n.rsplit('.', 1)[0].replace("'Avila,_", '').replace('_', ' '))
        F.append((autor, o, u, p))


mais('sales', 'levitico26-27/modernos/sales/oeuvresdesaintfr*fran.txt', 'Œuvres', '')
for x in ('sales26.txt', 'sales-opuscules.txt'):
    mais('sales', 'cantico/modernos/santos/' + x, 'Opuscules (OCR)', 'https://archive.org/details/bub_gb_WPT9QrYYGAMC')
mais('teresa', 'numeros20-modernos/teresa/*.txt', '{n}', 'https://documentacatholicaomnia.eu/03d/ (Santa Teresa, ES)')
mais('teresa', '1reis6-10/modernos/1515-1582,_T.txt', 'Obras completas (ES)', 'https://documentacatholicaomnia.eu/03d/ (Santa Teresa, ES)')
mais('joao-da-cruz', '1reis6-10/modernos/1542-1591,_I.txt', 'Obras completas (ES)', 'https://documentacatholicaomnia.eu/03d/ (São João da Cruz, ES)')
for f, o in (('genesis/modernos/teresinha/msa.html', 'Manuscrito A'), ('cantico/modernos/santos/ter-msb.html', 'Manuscrito B'), ('cantico/modernos/santos/ter-msc.html', 'Manuscrito C')):
    mais('teresinha', f, o, 'https://archives.carmeldelisieux.fr/archive/')
mais('teresinha', 'cantico/modernos/santos/teresinha/*.html', '{n}', 'https://archives.carmeldelisieux.fr/')
mais('montfort', 'genesis/modernos/gn3/montfort/pg*.txt', 'Traité de la vraie dévotion', 'https://fr.wikisource.org/wiki/Traité_de_la_vraie_dévotion_à_la_Sainte_Vierge')
mais('montfort', 'sabedoria/modernos/santos/montfort-ase.txt', 'L’Amour de la Sagesse éternelle', 'https://www.montfort.org/content/uploads/pdf/PDF_FR_25_1.pdf')
mais('vianney', 'numeros20-modernos/vianney/v.txt', 'Sermons (1883, 4 tomos)', 'https://archive.org/details/sermons-du-venerable-serviteur-de-dieu-jean-baptiste-marie-vianney-4-tomes')
mais('granada', 'numeros20-modernos/granada/obrascue*.txt', 'Obras (ed. Cuervo)', '')
mais('granada', 'nm19-modernos/granada/obrascue07*.txt', 'Obras (ed. Cuervo)', '')
mais('bossuet', 'numeros20-modernos/bossuet/*.txt', 'Œuvres oratoires (Lebarq)', '')
mais('bellarmino', 'eclesiastico/modernos/santos/bell06.txt', 'Opera omnia (Vivès) t. 6', 'https://archive.org/details/operaomnia06bell_0')
mais('bellarmino', '2cr21-25/modernos/bell05.txt', 'Opera omnia (Vivès) t. 5', 'https://archive.org/details/operaomnia05bell')
mais('bellarmino', 'eclo-41-45/modernos/bell-*.txt', '{n}', 'https://archive.org/ (ver o nome do arquivo)')
mais('newman', '*/modernos*/newman/*.html', '{n}', 'https://www.newmanreader.org/works/')
mais('newman', '*/modernos*/*/newman/*.html', '{n}', 'https://www.newmanreader.org/works/')
mais('newman', 'eclo-21-25/modernos/www_newmanreader_org_works_*.txt', '{n}', 'https://www.newmanreader.org/works/')
mais('newman', 'exodo1-5/modernos/newman-moses.txt', 'Newman (Moses)', 'https://www.newmanreader.org/works/')
mais('newman', 'jeremias/modernos/santos/newman/*.html', '{n}', 'https://www.newmanreader.org/works/')
mais('afonso-ocr', 'isaias/modernos/santos/novena.txt', 'Novena del santo Natale (OCR)', 'https://archive.org/details/bub_gb_MmLpQ4XkXdEC')
for f, o, u in (('eclesiastico/modernos/santos/glorie1.txt', 'Le glorie di Maria I (OCR ruim)', 'https://archive.org/details/bub_gb_tFbpkZjA_TIC'), ('eclesiastico/modernos/santos/glorie2.txt', 'Le glorie di Maria II (OCR ruim)', 'https://archive.org/details/bub_gb_nb96f0yI5wMC')):
    mais('afonso-ocr', f, o, u)

FR = [(1, r'les quatre (animaux|roues).{0,40}Ézéchiel|cuatro animales de Ezequiel|carro de Ezequiel|chariot (of|d[\'’]) ?[EÉ]z[eé]ch?iel|quattro animali di Ezechiele'),
      (3, r'sentinelle à la maison d.Israël|atalaya (a|de) la casa de Israel|sentinella (della|alla) casa d.Israele|watchman (unto|to) the house of Israel'),
      (9, r'le signe (du )?tau\b|la señal (de la )?tau\b|segno (del )?tau\b|mark upon the foreheads'), (11, r'cœur de pierre|corazón de piedra|cuore di pietra|stony heart|heart of stone'),
      (18, r'l.âme qui (pèche|péchera).{0,20}mourra|el alma que pecare,? (ésa |esa )?morirá|l.anima che (pecca|peccherà).{0,20}morrà|the soul that sinneth,? it shall die'),
      (33, r'je ne veux (pas|point) la mort (du pécheur|de l.impie)|no quiero la muerte del (pecador|impío)|non (voglio|vuole) la morte (del peccatore|dell.empio)|(desire|will|have) not the death of (a|the) (sinner|wicked)|no pleasure in the death of the wicked'),
      (28, r'sceau de la ressemblance|tu eras el sello'), (34, r'malheur aux pasteurs|ay de los pastores|guai ai pastori|wo(e)? (be )?(to|unto) the shepherds|qui se paissaient eux.mêmes|se apacentaban a sí mismos'),
      (36, r'un cœur nouveau et un esprit nouveau|un corazón nuevo y un espíritu nuevo|un cuore nuovo (e|ed) uno spirito nuovo|a new heart and a new spirit|a new heart also will I give'),
      (37, r'ossements (arides|desséchés)|huesos secos|ossa (aride|secche)|dry bones|valley of (dry )?bones'),
      (44, r'porte (sera )?(close|fermée).{0,60}[EÉ]z[eé]chiel|puerta (será |estará )?cerrada.{0,60}Ezequiel|porta (sarà )?chiusa.{0,60}Ezechiele|gate shall be shut'),
      (47, r'eaux.{0,30}sortaient.{0,20}temple|aguas que salían del templo|acque che uscivano dal tempio|waters (issued|flowing) (out )?from.{0,30}(temple|threshold)')]
FR = [(c, re.compile(r.replace(' ', r'\s+'), re.I)) for c, r in FR]
LAT = [(c, v, r) for c, v, r in M.FRASES]
FIL = re.compile(r'Ez|Éz|Iez|Hiez')


def ht(p):
    b = C.ler(p)
    if '"content_one"' in b:
        out = []
        for m in re.finditer(r'"(content_one|content_two)"\s*:\s*"((?:[^"\\]|\\.)*)"', b, re.S):
            try:
                out.append(json.loads(f'"{m.group(2)}"', strict=False))
            except ValueError:
                out.append(m.group(2))
        b = '\n'.join(out)
    elif p.endswith('.html'):
        m = re.search(r'(?is)<main\b.*?</main>|<article\b.*?</article>', b)
        b = re.sub(r'(?is)<(script|style|nav|footer|header|head)\b.*?</\1>', ' ', m.group(0) if m else b)
    else:
        return b
    b = re.sub(r'(?i)<(br|/p|p|/h\d|h\d)\b[^>]*>', '\n', b)
    b = html.unescape(re.sub(r'<[^>]+>', ' ', b))
    return re.sub(r'\n\s*\n+', '\n\n', re.sub(r'[\xa0 \t]+', ' ', b)).strip()


def janela(t, i, j, antes=1100, depois=900):
    a = max(0, i - antes); b = min(len(t), j + depois)
    k = t.find('\n', a, i); a = k + 1 if k >= 0 else a
    k = t.rfind('\n', j, b); b = k if k > j else b
    return a, b


DIZ = re.compile(r'(?i)([eé]z[eé]ch?iel|ezequiel|ezechiele|ezekiel|ezechiel)')


FIM = re.compile(r'[.!?][»"”)]?(?=\s+[A-ZÀ-ÝÉ«“¿¡—])')


def varrer(autor, obra, fonte, t, out):
    t = re.sub(r'[ \t]+', ' ', t)
    if autor in ('afonso-ocr', 'bellarmino', 'granada'):
        t = re.sub(r'\b(Ez|Ezech|Ezec)\s?\. ?(\d) ?(\d)\s?\.', r'\1. \2\3.', t)
    hits = []
    if FIL.search(t):
        for c0, v, i, j, cit in M.citacoes(t):
            for c, vv in M.nossos(c0, v):
                hits.append((0, c, i, j, cit))
    low = t.lower()
    if autor not in ('teresinha', 'newman'):
        for c, v, r in LAT:
            hits += [(1, c, m.start(), m.end(), m.group(0)) for m in r.finditer(low)]
    for c, r in FR:
        hits += [(1, c, m.start(), m.end(), m.group(0)) for m in r.finditer(t)]
    vistos = collections.defaultdict(list)
    for pri, c, i, j, cit in sorted(hits):
        a, b = janela(t, i, j)
        if any(not (b < x or a > y) for x, y in vistos[c]):
            continue
        vistos[c].append((a, b))
        # leva 2: começa e termina em fim de frase (até 500 caracteres para cada lado)
        ant = list(FIM.finditer(t, max(0, a - 500), min(i, a + 200)))
        if ant:
            a = min(ant, key=lambda m: abs(m.end() - a)).end()
        dep = FIM.search(t, max(j, b - 1), b + 500)
        if dep:
            b = dep.start() + 1
        seg = t[a:b].strip()
        pts = M.pontos(c, seg)[0]
        frase = any(cc == c and r.search(seg) for cc, r in FR) or any(cc == c and r.search(seg.lower()) for cc, _, r in LAT)
        nomeia = bool(DIZ.search(t[max(a, i - 250):min(b, j + 150)]))
        trata = frase or pts >= 2 or nomeia or sum(1 for c0, v, *_ in M.citacoes(seg) for cc, _v in M.nossos(c0, v) if cc == c) >= 2
        score = 4 * frase + min(pts, 12) + 2 * nomeia + 2 * bool(M.EXPLICA.search(seg))
        out.append((autor, c, pri, obra, fonte, ' '.join(cit.split()), seg, trata, score))


if sys.argv[1] == 'varrer':
    k, N = int(sys.argv[2]), int(sys.argv[3])
    out, vist = [], set()
    for z, (autor, obra, fonte, p) in enumerate(F):
        if z % N != k:
            continue
        t = ht(p)
        if 'Internet Archive: Error' in t[:600] or '<title>Internet Archive: Error' in t[:3000]:
            continue
        if t.count('\ufffd') > 50:
            t = C.ler(p, 'cp1252')
        h = hashlib.md5(t[:5000].encode()).hexdigest()
        if h in vist:
            continue
        vist.add(h)
        varrer(autor, obra, fonte, t, out)
    json.dump(out, open(os.path.join(D, f'santos-{k}.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print(len(out), len(F))
    sys.exit()

def chave(tx):
    return hashlib.md5(re.sub(r'\W+', '', tx).encode()).hexdigest()[:10]


EXC = set(json.load(open(os.path.join(D, 'excluir.json')))) if os.path.exists(os.path.join(D, 'excluir.json')) else set()
achados = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(D, 'santos-[0-9].json'))):
    for autor, c, *x in json.load(open(f, encoding='utf-8')):
        achados[(autor, c)].append(x)
AUT = {'sales': ('São Francisco de Sales (1567–1622)', 'fr', 8), 'teresa': ('Santa Teresa de Jesus (1515–1582)', 'es', 8), 'joao-da-cruz': ('São João da Cruz (1542–1591)', 'es', 8), 'teresinha': ('Santa Teresa do Menino Jesus (1873–1897)', 'fr', 8),
       'montfort': ('São Luís Maria Grignion de Montfort (1673–1716)', 'fr', 8), 'vianney': ('São João Maria Vianney (1786–1859)', 'fr', 8), 'granada': ('Frei Luís de Granada (1504–1588; venerável, não canonizado)', 'es', 8),
       'bossuet': ('Jacques-Bénigne Bossuet (1627–1704; não é santo)', 'fr', 8), 'bellarmino': ('São Roberto Belarmino (1542–1621)', 'la', 8), 'newman': ('São John Henry Newman (1801–1890)', 'en', 8), 'afonso-ocr': ('Santo Afonso Maria de Ligório (1696–1787)', 'it', 8)}
for aut, (nome, ling, teto) in AUT.items():
    caps = {}
    for c in C.CAPS:
        todos = sorted(achados.get((aut, c), []), key=lambda x: (not x[5], -x[6], x[1]))
        if not todos:
            C.ausente(c, 'mod-santos', f'{nome}: nada sobre Ez {c} nos textos varridos (só parte das obras; citação ou frase célebre).')
            continue
        por, it, resto = collections.Counter(), [], []
        vist = []
        for x in todos:
            if chave(x[4]) in EXC:
                x[5] = False
            ch = re.sub(r'\W+', '', x[4].lower())
            meio = ch[max(0, len(ch) // 2 - 50):len(ch) // 2 + 50]
            if any(meio in o for o in vist):
                continue
            vist.append(ch)
            if x[5] and len(it) < teto and por[x[1]] < 3:
                it.append(x); por[x[1]] += 1
            else:
                resto.append(x)
        if not it:
            for x in resto[:6]:
                C.pista(c, 'mod-santos', f'{nome}, {x[1]}: «{x[3]}» (só cita, ou janela que não presta) — {x[2]}')
            continue
        caps[c] = len(it)
        C.gravar(c, f'{aut}-passagens-sobre-ezequiel', f'{nome}: passagens sobre Ezequiel {c}',
                 {'Autor': nome, 'Obra': '; '.join(sorted({x[1] for x in it}))[:600], 'Passagem': f'Ez {c}; {len(it)} trecho(s)', 'Edição': 'ver o rótulo de cada trecho (OCR ou texto digital)',
                  'Fonte': ' ; '.join(sorted({x[2] for x in it})), 'Cobre': f'só as janelas em volta das citações de Ez {c} (corte APROXIMADO)', 'Oriental': 'não', 'Língua': ling},
                 '\n\n'.join(f'**[{o}; achado por «{cit}»] — {fo}**\n\n{tx}' for _, o, fo, cit, tx, _, _ in it),
                 nota='Corte APROXIMADO por janela; OCR não corrigido. A referência foi lida da obra: conferir o versículo.' + (' Edição moderna: citação curta.' if aut == 'teresinha' else ''))
        for x in resto[:8]:
            C.pista(c, 'mod-santos', f'{nome}, {x[1]}: «{x[3]}» — {x[2]}')
        if len(resto) > 8:
            C.pista(c, 'mod-santos', f'{nome}: mais {len(resto) - 8} trecho(s) sobre Ez {c} fora do teto.')
    M.registrar(f'ez-mod-santos:{aut}', nome, caps, f'trechos por cap {caps}; janelas, corte aproximado')
    print(aut, len(caps), sum(caps.values()))
C.gravar_extras('mod-santos')
C.finalizar()

