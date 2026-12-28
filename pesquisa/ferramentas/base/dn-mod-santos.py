"""Santos e autores modernos sobre Jeremias, nos textos em cache: Francisco de Sales, Teresa, João da Cruz, Teresinha, Montfort,
Vianney, Belarmino, Granada, Bossuet, Newman, Afonso (a Novena del santo Natale por OCR, archive.org bub_gb_MmLpQ4XkXdEC, em
cache/isaias/modernos/santos/novena.txt, e as Glorie; a concordância do IntraText é do dn-mod-afonso.py).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/dn-mod-santos.py varrer K N
    systemd-run ... dn-mod-santos.py gravar

Janela em volta da citação («Is.», «Isa.», «Isaïe»…) ou de frase célebre (APROXIMADO; OCR não corrigido).
"""
import collections, glob, hashlib, html, importlib.util, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _daniel_comum as C
C.CAPS = list(range(1, 15))
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'dn-mod-comum.py'))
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
mais('newman', 'daniel/modernos/santos/newman/*.html', '{n}', 'https://www.newmanreader.org/works/')
mais('afonso-ocr', 'isaias/modernos/santos/novena.txt', 'Novena del santo Natale (OCR)', 'https://archive.org/details/bub_gb_MmLpQ4XkXdEC')
for f, o, u in (('eclesiastico/modernos/santos/glorie1.txt', 'Le glorie di Maria I (OCR ruim)', 'https://archive.org/details/bub_gb_tFbpkZjA_TIC'), ('eclesiastico/modernos/santos/glorie2.txt', 'Le glorie di Maria II (OCR ruim)', 'https://archive.org/details/bub_gb_nb96f0yI5wMC')):
    mais('afonso-ocr', f, o, u)

FR = [(2, r'pierre (détachée|qui se détacha).{0,30}(montagne)|piedra (desprendida|cortada) (del|sin)|pietra staccata|stone (was )?cut out (of the mountain )?without hands'), (3, r'trois (jeunes (hommes|gens)|enfants) (dans|en) la fournaise|tres (jóvenes|mancebos|niños) (en|del) (el )?horno|tre (giovani|fanciulli) nella (fornace)|three (holy )?children|fiery furnace'), (4, r'rachet(e|ez) (tes|vos) péchés par (des|les|tes) aumônes|redime tus pecados con limosnas|redimi i tuoi peccati (con|colle) (le )?limosine|redeem thou thy sins with alms'), (7, r'(l.)?Ancien des jours|Anciano de (los )?días|Antico (de.|dei) giorni|Ancient of days'), (9, r'homme de désirs|varón de deseos|uomo di desiderj|soixante.dix semaines|setenta semanas|seventy weeks|abomination de la désolation|abominación de la desolación|abomination of desolation'), (12, r'brilleront comme (la splendeur|des étoiles)|resplandecerán como|risplenderanno come'), (13, r'chaste Sus[ae]nne|casta Susana|casta Susanna')]
FR = [(c, re.compile(r.replace(' ', r'\s+'), re.I)) for c, r in FR]
LAT = [(c, v, r) for c, v, r in M.FRASES]
FIL = re.compile(r'Dan|Dn\s?\d')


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


DIZ = re.compile(r'(?i)\bdanie[l]')


FIM = re.compile(r'[.!?][»"”)]?(?=\s+[A-ZÀ-ÝÉ«“¿¡—])')


def varrer(autor, obra, fonte, t, out):
    t = re.sub(r'[ \t]+', ' ', t)
    if autor in ('afonso-ocr', 'bellarmino', 'granada'):
        t = re.sub(r'\b(Dan|Dn)\s?\. ?(\d) ?(\d)\s?\.', r'\1. \2\3.', t)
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
            C.ausente(c, 'mod-santos', f'{nome}: nada sobre Dn {c} nos textos varridos (só parte das obras; citação ou frase célebre).')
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
            if x[5] and len(it) < 12 and por[x[1]] < 3:
                it.append(x); por[x[1]] += 1
            else:
                resto.append(x)
        if not it:
            for x in resto[:6]:
                C.pista(c, 'mod-santos', f'{nome}, {x[1]}: «{x[3]}» (só cita, ou janela que não presta) — {x[2]}')
            continue
        caps[c] = len(it)
        C.gravar(c, f'{aut}-passagens-sobre-daniel', f'{nome}: passagens sobre Daniel {c}',
                 {'Autor': nome, 'Obra': '; '.join(sorted({x[1] for x in it}))[:600], 'Passagem': f'Dn {c}; {len(it)} trecho(s)', 'Edição': 'ver o rótulo de cada trecho (OCR ou texto digital)',
                  'Fonte': ' ; '.join(sorted({x[2] for x in it})), 'Cobre': f'só as janelas em volta das citações de Dn {c} (corte APROXIMADO)', 'Oriental': 'não', 'Língua': ling},
                 '\n\n'.join(f'**[{o}; achado por «{cit}»] — {fo}**\n\n{tx}' for _, o, fo, cit, tx, _, _ in it),
                 nota='Corte APROXIMADO por janela; OCR não corrigido. A referência foi lida da obra: conferir o versículo.' + (' Edição moderna: citação curta.' if aut == 'teresinha' else ''))
        for x in resto[:8]:
            C.pista(c, 'mod-santos', f'{nome}, {x[1]}: «{x[3]}» — {x[2]}')
        if len(resto) > 8:
            C.pista(c, 'mod-santos', f'{nome}: mais {len(resto) - 8} trecho(s) sobre Dn {c} fora do teto.')
    M.registrar(f'dn-mod-santos:{aut}', nome, caps, f'trechos por cap {caps}; janelas, corte aproximado')
    print(aut, len(caps), sum(caps.values()))
C.gravar_extras('mod-santos')
C.finalizar()


# Newman, as quatro preleções sobre o Anticristo (Tract 83), inteiras, em Dn 7
partes = []
for i in range(1, 5):
    t = ht(os.path.join(C.CACHE, 'modernos', 'santos', 'newman', f'antichrist{i}.html'))
    a = t.find('The Patristical Idea')
    partes.append(f'## Lecture {i}\n\n' + t[max(a, 0):])
C._ESCRITOS.clear()
C.gravar(7, 'newman-antichrist', 'São John Henry Newman: The Patristical Idea of Antichrist (quatro preleções; Dn 7 e 2 Ts 2)',
         {'Autor': 'São John Henry Newman (1801–1890)', 'Obra': 'Discussions and Arguments, II (Tract 83, escrito ainda anglicano)', 'Passagem': 'Dn 7; 11–12; as quatro preleções', 'Edição': 'newmanreader.org', 'Fonte': 'https://www.newmanreader.org/works/arguments/antichrist/lecture1.html',
          'Cobre': 'as quatro preleções inteiras', 'Oriental': 'não', 'Língua': 'en'}, '\n\n'.join(partes))
print('antichrist ok', sum(map(len, partes)))
