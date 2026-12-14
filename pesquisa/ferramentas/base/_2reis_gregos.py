"""Auxiliar dos scripts 2rs-gregos-* e 2rs-ori-* (II Reis): usa os arquivos já baixados para 1 e 2 Samuel e 1 Reis sem baixar de novo."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_comum as C


def garantir(url, nome, minimo=200):
    """Como C.baixar, mas deixa um link em cache/2reis (e do .txt extraído, se houver) para pdf_texto achar o arquivo."""
    p = C.baixar(url, nome, minimo=minimo)
    dest = C.caminho(nome)
    for suf in ('', '.txt'):
        src, dst = p + suf, dest + suf
        if os.path.exists(src) and not os.path.lexists(dst) and os.path.abspath(src) != os.path.abspath(dst):
            os.symlink(os.path.realpath(src), dst)
    return dest


# ---------------------------------------------------------------- varredura por palavra-chave e por citação da LXX (padres gregos que tocam em II Reis de passagem)
import re, unicodedata

SEP = r'(?<![α-ω])'
FOOT = re.compile(r'^(Ερευνητικό έργο|Εργαστήριο|Χρηματοδότηση|Χρηµατοδότηση|Πανεπιστήµιο|Πανεπιστήμιο|Επιτρέπεται|Εργαστήριο ∆ιαχείρισης).*$', re.M)


def _cap_elias(ctx):
    r = []
    if re.search(r'ανελημφθ|ανελθ|αναλημψ|ανεληφθ|αρμα(?:τι)? πυρ|αρματα πυρ|ιππ(?:ο|οι)ι? πυρ|λαιλαπ|μηλωτ|διπλ|ελισσαι|ιορδαν|δυο μερ|αναβ(?:ασ|αιν)\w* .{0,30}ουραν', ctx):
        r.append(2)
    if re.search(r'οχοζι|βααλζεβουβ|μυιαν|ακκαρων|πεντηκονταρχ|πυρ.{0,60}(?:ουρανοθεν|καταβ)|καταφαγ', ctx) and re.search(r'πεντηκονταρχ|οχοζι|ακκαρων|βααλζεβουβ|μυι', ctx):
        r.append(1)
    return r


def _cap_elis(ctx):
    r = []
    if re.search(r'μηλωτ|διπλ\w+ .{0,20}πνευμ|ιορδαν|υδωρ.{0,40}ιασ|ιασατο.{0,40}υδ|παιδαρι|αρκτ|αλας|ανελημφθ|ελισσαι.{0,80}ηλι|ηλι.{0,80}ελισσαι|αρμα(?:τα)? πυρ', ctx):
        r.append(2)
    if re.search(r'τρεις βασιλε|χειμαρρ|φατρ|αναπαυσ|ψαλλοντ|ωραν ιωραμ|μωαβ', ctx):
        r.append(3)
    if re.search(r'χηρα.{0,80}ελαι|ελαι.{0,80}χηρα|σουναμιτ|σωμανιτ|σουνημ|παιδα.{0,40}ανεστη|ανεστη.{0,40}παιδ|γιεζι|γηζι|νεκρο.{0,40}ηγειρ|ηγειρε.{0,40}νεκρ|θανατος εν τω λεβητ|λεβητ|εν τη χυτρ|αλφιτ|εικοσι αρτ|κριθιν', ctx):
        r.append(4)
    if re.search(r'ναιμαν|νεεμαν|ναιμα|λεπρ|ιορδαν.{0,60}λεπρ|εβαψατο|εβαπτισατο|επτακι', ctx):
        r.append(5)
    if re.search(r'αξιν|σιδηρ.{0,30}επενηξ|επενηξ|ανεπλευσ|δωθαιμ|δωθαειμ|τυφλ.{0,40}συρ|αορασια|ανοιξον τους οφθαλμους|εκκαιδεκα|κεφαλη ονου|κοπρου περιστερ|εφαγον.{0,40}τεκν|γυναικες.{0,60}τεκν.{0,60}φαγ', ctx):
        r.append(6)
    if re.search(r'λεπρο.{0,40}πυλ|τεσσαρες ανδρες λεπρ|σεα σεμιδαλ|μετρον σεμιδαλ', ctx):
        r.append(7)
    if re.search(r'αζαηλ|βενα[δν]|ζωη ζηση|στρωμα|ενεπαιξ', ctx):
        r.append(8)
    if re.search(r'ιηου.{0,60}χρι|χρισα.{0,40}ιηου|ελαιον.{0,40}κεφαλ|υιον των προφητων.{0,60}ιηου|υιος των προφητων.{0,60}ραμωθ', ctx):
        r.append(9)
    if re.search(r'τοξον|βελος|οστα|οστεων ελισσαι|ανεστη.{0,60}οστ|επεσεν επι τα οστα|εθαψαν.{0,40}ανδρα', ctx):
        r.append(13)
    return r


def _cap_ezek(ctx):
    r = []
    if re.search(r'οφιν τον χαλκον|χαλκον οφιν|νεεσθαν|ναεσθαν|νεχουσταν|υψηλα|εξωλεθρευσ', ctx):
        r.append(18)
    if re.search(r'σενναχηρ|ραψακ|ραβσακ|ασσυρι|ρπε|εκατον ογδοηκοντα|ογδοηκοντα πεντε|αγγελος.{0,40}επαταξ|επαταξεν.{0,40}αγγελ|βλασφημ', ctx):
        r.append(19)
    if re.search(r'νοσ|αρρωστ|ηρρωστ|τελευτ|δεκαπεντε ετη|πεντεκαιδεκα ετη|προσθηκ|ανεβασ|αναβαθμ|ηλιου|σκια|μερχ|μαρωδαχ|βαλαδαν|θησαυρ|βαβυλων|ωροσκοπ|ωρολογ', ctx):
        r.append(20)
    return r


def _cap_josias(ctx):
    r = []
    if re.search(r'βιβλ.{0,30}νομ|νομ.{0,30}βιβλ|χελκι|ελκι|ολδα|ολδαν|προφητιδ|διερρηξ|ρηγνυ|ευρεθη|εχρησε|ευρηκα', ctx):
        r.append(22)
    if re.search(r'πασχα|αλση|βαιθηλ|θαφεθ|ταφεθ|τοφεθ|οστα|καθειλ|εξεκοψ|μεγιδδ|μαγεδδ|φαραω νεχαω|νεχαω|ευφρατ|ανειλ|εθανατωσ|διαθηκ', ctx):
        r.append(23)
    return r


def _cap_manasses(ctx):
    r = []
    if re.search(r'ανηγειρ|ανωκοδομ|ανεστησ|αλσο|ειδωλ|αιμα αθωον|εξεχεεν|ανομι|παρωργισ|ουρανιον στρατι|γαστριμυθ|επαοιδ|θαυμαστ|διεπυρ|διηγαγ|ιερουσαλημ.{0,60}αιμ|μετανο|εν πεδαις|βαβυλων', ctx):
        r.append(21)
    return r


REGRAS_2RS = [
    (SEP + r'ηλι(?:ας|αν|α|ου)(?![α-ω])', lambda ctx: _cap_elias(ctx) if re.search(r'ανελημφθ|αναλημψ|ανεληφθ|αρμα|πεντηκονταρχ|οχοζι|μηλωτ|ελισσαι|ιορδαν|διπλ|λαιλαπ|ακκαρων|βααλζεβουβ', ctx) else []),
    (SEP + r'ελισσαι(?:ος|ου|ον|ε|α)(?![α-ω])|ελισαιε|ελισαι', _cap_elis),
    (SEP + r'(?:ναιμαν|νεεμαν|ναιμα)(?![α-ω])', lambda ctx: [5]),
    (SEP + r'(?:γιεζι|γηζι|γιαζι)(?![α-ω])', lambda ctx: [5] if re.search(r'λεπρ|εδωρ|εδεξατ|ηρπαζ|δωρ|αργυρ', ctx) else [4]),
    (SEP + r'(?:σουναμιτ|σωμανιτ|σουνημ)', lambda ctx: [4] if re.search(r'ελισσαι|παιδ|υιον|υιος|ανεστη|ηγειρ|νεκρ|γιεζι|ξενισ|υπερωο|κλινη|τραπεζ|λυχν', ctx) and not re.search(r'δαβιδ|γηρ|θερμα|αβισα', ctx) else []),
    (SEP + r'(?:ιηου|ιου)(?![α-ω]| δαι| δα)', lambda ctx: sorted(set(([9] if re.search(r'χρισ|χρισα|ιεζραελ|ραμωθ|ιεζαβελ.{0,200}(?:κυν|θυριδ)|κυνες.{0,100}ιεζαβελ|εστιβισ', ctx) else []) + ([10] if re.search(r'ιωναδαβ|βααλ.{0,200}ιηου|ιηου.{0,200}βααλ|εβδομηκοντα υιο|υιους αχααβ|ιεροβοαμ.{0,100}δαμαλ|ιηου.{0,100}δαμαλ', ctx) else [])))),
    (SEP + r'ιεζαβελ', lambda ctx: [9] if re.search(r'κυν|θυριδ|κατεπατ|εστιβισ|ιηου.{0,100}ιεζραελ|ιεζραελ.{0,100}ιηου|κατεφαγον', ctx) and not re.search(r'ναβουθ|αμπελ', ctx) else []),
    (SEP + r'(?:γοθολι|αθαλι|γοθολει|γοθολιου)', lambda ctx: [11]),
    (SEP + r'ιωδαε', lambda ctx: [11] if re.search(r'γοθολι|αθαλι|ιωας|βασιλε|διαθηκ|ιερευς|κρυβ|εκρυψ', ctx) else []),
    (SEP + r'ιωας(?![α-ω])', lambda ctx: sorted(set(([11, 12] if re.search(r'ιωδαε|γοθολι|ιερευς|ναου|επισκευ|γαζοφυλ|γαζαηλ|αζαηλ|αργυρ', ctx) else []) + ([13, 14] if re.search(r'ελισσαι|τοξ|βελ|αμεσι|αμασι|ιωαχαζ', ctx) else [])))),
    (SEP + r'(?:αμεσι|αμασι)(?:ας|αν|ου|α)(?![α-ω])', lambda ctx: [14] if re.search(r'εδωμ|ιωας|ακανθ|λιβαν|κεδρ|εγκρατ|βαιθσαμ|ιεροβοαμ|ιουδα', ctx) else []),
    (SEP + r'(?:οζι|αζαρι)(?:ας|αν|ου|α)(?![α-ω])', lambda ctx: [15] if re.search(r'λεπρ|θυμια|ελευθερ|αφημ', ctx) else []),
    (SEP + r'(?:θαγλαθφαλ|θεγλαθφαλ|θαλγαθφαλ|θαγλαθφελ)', lambda ctx: [15, 16]),
    (SEP + r'αχαζ(?![α-ω])', lambda ctx: [16] if re.search(r'θυσιαστ|δαμασκ|ουριας|θαγλαθ|θεγλαθ|ρασσων|ρασιν|ειδωλ|ιερ|ναον', ctx) else []),
    (SEP + r'(?:σαλμανασ|σαλαμανασ|σαλμανεσ)', lambda ctx: [17]),
    (SEP + r'ωσηε(?![α-ω])', lambda ctx: [17] if re.search(r'σαλμανασ|σαμαρει|ασσυρ|αιχμαλ|εβασιλευσ', ctx) else []),
    (SEP + r'(?:σαμαρειτ|χουθ|κουθ)', lambda ctx: [17] if re.search(r'λεοντ|μετωκι|μετηγαγ|σαλμανασ|ιερευς.{0,80}βαιθηλ|βαιθηλ.{0,80}ιερευς|ανεφερον.{0,40}ειδωλ|εθνη.{0,60}ασσυρ', ctx) and not re.search(r'φρεα[ρτ]|σαμαρειτιδ|αγαθος σαμαρειτ|λησταις|μετα σαμαρειτ', ctx) else []),
    (SEP + r'εζεκι(?:ας|αν|ου|α)(?![α-ω])', _cap_ezek),
    (SEP + r'(?:σενναχηρ|σεναχηρ|σενναχειρ)', lambda ctx: [18, 19]),
    (SEP + r'(?:ραψακ|ραβσακ|ραβσακη)', lambda ctx: [18, 19]),
    (SEP + r'(?:μαρωδαχ|βαλαδαν|μαροδαχ)', lambda ctx: [20]),
    (SEP + r'μανασσ(?:ης|η|ην|ου|ῃ)(?![α-ω])', _cap_manasses),
    (SEP + r'αμων(?![α-ω])', lambda ctx: [21] if re.search(r'μανασσ|υιος αυτου|ιωσι|ιουδα', ctx) else []),
    (SEP + r'ιωσι(?:ας|αν|ου|α)(?![α-ω])', _cap_josias),
    (SEP + r'(?:ολδα|ολδαν|ουλδα|ουλδαν)(?![α-ω])', lambda ctx: [22]),
    (SEP + r'(?:νεχαω|νεχαως|νεχω)(?![α-ω])', lambda ctx: [23]),
    (SEP + r'(?:ιωακιμ|ιεχονι|ιωακειμ)', lambda ctx: [24] if re.search(r'ναβουχοδονοσορ|βαβυλων|αιχμαλ|ιεχονι|ιωακιμ', ctx) else []),
    (SEP + r'ναβουχοδονοσ[οω]ρ', lambda ctx: [24, 25] if re.search(r'ιεροσολ|ιερουσαλ|αιχμαλ|σεδεκι|ναον|σκευ|ιωακιμ|ιεχονι|ιουδα', ctx) else []),
    (SEP + r'σεδεκι(?:ας|αν|ου|α)(?![α-ω])', lambda ctx: [25] if re.search(r'ναβουχοδονοσορ|εξετυφλ|οφθαλμ|βαβυλων|ρεβλαθα|πεδαις|ιεροσολ|ιερουσαλ', ctx) else []),
    (SEP + r'γοδολι(?:ας|αν|ου|α)', lambda ctx: [25]),
    (SEP + r'ευιλμαραδαχ|ευιλμερωδαχ|ευιλμαρωδαχ|ευιλ μερωδαχ|ευιλ', lambda ctx: [25] if re.search(r'ιωακιμ|ιεχονι|εξηγαγ|τραπεζ|δεσμ', ctx) else []),
    (SEP + r'ιωναδαβ', lambda ctx: [10] if re.search(r'ιηου|ρηχαβ|αμαξ|αρματ|εγκαθημ', ctx) else []),
    (SEP + r'ιωραμ(?![α-ω])', lambda ctx: [3] if re.search(r'μωαβ|τρεις βασιλε|μησα|ψαλλοντ', ctx) else ([1] if re.search(r'οχοζι.{0,100}(?:αδελφ|εβασιλευσεν)|ιωραμ.{0,100}αδελφος', ctx) else [])),
    (SEP + r'(?:αζαηλ)', lambda ctx: sorted(set(([8] if re.search(r'ελισσαι|βενα|ζωη ζηση|στρωμ|ηρρωστ|ησθενη', ctx) else []) + ([13] if re.search(r'ιωας|ιωαχαζ|ιωαχας|εθλιψεν', ctx) else [])))),
    (SEP + r'(?:βενα[δν]αδ|βαραδαδ|υιου αδερ|υιος αδερ)', lambda ctx: sorted(set(([6, 7] if re.search(r'ελισσαι|σαμαρει|πολιορκ|ουραν', ctx) and not re.search(r'ζωη ζηση|στρωμ', ctx) else []) + ([8] if re.search(r'ζωη ζηση|στρωμ|ηρρωστ|ησθενη|αζαηλ', ctx) else [])))),
]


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


def coluna(t, pos):
    ms = [(m.start(), m.group(1) + '.' + m.group(2)) for m in re.finditer(r'(?<![\d.])(\d{2})\.(\d{2,4})(?![\d.])', t) if 25 <= int(m.group(1)) <= 64]
    ant = [c for p, c in ms if p <= pos]
    return ant[-1] if ant else None


def lxx_regioes(t, minimo=6):
    """[(a, b, cap, n)] regiões de citação da LXX de 4 Reinos: >= minimo quatro-gramas distintos (de <= 3 capítulos) num intervalo de 40 palavras, mesmo capítulo."""
    C.pontuar('α β γ δ')
    IDX = C._IDXG
    P = []
    for m in re.finditer(r'\S+', t):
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
            if v >= minimo:
                out.append((P[cur[0][0]][1], P[min(len(P) - 1, cur[-1][0] + 3)][2], k, v))
            cur = []
        cur.append(h)
    return out


def extrair(t, regras=None):
    regras = regras or REGRAS_2RS
    s, idx = sa(t)
    por = {}  # cap -> [(a, b, origem)]
    for pat, f in regras:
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


def blocos_de(t, tit, por, cap):
    blocos = []
    for ini, fim, ci, cf, a, ks in por[cap]:
        tr = FOOT.sub('', t[ini:fim]).strip()
        tr = re.sub(r'\n{2,}', '\n', tr).replace('\n', ' ')
        tr = ('[…] ' if ci else '') + tr + (' […]' if cf else '')
        c = coluna(t, a)
        blocos.append(f'**[{tit}, ~pág./col. {c if c else "?"}; achado por {"citação da LXX" if ks == {"lxx"} else "palavra-chave" if "lxx" not in ks else "palavra-chave e citação da LXX"}]**\n\n{tr}')
    return blocos
