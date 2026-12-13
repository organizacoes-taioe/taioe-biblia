"""Padres gregos que tocam em I Reis de passagem: trechos achados por palavra-chave e por citação da LXX (Elias, Acab, Jezabel, Nabot, Sarepta, Miqueias, Salomão e o templo, o juízo das duas mulheres, a rainha de Sabá,
as mulheres de Salomão, Jeroboão e os bezerros, Roboão, Abisag), por capítulo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 1rs-gregos-padres.py

Obras (PDFs da «Ψηφιακή Πατρολογία», khazarzar fora do ar em 12/2026; cópias do Wayback Machine de 2024): já extraídas em pesquisa/cache/2samuel/g-*.pdf.txt (Basílio, Nissa, Atanásio, Pseudo-Atanásio, Nazianzo; lidas de lá)
e, para Crisóstomo, 29 obras pequenas baixadas para cache/1reis/cris1-*.pdf.txt (esmola, paciência, Lázaro, viúvas, profetas…; só passagens; as três homilias sobre Elias estão em 1rs-gregos-crisostomo.py).
MÉTODO: (1) janelas de ~1400 caracteres em volta de cada ocorrência de palavra-chave (texto sem acentos, minúsculo, com limite de palavra), fundidas se próximas e atribuídas ao capítulo pelo contexto (REGRAS; sem contexto
que decida, a ocorrência é descartada: «Elias» sozinho não basta, e «ἡλίου» (sol) não se confunde porque Elias exige também palavra do episódio); (2) citações da LXX de 3 Reinos: grupos de ≥6 quatro-gramas distintos (C.pontuar)
na mesma região de ≤40 palavras, sempre do mesmo capítulo; (3) Pseudo-Atanásio, Synopsis scripturae sacrae: o resumo do livro «Βασιλεῖαι τρίτη καὶ τετάρτη» (3 Reinos), em frases por capítulo.
Aproximado: a janela é do trecho encontrado, não do trecho inteiro que comenta o capítulo; ler o contexto no PDF antes de citar.
"""
import os, re, sys, glob, unicodedata, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C

B = 'http://web.archive.org/web/2024id_/http://khazarzar.skeptik.net/pgm/PG_Migne/'
NOTA = ('Trechos de máquina: a janela em volta de cada ocorrência (entre «[…]» quando o corte é no meio da frase). Texto da «Ψηφιακή Πατρολογία» (Univ. do Egeu) da PG, domínio público; as marcas '
        'numéricas («5.118», «29.395») são páginas/colunas da edição; hifens e espaços no meio de palavras são da digitação. O contexto completo está no PDF citado em Fonte.')
PASTAS = {'Basílio': 'Basilius Caesariensis_PG 29-32', 'Nissa': 'Gregory of Nyssa_PG 44-46', 'Atanásio': 'Athanasius the Great of Alexandria_ PG 25-28', 'Nazianzo': 'Gregory of Nazianzus_PG 35-38',
          'Crisóstomo': 'John Chrysostom_PG 47-64'}
AUT = {'Basílio': 'São Basílio de Cesareia (c. 330–379)', 'Nissa': 'São Gregório de Nissa (c. 335–c. 395)', 'Atanásio': 'Santo Atanásio de Alexandria (c. 296–373)',
       'PsAtanásio': 'Pseudo-Atanásio (obra atribuída a Santo Atanásio, de autoria incerta)', 'Nazianzo': 'São Gregório de Nazianzo (329–390)', 'Crisóstomo': 'São João Crisóstomo (c. 349–407; obras atribuídas: conferir)'}
