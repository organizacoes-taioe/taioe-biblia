"""Auxiliar dos scripts 1cr-gregos-* e 1cr-ori-* (I Crônicas): garantir() liga os arquivos já baixados para Samuel e Reis; extrair() varre por palavra-chave e citação da LXX de 1 Paralipômenos (REGRAS_1CR)."""
import os, sys, re, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1cronicas_comum as C


def garantir(url, nome, minimo=200):
    """Como C.baixar, mas deixa um link em cache/1cronicas (e do .txt extraído) para pdf_texto achar o arquivo."""
    p = C.baixar(url, nome, minimo=minimo)
    dest = C.caminho(nome)
    for suf in ('', '.txt'):
        src, dst = p + suf, dest + suf
        if os.path.exists(src) and not os.path.lexists(dst) and os.path.abspath(src) != os.path.abspath(dst):
            os.symlink(os.path.realpath(src), dst)
    return dest


SEP = r'(?<![α-ω])'
FOOT = re.compile(r'^(Ερευνητικό έργο|Εργαστήριο|Χρηματοδότηση|Χρηµατοδότηση|Πανεπιστήµιο|Πανεπιστήμιο|Επιτρέπεται|Εργαστήριο ∆ιαχείρισης).*$', re.M)

# Regras (palavra-chave sem acento -> função de contexto que devolve capítulos NV). Só episódios de 1 Cr que os Padres citam.
def _arca(ctx):
    r = []
    if re.search(r'οζα|οζαν|αμιναδαβ|βοες|αμαξ|κιβωτ.{0,80}(?:κατεκλ|εξεκλ)|ουζα', ctx): r.append(13)
    if re.search(r'ωβηδ|αβεδδαρα|ωβηδεδομ|γεθθαι', ctx): r.append(13)
    if re.search(r'ωμων|ωμοις|λευιτ.{0,80}ενεγκ|ηγιασθ|ιερεις.{0,40}λευιτ', ctx): r.append(15)
    return r

def _davi_dancou(ctx):
    r = []
    if re.search(r'μελχολ|μιχολ|μιχαλ|ωρχ|ωρχει|ορχ|εσκιρτ|επωδ|ηλλετο|αναπηδ', ctx) and re.search(r'κιβωτ|σκιρτ|ωρχ|ορχ', ctx): r.append(15)
    return r

def _ornan(ctx):
    r = []
    if re.search(r'ορναν|ορνα(?![α-ω])|αραυνα|αλω|αγγελος.{0,60}εκτεινασ|ρομφαι.{0,40}γυμν|απογραφ|αριθμ', ctx) and re.search(r'ορναν|αλω|αραυν|σατανα|διαβολ|γαδ|λοιμ|θανατον|ρομφαι|ραβδον', ctx): r.append(21)
    return r

def _templo(ctx):
    r = []
    if re.search(r'αιματα? πολλ|πολεμο.{0,40}αιμ|ανηρ ειρηνικ|ανηρ αναπαυσ|σολομων.{0,60}ειρην|ειρηνικος', ctx): r.append(22)
    if re.search(r'παραδειγμ|υποδειγμ|τυπον|αναλογιαν|σχημα|εγγραφ.{0,40}χειρ|κυριου χειρ', ctx) and re.search(r'ναου|ναον|οικο|σολομων', ctx): r.append(28)
    return r

def _oracao(ctx):
    r = []
    if re.search(r'παροικοι|παρεπιδημοι|σκια αι ημεραι|ωσει σκια|ουκ εστιν υπομον', ctx): r.append(29)
    if re.search(r'ευλογητος ει κυριε|σοι κυριε η μεγαλωσυνη|σου τα παντα|ο θεος ισραηλ ο πατηρ', ctx): r.append(29)
    return r

