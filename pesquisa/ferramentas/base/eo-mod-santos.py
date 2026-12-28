"""Santos e autores modernos sobre o Eclesiástico, nos textos em cache (e nos que este grupo baixou para
cache/eclesiastico/modernos/santos/): Francisco de Sales, Teresa, João da Cruz, Teresinha, Montfort, Vianney, Belarmino, Granada,
Bossuet, Afonso (os arquivos soltos; a concordância do IntraText é do eo-mod-afonso.py).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/eo-mod-santos.py varrer K N
    systemd-run ... eo-mod-santos.py gravar

Janela em volta da citação («Eccli.», «Si», «Ecclésiastique»…) ou de frase célebre (APROXIMADO; OCR não corrigido).
"""
import collections, glob, hashlib, html, importlib.util, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _eclesiastico_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'eo-mod-comum.py'))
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
mais('bellarmino', 'eclesiastico/modernos/santos/bell06.txt', 'Opera omnia (Vivès) t. 6, De gratia et libero arbitrio', 'https://archive.org/details/operaomnia06bell_0')
for f, o, u in (('eclesiastico/modernos/santos/glorie1.txt', 'Le glorie di Maria I (OCR ruim)', 'https://archive.org/details/bub_gb_tFbpkZjA_TIC'), ('eclesiastico/modernos/santos/glorie2.txt', 'Le glorie di Maria II (OCR ruim)', 'https://archive.org/details/bub_gb_nb96f0yI5wMC')):
    mais('afonso-ocr', f, o, u)

FR = [(3, r'aime le (péril|danger),? (y )?(périra|tombera)|ama(re)? il pericolo|ama el peligro|ame el peligro'), (6, r'ami fidèle est (une|un)|amico fedele|amigo fiel'), (7, r'souviens[- ]toi de (tes|vos) (dernières|fins)|memorare novissima|acuérdate de tus postrimerías|ricordati de[ ’\']+(tuoi )?novissimi'),
      (10, r'commencement de tout péché|principio de todo pecado|principio d.ogni peccato'), (11, r'ne loue[zs]? (aucun|personne|point l.homme)[^.]{0,30}avant sa mort|antes de la muerte no alabes'), (15, r'(mis|posé) devant (toi|vous) (le feu et l.eau|la vie et la mort)|dejó en (la )?mano de su consejo'),
      (19, r'méprise les petites choses|menosprecia las cosas pequeñas|sprezza le (cose )?piccole'), (24, r'qui me boiv?t (aura|auront) encore soif|madre del amor hermoso|mère du bel amour'), (27, r'vases du potier'), (38, r'honore[zr]? le médecin|honra al médico'), (41, r'ô mort,? que (ton souvenir|ta mémoire) est am[eè]re|oh muerte,? cu[aá]n amarga')]
FR = [(c, re.compile(r.replace(' ', r'\s+'), re.I)) for c, r in FR]
LAT = [(c, v, r) for c, v, r in M.FRASES]
FIL = re.compile(r'Eccli|Ecclus|Ecclés|Eccle?s?i[aá]st|\bSi\s\d|Sirac|Eccl\.', re.I)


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


def varrer(autor, obra, fonte, t, out):
    t = re.sub(r'[ \t]+', ' ', t)
    t = re.sub(r'\bEc[ce](?:ii|H|U|Ii|lt|lî|lii)\b\.?,?', 'Eccli.', t)   # OCR de «Eccli.»
    hits = []
    if FIL.search(t):
        for c, v, i, j, cit, amb in M.citacoes(t):
            if amb and C.cap_vg(t[max(0, i - 600):j + 300], palavras=None).get(c, 0) < 3:
                continue   # «Eccl.»: quase sempre Eclesiastes nos modernos, salvo se o texto confere
            hits.append((0, c, i, j, cit))
    low = t.lower()
    if autor not in ('teresinha',):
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
        out.append((autor, c, pri, obra, fonte, ' '.join(cit.split()), t[a:b].strip()))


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

achados = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(D, 'santos-[0-9].json'))):
    for autor, c, *x in json.load(open(f, encoding='utf-8')):
        achados[(autor, c)].append(x)
AUT = {'sales': ('São Francisco de Sales (1567–1622)', 'fr', 12), 'teresa': ('Santa Teresa de Jesus (1515–1582)', 'es', 8), 'joao-da-cruz': ('São João da Cruz (1542–1591)', 'es', 12), 'teresinha': ('Santa Teresa do Menino Jesus (1873–1897)', 'fr', 8),
       'montfort': ('São Luís Maria Grignion de Montfort (1673–1716)', 'fr', 12), 'vianney': ('São João Maria Vianney (1786–1859)', 'fr', 8), 'granada': ('Frei Luís de Granada (1504–1588; venerável, não canonizado)', 'es', 10),
       'bossuet': ('Jacques-Bénigne Bossuet (1627–1704; não é santo)', 'fr', 10), 'bellarmino': ('São Roberto Belarmino (1542–1621)', 'la', 10), 'afonso-ocr': ('Santo Afonso Maria de Ligório (1696–1787)', 'it', 6)}
for aut, (nome, ling, teto) in AUT.items():
    caps = {}
    for c in C.CAPS:
        todos = sorted(achados.get((aut, c), []), key=lambda x: (x[0], x[1]))
        if not todos:
            C.ausente(c, 'mod-santos', f'{nome}: nada sobre Eclo {c} nos textos varridos (só parte das obras; citação ou frase célebre).')
            continue
        por, it, resto = collections.Counter(), [], []
        for x in todos:
            if len(it) < teto and por[x[1]] < 3:
                it.append(x); por[x[1]] += 1
            else:
                resto.append(x)
        caps[c] = len(it)
        C.gravar(c, f'{aut}-passagens-sobre-eclesiastico', f'{nome}: passagens sobre Eclesiástico {c}',
                 {'Autor': nome, 'Obra': '; '.join(sorted({x[1] for x in it}))[:600], 'Passagem': f'Eclo {c}; {len(it)} trecho(s)', 'Edição': 'ver o rótulo de cada trecho (OCR ou texto digital)',
                  'Fonte': ' ; '.join(sorted({x[2] for x in it})), 'Cobre': f'só as janelas em volta das citações de Eclo {c} (corte APROXIMADO)', 'Oriental': 'não', 'Língua': ling},
                 '\n\n'.join(f'**[{o}; achado por «{cit}»] — {fo}**\n\n{tx}' for _, o, fo, cit, tx in it),
                 nota='Corte APROXIMADO por janela; OCR não corrigido. A referência foi lida da obra: conferir o versículo.' + (' Edição moderna: citação curta.' if aut == 'teresinha' else ''))
        for x in resto[:8]:
            C.pista(c, 'mod-santos', f'{nome}, {x[1]}: «{x[3]}» — {x[2]}')
        if len(resto) > 8:
            C.pista(c, 'mod-santos', f'{nome}: mais {len(resto) - 8} trecho(s) sobre Eclo {c} fora do teto.')
    M.registrar(f'eo-mod-santos:{aut}', nome, caps, f'trechos por cap {caps}; janelas, corte aproximado')
    print(aut, len(caps), sum(caps.values()))
C.gravar_extras('mod-santos')
C.finalizar()