VOL = {'Basílio': '29–32', 'Nissa': '44–46', 'Atanásio': '25–28', 'PsAtanásio': '28', 'Nazianzo': '35–38', 'Crisóstomo': '47–64'}
# (arquivo sem «g-»/«.pdf.txt», autor, título)
G_OBRAS = [('homiliae-super-psalmos', 'Basílio', 'Homiliae super Psalmos'), ('homilia-in-psalmum-xxxvii-1', 'Basílio', 'Homilia in Psalmum XXXVII (atribuída)'),
           ('homilia-dicta-tempore-famis-et-siccitatis', 'Basílio', 'Homilia dicta tempore famis et siccitatis'), ('homilia-in-illud-attende-tibi-ipsi', 'Basílio', 'Homilia in illud Attende tibi ipsi'),
           ('homilia-adversus-eos-qui-irascuntur', 'Basílio', 'Homilia adversus eos qui irascuntur'), ('homilia-de-gratiarum-actione', 'Basílio', 'Homilia de gratiarum actione'),
           ('homilia-de-invidia', 'Basílio', 'Homilia de invidia'), ('homilia-de-misericordia-et-judicio', 'Basílio', 'Homilia de misericordia et judicio'), ('homilia-de-paenitentia', 'Basílio', 'Homilia de paenitentia'),
           ('homilia-in-psalmum-cxv', 'Basílio', 'Homilia in Psalmum CXV'), ('homilia-in-psalmum-cxxii', 'Basílio', 'Homilia in Psalmum CXXII'), ('in-psalmum-xxviii', 'Basílio', 'Homilia in Psalmum XXVIII'),
           ('in-inscriptiones-psalmorum', 'Nissa', 'In inscriptiones Psalmorum'), ('de-vita-mosis', 'Nissa', 'De vita Moysis'), ('de-pauperum-amore', 'Nissa', 'De pauperum amore'),
           ('de-perfectione-christiana-ad-olympium-monachum', 'Nissa', 'De perfectione christiana ad Olympium monachum'), ('in-sanctum-pascha', 'Nissa', 'In sanctum Pascha'), ('in-sancta-lumina', 'Nissa', 'In sancta lumina'),
           ('de-pace-i', 'Nissa', 'De pace I'), ('de-pace-iii', 'Nissa', 'De pace III'), ('de-pythonissa-ad-theodosium-episcopum', 'Nissa', 'De pythonissa ad Theodosium episcopum'),
           ('expositiones-in-psalmos', 'Atanásio', 'Expositiones in Psalmos'), ('epistula-ad-marcellinum-de-interpretatione-psalmorum', 'Atanásio', 'Epistula ad Marcellinum'),
           ('orationes-contra-arianos', 'Atanásio', 'Orationes contra Arianos'), ('apologia-ad-constantium-imperatorem', 'Atanásio', 'Apologia ad Constantium'), ('apologia-de-fuga-sua', 'Atanásio', 'Apologia de fuga sua'),
           ('epistula-festalis-xxxix', 'Atanásio', 'Epistula festalis 39'), ('quaestiones-in-scripturam-sacram', 'PsAtanásio', 'Quaestiones in Scripturam sacram'), ('quaestiones-aliae', 'PsAtanásio', 'Quaestiones aliae'),
           ('doctrina-ad-antiochum-ducem', 'PsAtanásio', 'Doctrina ad Antiochum ducem'), ('apologetica', 'Nazianzo', 'Oratio 2 (Apologetica de fuga sua)'),
           ('funebris-in-laudem-caesarii-fratris-oratio', 'Nazianzo', 'Oratio 7 (Funebris in laudem Caesarii fratris)'), ('funebris-oratio-in-laudem-basilii-magni-caesareae-in-cappado', 'Nazianzo', 'Oratio 43 (Funebris in laudem Basilii)'),
           ('contra-julianum-imperatorem-i', 'Nazianzo', 'Oratio 4 (Contra Julianum I)'), ('de-moderatione-in-disputando', 'Nazianzo', 'Oratio 32 (De moderatione in disputando)'),
           ('in-laudem-heronis-philosophi-1', 'Nazianzo', 'Oratio 25 (In laudem Heronis philosophi)')]
CRIS = ['De siccitate', 'De pseudoprophetis', 'De prophetiarum obscuritate', 'De jejunio et eleemosyna', 'De eleemosyna', 'De eleemosyna_-', 'De eleemosyna_-_-', 'De eleemosyna_-_', 'De eleemosyna_', 'De Lazaro',
        'De Lazaro et divite', 'In Lazarum i', 'In Lazarum ii', 'In Lazarum iii', 'De patientia sermo 1', 'De patientia sermo 2', 'De Maccabeis', 'Comparatio regis et monachi', 'De perfecta caritate',
        'In illud Attendite ne eleemosynam vestram faciatis coram hom', 'Ad viduam juniorem', 'In illud Vidua eligatur', 'De futurae vitae deliciis', 'De profectu evangelii', 'In natale sancti Joannis prophetae',
        'De Davide et Saule', 'In illud Vidi dominum', 'De patientia et de consummatione huius saeculi', 'In filium viduae']