REGRAS_1CR = [
    (SEP + r'ιαβης|ιαβεξ|ιεβεζ|ιαβες', lambda ctx: [4] if re.search(r'ευλογ|οριον|ορια|πονοι|λυπη|λυπην|εθνος|ιαβ[ηε]', ctx) and re.search(r'ευλογων ευλογησ|πλατυνεις|πλατυνης|ορια|οδυν|λυπ', ctx) else []),
    (r'ευλογων ευλογησ.{0,40}με|πλατυνεις τα ορια|πλατυνης τα ορια', lambda ctx: [4]),
    (SEP + r'(?:οζα|ουζα|οζαν|ουζαν)(?![α-ω])', _arca),
    (SEP + r'(?:ωβηδεδομ|αβεδδαρα|αβεδαρα|αβεδεδομ|ωβηδ)', lambda ctx: [13]),
    (SEP + r'(?:μελχολ|μιχολ|μελχα)(?![α-ω])', lambda ctx: [15] if re.search(r'κιβωτ|ωρχ|ορχ|εσκιρτ|επωδ|ηλλετο|παιξ', ctx) and not re.search(r'σαουλ.{0,60}(?:εδωκ|εδοθ)|εν ταις ημεραις του σαουλ|δαυιδ.{0,40}γυναικ.{0,40}μελχ|εξεκυψ', ctx) else ([15] if re.search(r'κιβωτ', ctx) else [])),
    (SEP + r'(?:ορναν|ορνα|ορνι|αραυνα|ορνα)(?![α-ω])', _ornan),
    (SEP + r'(?:αλω)(?![α-ω])', lambda ctx: [21] if re.search(r'ορναν|αραυν|αγγελος|δαυιδ|ρομφαι|λοιμ|θυσιαστ', ctx) else []),
    (SEP + r'(?:ναθαν)(?![α-ω])', lambda ctx: [17] if re.search(r'οικοδομησ.{0,40}οικον|οικοδομησεις μοι οικον|ουχ ο εσ|σπερμα σου|υιος μοι|πατερα|βασιλει δαυιδ|ειπεν.{0,20}ναθαν.{0,60}δαυιδ.{0,40}ναον', ctx) else []),
    (SEP + r'(?:αιματα πολλ|αιματων πολλ)', lambda ctx: [22]),
    (r'ανηρ (?:ειρηνικος|αναπαυσεως)|ανδρα ειρηνικ|ειρηνικος εσται', lambda ctx: [22] if re.search(r'σολομων|ναο|οικο|δαυιδ|αιματ', ctx) else []),
    (SEP + r'(?:παραδειγμα|παραδειγματα|υποδειγμα)(?![α-ω])', lambda ctx: [28] if re.search(r'δαυιδ.{0,200}σολομων.{0,100}(?:ναου|ναον|οικο)|σολομων.{0,200}δαυιδ.{0,100}ναου|σκηνης.{0,100}δαυιδ.{0,100}παραδ', ctx) else []),
    (r'παροικοι (?:εσμεν|ημεις)|παροικοι εσμεν|ωσει σκια αι ημεραι|σοι κυριε η μεγαλωσυνη|ευλογητος ει κυριε ο θεος ισραηλ', lambda ctx: _oracao(ctx) or [29]),
    (SEP + r'(?:ιωαβ)(?![α-ω])', lambda ctx: [21] if re.search(r'αριθμ|απογραφ|δαυιδ.{0,60}λαο|ισραηλ.{0,60}αριθμ|διαβολ|σατανα', ctx) else []),
    (SEP + r'(?:σατανα|διαβολος|διαβολον)', lambda ctx: [21] if re.search(r'επεστη.{0,60}ισραηλ|αριθμησ.{0,40}ισραηλ|τον ισραηλ|αριθμ.{0,40}λαο|απογραφ|δαυιδ.{0,60}αριθμ|ανεστη.{0,40}επι τον ισραηλ|παροτυν', ctx) else []),
    (SEP + r'(?:χιραμ|ειραμ|χειραμ)(?![α-ω])', lambda ctx: [14] if re.search(r'δαυιδ|κεδριν|ξυλα|οικο', ctx) and not re.search(r'σολομων.{0,200}ναο', ctx) else []),
    (SEP + r'(?:βααλφαρασιν|βαλφαρασιν|βαλασσιμ|βααλ φαρασιν)', lambda ctx: [14]),
    (SEP + r'(?:ασαφ|αισαμ|αιμαν|ιδιθουμ|ιεδιθουν|ιδιθουν|ετθαν|αιθαν)(?![α-ω])', lambda ctx: [16, 25] if re.search(r'ψαλτ|ψαλμ|ωδ|ψαλλ|κιθαρ|νεβλ|κυμβαλ|προεφητευ', ctx) and re.search(r'δαυιδ|ωδη|ωδην|ψαλμ', ctx) else []),
    (SEP + r'(?:κιβωτ[οο]ν?|κιβωτου|κιβωτος)(?![α-ω])', lambda ctx: [13, 15] if re.search(r'οζα|ουζα|αμιναδαβ|ωβηδεδομ|αβεδδαρα|ιερουσαλημ.{0,80}δαυιδ|δαυιδ.{0,80}ιερουσαλημ.{0,80}κιβωτ|ωρχ|εσκιρτ|μιχολ|μελχολ|ωμοις', ctx) and re.search(r'δαυιδ', ctx) else []),
    (SEP + r'(?:σοφονι|σωφονι|ελκανα|ηλι)(?![α-ω])', lambda ctx: []),
    (SEP + r'(?:ιαθαλι|ειρημ)(?![α-ω])', lambda ctx: []),
    (r'ουχ ο ανθρωπος ουδε.{0,10}παλαιστ|οικον ουκ οικοδομησεις', lambda ctx: [22, 28] if re.search(r'δαυιδ|αιματ', ctx) else []),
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
    """[(a, b, cap, n)] regiões de citação da LXX de 1 Paralipômenos: >= minimo quatro-gramas distintos (de <= 3 capítulos) num intervalo de 40 palavras, mesmo capítulo."""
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


# ---------------------------------------------------------------- registro dos achados (relatorios/achados-gregos.json)
import json


def registrar(script, obra, caps, arquivos, problemas='', arq_json='achados-gregos.json'):
    d = os.path.join(C.CACHE, 'relatorios')
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, arq_json)
    lst = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []
    lst = [x for x in lst if x['script'] != script]
    lst.append({'script': script, 'obra': obra, 'caps': sorted(caps), 'arquivos': arquivos, 'problemas': problemas})
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(lst, f, ensure_ascii=False, indent=1)
