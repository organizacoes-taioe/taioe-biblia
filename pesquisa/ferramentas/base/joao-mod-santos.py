"""Santos e autores modernos sobre João, nos textos em cache: janelas em volta da citação («Joan. xvii, 3», «Jn 17,3», «S. Jean, ch. XVII»).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/joao-mod-santos.py varrer K N
    systemd-run ... joao-mod-santos.py gravar
"""
import collections, glob, hashlib, html, importlib, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _joao_comum as C
M = importlib.import_module('joao-mod-comum')
CA = os.path.join(C.RAIZ, 'cache')
D = os.path.join(C.CACHE, 'modernos', 'santos')
os.makedirs(D, exist_ok=True)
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



CIT = re.compile(r'(?<![\wÀ-ÿ])(?<![I123] )(?<![123] \()(?:Joannis|Joannes|Joann|Joan|Ioannis|Ioann|Ioan|Jean|Juan|Giovanni|Gv|Jn|John|Jo)\b\.?\s*[,;:(]?\s*(?:(?:ch(?:ap(?:itre)?)?|c(?:ap(?:ítulo|itolo|\.)?)?)\.?\s*)?(?P<c>[IVXL]+(?![\wÀ-ÿ])|[ivxl]+(?![\wÀ-ÿ])|\d{1,2}(?!\d))(?:\s*[,.:]?\s*(?:v(?:ers)?\.\s*)?(?P<v>\d{1,2})(?!\d))?')


def citacoes(t):
    for m in CIT.finditer(t):
        s = m.group('c')
        try:
            c = int(s) if s.isdigit() else C.romano(s)
        except KeyError:
            continue
        if 1 <= c <= 21:
            yield c, m.start(), m.end(), ' '.join(m.group(0).split())


FIM = re.compile(r'[.!?][»"”)]?(?=\s+[A-ZÀ-ÝÉ«“¿¡—])')
EXPL = re.compile(r'(?i)c.est.à.dire|c.est-à-dire|es decir|cioè|that is\b|meaning|id est|hoc est|significa|signifie|enseigne|enseña|insegna|teaches|parole|palabra|words')


def janela(t, i, j, antes=1100, depois=900):
    a = max(0, i - antes); b = min(len(t), j + depois)
    ant = list(FIM.finditer(t, max(0, a - 300), min(i, a + 200)))
    if ant:
        a = min(ant, key=lambda m: abs(m.end() - a)).end()
    dep = FIM.search(t, max(j, b - 1), b + 500)
    if dep:
        b = dep.start() + 1
    return a, b


def varrer(autor, obra, fonte, t, out):
    t = re.sub(r'[ \t]+', ' ', t)
    if not any(k in t for k in ('Joa', 'Ioa', 'Jn', 'Jean', 'Juan', 'Giov', 'John', 'Jo.', 'Gv')):
        return
    vistos = collections.defaultdict(list)
    for c, i, j, cit in citacoes(t):
        a, b = janela(t, i, j)
        if any(not (b < x or a > y) for x, y in vistos[c]):
            continue
        vistos[c].append((a, b))
        seg = t[a:b].strip()
        perto = sum(1 for c0, *_ in citacoes(seg) if c0 == c)
        score = min(perto, 4) * 3 + min(len(EXPL.findall(seg)), 4) * 2
        out.append((autor, c, 0, obra, fonte, cit, seg, len(seg) > 600, score))


if sys.argv[1] == 'varrer':
    k, N = int(sys.argv[2]), int(sys.argv[3])
    out, vist = [], set()
    for z, (autor, obra, fonte, p) in enumerate(F):
        if z % N != k:
            continue
        t = ht(p)
        if '<title>Internet Archive: Error' in t[:3000]:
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
AUT = {'sales': ('São Francisco de Sales (1567–1622)', 'fr', 8), 'teresa': ('Santa Teresa de Jesus (1515–1582)', 'es', 8), 'joao-da-cruz': ('São João da Cruz (1542–1591)', 'es', 8), 'teresinha': ('Santa Teresa do Menino Jesus (1873–1897)', 'fr', 8),
       'montfort': ('São Luís Maria Grignion de Montfort (1673–1716)', 'fr', 8), 'vianney': ('São João Maria Vianney (1786–1859)', 'fr', 8), 'granada': ('Frei Luís de Granada (1504–1588; venerável, não canonizado)', 'es', 8),
       'bossuet': ('Jacques-Bénigne Bossuet (1627–1704; não é santo)', 'fr', 8), 'bellarmino': ('São Roberto Belarmino (1542–1621)', 'la', 8), 'newman': ('São John Henry Newman (1801–1890)', 'en', 8), 'afonso-ocr': ('Santo Afonso Maria de Ligório (1696–1787)', 'it', 8)}
for aut, (nome, ling, teto) in AUT.items():
    caps = {}
    for c in C.CAPS:
        todos = sorted(achados.get((aut, c), []), key=lambda x: (not x[5], -x[6], x[1]))
        if not todos:
            continue
        por, it, resto, vist = collections.Counter(), [], [], []
        for x in todos:
            ch = re.sub(r'\W+', '', x[4].lower())
            meio = ch[max(0, len(ch) // 2 - 50):len(ch) // 2 + 50]
            if any(meio in o for o in vist):
                continue
            vist.append(ch)
            if x[5] and len(it) < (12 if c == 1 else teto) and por[x[1]] < 3:
                it.append(x); por[x[1]] += 1
            else:
                resto.append(x)
        for x in resto[:4]:
            C.pista(c, 'mod-santos', f'{nome}, {x[1]}: «{x[3]}» — {x[2]}')
        if len(resto) > 4:
            C.pista(c, 'mod-santos', f'{nome}: mais {len(resto) - 4} trecho(s) sobre Jo {c} fora do teto.')
        if not it:
            continue
        caps[c] = len(it)
        C.gravar(c, f'{aut}-passagens', f'{nome}: passagens sobre João {c}',
                 {'Autor': nome, 'Obra': '; '.join(sorted({x[1] for x in it}))[:600], 'Passagem': f'Jo {c}; {len(it)} trecho(s)', 'Edição': 'ver o rótulo de cada trecho (OCR ou texto digital)',
                  'Fonte': ' ; '.join(sorted({x[2] for x in it})), 'Cobre': f'só as janelas em volta das citações de Jo {c} (corte APROXIMADO)', 'Oriental': 'não', 'Língua': ling},
                 '\n\n'.join(f'**[{o}; achado por «{cit}»] — {fo}**\n\n{tx}' for _, o, fo, cit, tx, _, _ in it),
                 nota='Corte APROXIMADO por janela; OCR não corrigido; pode haver trecho que só cita.' + (' Edição moderna: citação curta.' if aut == 'teresinha' else ''))
    M.registrar(f'joao-mod-santos:{aut}', nome, caps, f'trechos por cap {sum(caps.values())}; janelas, corte aproximado', len(caps))
    print(aut, len(caps), sum(caps.values()))
C.gravar_extras('mod-santos')
C.finalizar()