SEP = r'(?<![α-ω])'
ELIAS_CTX = r'προφητ|σαρεπτ|σαρεφθ|χηρα|κορακ|καρμηλ|βααλ|αχααβ|αχαβ|ιεζαβελ|ελισσαι|ομβρ|υετ|δροσ|ουρανον? κλει|ανομβρ|αυχμ|χωρηβ|μηλωτ|πυρ.{0,40}ουρανοθεν'


def cap_elias(ctx):
    r = []
    if re.search(r'σαρεπτ|σαρεφθ|χηρα|κορακ|ομβρ|υετο|δροσ|ανομβρ|αυχμ|λιμ|τρια ετη|ουρανον? κλει|κλει[σσ]\w* ο?ουραν|χειμαρρ|αλευρ|υδρια|καψακ', ctx):
        r.append(17)
    if re.search(r'καρμηλ|βααλ|ιερει[ςσ]? του βααλ|πυρ.{0,40}(?:ουρανοθεν|καταβ)|θυσιαστ|νεφελ|ψευδοπροφ|χωλαιν', ctx):
        r.append(18)
    if re.search(r'χωρηβ|σπηλαι|ελισσαι|μηλωτ|εγκρυφ|ιεζαβελ|ιουνιπ|ραθμ|τεσσαρακοντα ημερ|αυρα λεπτ|φωνη αυρα', ctx):
        r.append(19)
    if re.search(r'ναβου|αμπελων', ctx):
        r.append(21)
    return r


def cap_acab(ctx):
    r = []
    if re.search(r'ναβου|αμπελω|αμπελον', ctx): r.append(21)
    if re.search(r'μιχαι|ψευδοπροφ|σεδεκι|ραμωθ|σιεκι|γαλααδ', ctx): r.append(22)
    if re.search(r'βεναδ|αδερ|σιρια|συρι', ctx): r.append(20)
    if re.search(r'ηλι.{0,200}(?:ομβρ|αυχμ|κορακ|σαρεπτ|καρμηλ)|(?:ομβρ|αυχμ|κορακ|σαρεπτ|καρμηλ).{0,200}ηλι', ctx): r += [17, 18]
    if not r and re.search(r'ιεζαβελ|σιδωνι|βααλ|εθβααλ', ctx): r.append(16)
    return sorted(set(r))


def cap_jez(ctx):
    r = []
    if re.search(r'ναβου|αμπελ', ctx): r.append(21)
    if re.search(r'ηλι.{0,300}(?:φυγ|απειλ|σπηλαι|χωρηβ|ευχ)|(?:φυγ|απειλ).{0,300}ηλι', ctx): r.append(19)
    if re.search(r'προφητ.{0,80}(?:απεκτειν|ανειλ|ανηρ|σφαζ|φονευ)|βααλ|καρμηλ', ctx): r.append(18)
    if not r: r.append(16)
    return sorted(set(r))


REGRAS = [
    (SEP + r'ηλι(?:ας|αν|α|ου)(?![α-ω])', lambda ctx: cap_elias(ctx) if re.search(ELIAS_CTX, ctx) else []),
    (SEP + r'αχα+β(?![α-ω])|αχαβ', cap_acab),
    (SEP + r'ναβου[θτ]|ναβωθ', lambda ctx: [21]),
    (SEP + r'ιεζαβελ', cap_jez),
    (SEP + r'(?:σαρεπτ|σαρεφθ|σαρεπθ)', lambda ctx: [17]),
    (SEP + r'μιχαι(?:ας|αν|ου)(?![α-ω])', lambda ctx: [22] if re.search(r'αχα|ψευδοπροφ|σεδεκι|ραμωθ|πνευμα ψευδ|ιωσαφατ', ctx) else []),
    (SEP + r'(?:καρμηλ)', lambda ctx: [18] if re.search(r'ηλι|βααλ|προφητ|πυρ', ctx) else []),
    (SEP + r'χωρηβ', lambda ctx: [19] if re.search(r'ηλι|σπηλαι|αυρα', ctx) else []),
    (SEP + r'σολομ[ωο]|σαλομ[ωο]', lambda ctx: sorted(set(
        ([3] if re.search(r'δυο γυναικ|δυο πορν|δυο εταιρ|ρομφαι.{0,60}παιδι|παιδι.{0,60}(?:διχα|διελ|ρομφαι)|διχοτομ', ctx) else []) +
        ([10] if re.search(r'βασιλισσα (?:του )?νοτου|βασιλισσα σαβα|σαβα|νοτου', ctx) else []) +
        ([11] if re.search(r'πολλας γυναικ|γυναικ.{0,50}(?:αλλοφυλ|ειδωλ|ειδωλολατρ)|εξεκλιναν.{0,30}καρδι|ανεπεισαν|εταιρ.{0,40}(?:σολομ|σαλομ)|(?:σολομ|σαλομ).{0,80}(?:εξεκλιν|πεπτωκ|επεσεν|πτωσ|ηττηθη).{0,60}γυναικ|ειδωλοις.{0,60}θυμια', ctx) else []) +
        ([8] if re.search(r'ο ουρανος και ο ουρανος του ουρανου|ουρανος του ουρανου|ει αληθως οικησει|ο θεος.{0,40}επι της γης.{0,60}ναον|ευχη.{0,40}ναο|προσευχ.{0,60}ναο|εγκαινι', ctx) else []) +
        ([6, 7] if re.search(r'(?:ωκοδομησε|οικοδομησ\w*|ανεστησ\w*|κατεσκευασ\w*).{0,40}(?:τον )?(?:ναον|οικον τω κυριω)|ναον.{0,40}(?:ωκοδομ|οικοδομ)|αξινη.{0,40}σιδηρ|σιδηρου.{0,20}ουκ ηκουσθ|ουκ ηκουσθη.{0,30}σιδηρ', ctx) else []) +
        ([4, 5] if re.search(r'τρισχιλι\w* παραβολ|παραβολ\w*.{0,30}τρισχιλ|ξυλων.{0,40}κεδρ.{0,30}λιβαν|κεδρου.{0,30}υσσωπ|ως η αμμος', ctx) else []) +
        ([3] if re.search(r'γαβαων.{0,80}(?:σοφι|καρδια|αιτ)|(?:αιτησ|ητησ)\w*.{0,60}σοφι.{0,60}(?:σολομ|σαλομ)|(?:σολομ|σαλομ).{0,60}(?:αιτησ|ητησ)\w*.{0,60}σοφι|καρδιαν ακουειν|φρονησιν και πλατος', ctx) else []))) ),
    (SEP + r'ιεροβοα[μν]', lambda ctx: sorted(set(([12] if re.search(r'μοσχ|δαμαλ|βαιθηλ|δαν(?![α-ω])|σαμαρει|αποστασ|σχισμ|σχιζ', ctx) else []) + ([13] if re.search(r'ξηραν|παρεθη|ανδρα του θεου|ανθρωπος του θεου|θυσιαστηρι.{0,40}ερρ|ερραγη', ctx) else []) + ([11, 14] if re.search(r'αχια|σηλωνιτ|ιματι|ρηγμ', ctx) else [])))),
    (SEP + r'ροβοα[μν]', lambda ctx: [12] if re.search(r'συμβουλ|νεων|γεροντ|σκορπι|παχυτ|μικρου δακτυλ|βαρυτ|ζυγ|σικιμ|σχισμ|αποστασ|διαιρεσ|διαιρη|δεκα φυλ', ctx) else []),
    (SEP + r'(?:αβισα[γκ]|σουναμιτ|σουμανιτ|σωμανιτ)', lambda ctx: [1] if re.search(r'δαβιδ|γηρ|θερμα|ψυχ.{0,40}δαβιδ|παρθεν', ctx) and not re.search(r'ελισσαι.{0,100}(?:υιον|παιδα|ηγειρ)|(?:υιον|παιδα).{0,100}ελισσαι', ctx) else []),
    (SEP + r'αδωνι(?:ας|αν|ου|α)(?![α-ω])', lambda ctx: [1, 2] if re.search(r'σολομ|σαλομ|βασιλευ|αναδε|ανεδειξ|τυραννι|αβιαθαρ|ιωαβ', ctx) else []),
]
FOOT = re.compile(r'^(Ερευνητικό έργο|Εργαστήριο|Χρηματοδότηση|Χρηµατοδότηση|Πανεπιστήµιο|Πανεπιστήμιο|Επιτρέπεται|Εργαστήριο ∆ιαχείρισης).*$', re.M)


def sa(t):
    idx, buf = [], []
    for k, ch in enumerate(t):
        for d in unicodedata.normalize('NFD', ch):
            if not unicodedata.combining(d):
                buf.append(d.lower().replace('∆', 'δ').replace('ς', 'σ'))
                idx.append(k)
    return ''.join(buf), idx


def janela(t, a, b, w=700):
    i, j = max(0, a - w), min(len(t), b + w)
    k = max(t.rfind('. ', i - 250, a), t.rfind('· ', i - 250, a))
    ini = k + 2 if k >= i - 250 and k != -1 else i
    m = [x for x in (t.find('. ', b + w - 100, b + w + 350), t.find('· ', b + w - 100, b + w + 350)) if x != -1]
    fim = (min(m) + 1) if m else j
    return max(0, ini), min(len(t), fim), ini == i, not m


def coluna(t, pos, vols):
    cs = [(m.start(), int(m.group(1))) for m in re.finditer(r'(?<![\d.])(%s)\.(\d{2,4})(?![\d.])' % vols, t) for _ in [0] if True for m in [m]] if False else []
    ms = [(m.start(), m.group(1) + '.' + m.group(2)) for m in re.finditer(r'(?<![\d.])(\d{2})\.(\d{2,4})(?![\d.])', t) if 25 <= int(m.group(1)) <= 64]
    ant = [c for p, c in ms if p <= pos]
    return ant[-1] if ant else None


PIECE = re.compile(r'\S+')


def lxx_regioes(t):
    """[(a, b, cap, n)] regiões de citação da LXX de 3 Reinos: >= 6 quatro-gramas distintos (de <= 3 capítulos) num intervalo de 40 palavras, mesmo capítulo."""
    C.pontuar('α β γ δ')
    IDX = C._IDXG
    P = []
    for m in PIECE.finditer(t):
        s = C.sem_acento(m.group(0)).lower().replace('ς', 'σ')
        for p in re.findall(r'[α-ω]+', s):
            P.append((p, m.start(), m.end()))
    w = [p[0] for p in P]
    hits = []
    for i in range(len(w) - 3):
        caps = IDX.get(tuple(w[i:i + 4]))
        if caps and len(caps) <= 3:
            hits.append((i, caps))
    out, cur = [], []
    for h in hits + [(10 ** 9, ())]:
        if cur and h[0] - cur[-1][0] > 40:
            cnt = {}
            for i, caps in cur:
                for k in caps:
                    cnt[k] = cnt.get(k, 0) + 1
            k, v = max(cnt.items(), key=lambda x: x[1])
            if v >= 6:
                out.append((P[cur[0][0]][1], P[min(len(P) - 1, cur[-1][0] + 3)][2], k, v))
            cur = []
        cur.append(h)
    return out


def extrair(t):
    s, idx = sa(t)
    por = {}  # cap -> [(a, b)]
    for pat, f in REGRAS:
        for m in re.finditer(pat, s):
            a, b = idx[m.start()], idx[min(m.end(), len(idx)) - 1] + 1
            ctx = s[max(0, m.start() - 600):m.end() + 600]
            for cap in f(ctx):
                por.setdefault(cap, []).append((a, b, 'kw'))
    for a, b, cap, n in lxx_regioes(t):
        por.setdefault(cap, []).append((a, b, 'lxx'))
    out = {}
    for cap, lst in por.items():
        js = sorted(janela(t, a, b) + (a, k) for a, b, k in lst)
        fund = []
        for ini, fim, ci, cf, a, k in js:
            if fund and ini <= fund[-1][1] + 250:
                fund[-1][1] = max(fund[-1][1], fim)
                fund[-1][3] = cf
                fund[-1][5].add(k)
            else:
                fund.append([ini, fim, ci, cf, a, {k}])
        out[cap] = fund
    return out


def slug(s):
    s = C.sem_acento(s).lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


fontes = []  # (txt, aut, titulo, url, wb)
for arq, aut, tit in G_OBRAS:
    p = os.path.join(C.RAIZ, 'cache', '2samuel', f'g-{arq}.pdf.txt')
    if os.path.exists(p):
        fontes.append((C.ler(p), aut, tit, C.KHAZARZAR + up.quote(PASTAS.get(aut, PASTAS.get('Atanásio'))) + '/ (obra «' + tit + '»)', ''))
for n in CRIS:
    nome = 'cris1-' + re.sub(r'\W+', '-', n) + '.pdf.txt'
    p = os.path.join(C.CACHE, nome)
    if os.path.exists(p):
        fontes.append((C.ler(p), 'Crisóstomo', n, C.khazarzar_url(PASTAS['Crisóstomo'], n + '.pdf'), B + up.quote(PASTAS['Crisóstomo']) + '/' + up.quote(n + '.pdf')))
print(len(fontes), 'obras')
ARQ = {}  # (autor, cap) -> [(titulo, url, wb, blocos)]
for t, aut, tit, url, wb in fontes:
    por = extrair(t)
    tot = 0
    for cap in sorted(por):
        if cap not in C.CAPS:
            continue
        blocos = []
        for ini, fim, ci, cf, a, ks in por[cap]:
            tr = FOOT.sub('', t[ini:fim]).strip()
            tr = re.sub(r'\n{2,}', '\n', tr).replace('\n', ' ')
            tr = ('[…] ' if ci else '') + tr + (' […]' if cf else '')
            c = coluna(t, a, None)
            blocos.append(f'**[{tit}, ~pág./col. {c if c else "?"}; achado por {"citação da LXX" if ks == {"lxx"} else "palavra-chave" if "lxx" not in ks else "palavra-chave e citação da LXX"}]**\n\n{tr}')
        ARQ.setdefault((aut, cap), []).append((tit, url, wb, blocos))
        tot += len(blocos)
    print(f'{aut:10s} {tit[:55]:55s} {tot} trechos', {c: len(v) for c, v in sorted(por.items())})

# ---- Pseudo-Atanásio, Synopsis scripturae sacrae: o resumo do livro de 3 Reinos
SYN = os.path.join(C.RAIZ, 'cache', '2samuel', 'g-synopsis-scripturae-sacrae.pdf.txt')
SYN_URL = C.khazarzar_url(PASTAS['Atanásio'], 'Synopsis scripturae sacrae.pdf')
N = lambda x: unicodedata.normalize('NFC', x)
t = N(re.sub(r'\s+', ' ', FOOT.sub('', C.ler(SYN))))
i = t.index(N('Ἐν μὲν οὖν τῇ τρίτῃ πάλιν'))
f = lambda a, b=None, de=i: t[t.index(N(a), de): (t.index(N(b), t.index(N(a), de)) + len(N(b))) if b else None]
SIN = {1: ('Adonias se proclama rei; Natã, Sadoc e Benaías ungem Salomão', f('Ἐν μὲν οὖν τῇ τρίτῃ πάλιν', 'εὐθὺς καταλύεται·')),
       6: ('Salomão edifica a casa do Senhor (sete anos); os carregadores e os pedreiros', f('ὁ δὲ Σαλομὼν, διαδεξάμενος', 'τρισχιλίους εἴκοσι.')),
       4: ('o sustento diário de Salomão, os doze intendentes, a cavalaria (1 Rs 4,7-28 / 5,2-8 hebr.)', f('Καὶ εἰς μὲν τὴν τροφὴν', 'χιλιάδας ιβʹ.')),
       10: ('as riquezas de Salomão; a rainha de Sabá lhe dá ouro e aromas', f('Πλοῦτον δὲ εἶχε πολύν', 'ἡδύσματα ἀμύθητα.')),
       12: ('morte de Salomão; Roboão; o reino se divide (dez tribos em Samaria, duas em Jerusalém)', f('Μετὰ δὲ θάνα', 'ἡ Ἰούδα καὶ ἡ Βενιαμίν.'))}
SIN[5] = SIN[4]
for cap, (rot, tx) in sorted(SIN.items()):
    campos = {'Autor': AUT['PsAtanásio'], 'Obra': 'Synopsis scripturae sacrae (Σύνοψις τῆς θείας Γραφῆς), Βιβλίον ιʹ: Βασιλεῖαι τρίτη καὶ τετάρτη (o resumo de 3 Reinos)', 'Passagem': f'1 Rs {cap}: {rot}',
              'Edição': 'PG 28, ~319–320 (marcas «28.320» no texto)', 'Fonte': SYN_URL + ' (fora do ar em 12/2026; cópia do Wayback Machine: ' + B + up.quote(PASTAS['Atanásio']) + '/' + up.quote('Synopsis scripturae sacrae.pdf') + ')',
              'Cobre': 'só a frase do resumo do livro de 3 Reinos que trata deste capítulo (síntese de uma ou duas linhas, não comentário)', 'Oriental': 'sim', 'Língua': 'grc'}
    C.gravar(cap, 'pseudo-atanasio-synopsis-reis-iii', 'Pseudo-Atanásio, Synopsis scripturae sacrae: o livro III dos Reis (resumo)', campos, tx, NOTA)
    print(f'1 Rs {cap}: Synopsis')

# ---- gravação dos trechos
G = 'gregos-padres'
n = 0
tem = {}
for (aut, cap), obras in sorted(ARQ.items(), key=lambda x: (x[0][1], x[0][0])):
    corpo, titulos, urls = [], [], []
    for tit, url, wb, blocos in obras:
        titulos.append(tit)
        urls.append(url + (f' (cópia do Wayback: {wb})' if wb else ''))
        corpo += blocos
    nb = len(corpo)
    campos = {'Autor': AUT[aut], 'Obra': '; '.join(titulos), 'Passagem': f'1 Rs {cap} (trechos que citam ou recordam o episódio; achados por palavra-chave ou citação da LXX)',
              'Edição': f'PG {VOL[aut]} (marcas «NN.xxx» no texto = coluna)', 'Fonte': ' | '.join(urls) + ' (domínio fora do ar em 12/2026; ver as cópias do Wayback Machine na pasta ' + B + up.quote(PASTAS.get(aut, PASTAS['Atanásio'])) + '/)',
              'Cobre': f'só {nb} trecho(s) em que as obras citam ou recordam este capítulo (janelas em volta da palavra-chave ou da citação da LXX; não é comentário contínuo)', 'Oriental': 'sim', 'Língua': 'grc'}
    C.gravar(cap, f'padres-{slug(aut)}-passagens', f'{AUT[aut].split(" (")[0]}: passagens sobre I Reis', campos, '\n\n'.join(corpo), NOTA)
    tem.setdefault(cap, set()).add(aut)
    n += 1
print(n, 'arquivos de passagens')
for cap in C.CAPS:
    falt = [a for a in ('Basílio', 'Nissa', 'Atanásio', 'Nazianzo', 'Crisóstomo') if a not in tem.get(cap, set())]
    if falt:
        C.ausente(cap, G, 'Varridos por palavra-chave e por citação da LXX, sem trecho que trate deste capítulo: ' + ', '.join(falt) + ' (as obras varridas são as das homilias sobre Salmos, esmola, paciência, os discursos, as Orationes contra Arianos etc.; não é comentário contínuo).')
C.pista(1, G, 'Atanásio, Expositiones in Psalmos e Basílio, In Ps. 44 (Sl 44/45: a filha do rei, a «virgem» que aquece o rei): ler junto de Abisag, a sunamita, só se um Padre as ligar; não achei ligação nas obras varridas.')
C.pista(17, G, 'Basílio, Homilia in Ps. 14 e Hom. dicta tempore famis et siccitatis (PG 31, 304 ss.): fome e seca; verificar se citam Elias e a viúva de Sarepta; Gregório de Nazianzo, Or. 14 (De pauperum amore), 16 e 43 (Elias entre os grandes jejuadores): não varridos além das obras listadas.')
C.pista(18, G, 'Gregório de Nazianzo, Or. 38–40 (batismo; a «água» do Carmelo); Basílio, De Spiritu Sancto 5 e 30 (o Espírito de Elias e o fogo do Carmelo; PG 32): não varridos.')
C.pista(19, G, 'Gregório de Nissa, Vida de Moisés II (a teofania de Horeb, a «aura leve» é a luz que se esconde); Nazianzo, Or. 28 (Theologica II, 3: Moisés e Elias no rochedo): não varridos além de Vita Mosis.')
C.pista(11, G, 'Basílio, Comm. in Isaiam e Hom. in Ps. 33; Atanásio, Ep. festalis: Salomão e as mulheres estrangeiras; não achei mais passagens nas obras varridas.')
C.pista(3, G, 'Basílio, Ep. 150; Nissa, Hom. in Eccl. 1–8 (Salomão e a sabedoria); não varrido (comentário a Eclesiastes, PG 44).')
C.pista(8, G, 'Nissa, Hom. in Eccl. 1; Nazianzo, Or. 45 (a dedicação do templo): não varridos.')
C.gravar_extras(G)
C.finalizar()
