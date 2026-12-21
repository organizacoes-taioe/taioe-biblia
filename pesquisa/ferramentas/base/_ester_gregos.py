"""Auxiliar dos scripts est-gregos-* e est-ori-* (Ester 1–10; adaptado de _judite_gregos.py): obter()/texto_pdf() baixam os PDFs da PG (khazarzar, pelo Wayback; reaproveita os .txt já extraídos nas outras pastas de cache);
extrair() varre por nome, frase típica e citação da LXX de Ester (REGRAS_EST). Não há comentário grego corrido a Ester: tudo é PASSAGEM. O capítulo atribuído é por palavra-chave (conferir)."""
import os, sys, re, json, unicodedata, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_comum as C

WB_PASTAS = ['2024id_', '2023id_', '2022id_', '2021id_']
KH = 'http://khazarzar.skeptik.net/pgm/PG_Migne/'


def obter(pasta, arquivo, nome):
    """Baixa o PDF da PG pelo Wayback (tenta várias capturas; recusa a captura truncada em exatamente 1 MiB). Devolve o caminho ou None."""
    p = C.caminho(nome)
    if os.path.exists(p + '.txt'):
        return p
    ult = None
    for ts in WB_PASTAS:
        url = f'http://web.archive.org/web/{ts}/' + KH + up.quote(pasta) + '/' + up.quote(arquivo)
        try:
            q = C.baixar(url, nome, minimo=3000, tentativas=2, timeout=300)
        except Exception as e:  # noqa
            ult = e
            continue
        if os.path.getsize(q) == 1048576:
            os.remove(q)
            ult = 'captura truncada em 1 MiB'
            continue
        return q
    print('  não obtido:', pasta, arquivo, ult)
    return None


def texto_pdf(pasta, arquivo, nome):
    """Texto bruto do PDF (cache em .txt; o PDF é apagado depois de extraído) ou None."""
    p = C.caminho(nome)
    for outro in C.CACHES_OUTROS:
        if os.path.exists(os.path.join(outro, nome + '.txt')):
            return C.ler(os.path.join(outro, nome + '.txt'))
    if not os.path.exists(p + '.txt'):
        q = obter(pasta, arquivo, nome)
        if not q:
            return None
        C.pdf_texto(nome)
        C.apagar(nome)
    return C.ler(p + '.txt')




SEP = r'(?<![α-ω])'
FOOT = re.compile(r'^(Ερευνητικό έργο|Εργαστήριο|Χρηματοδότηση|Χρηµατοδότηση|Πανεπιστήµιο|Πανεπιστήμιο|Επιτρέπεται|Εργαστήριο ∆ιαχείρισης).*$', re.M)


def R(rx, ctx):
    return re.search(rx, ctx) is not None


# Textos sem acento, minúsculos, ς -> σ (ver sa()). Cada regra: (padrão, função(contexto) -> capítulos de Ester na nossa tradução).
# Nomes: Ἐσθήρ, Μαρδοχαῖος, Ἀμάν (Ἀμὰν tem homônimos: só com contexto), Ἀρταξέρξης/Ἀσσουῆρος/Ἀχασουήρος (também Esdras, Daniel, Tobias:
# só com contexto de Ester), Ἀστίν/Οὐαστί (a rainha deposta), Φρουραί/Πουρίμ (a festa).
NM_ESTER = SEP + r'εσθηρ(?![α-ω])'
NM_MARD = SEP + r'μαρδοχα[α-ω]*'
NM_AMAN = SEP + r'αμαν(?![α-ω])'
NM_VASTI = SEP + r'(?:ουαστι|ουασθι|αστιν|βασθι)(?![α-ω])'
NM_PURIM = SEP + r'(?:πουριμ|φρουραι|φουραι|φουρδαιων|φρουραισ|φρουρεοι)(?![α-ω])'
NM_ARTAX = SEP + r'(?:αρταξερξ|ασσουηρ|ασουηρ|αχασουηρ|ασσυηρ|αχασυηρ|ξερξ)[α-ω]*'
CTX_EST = r'εσθηρ|μαρδοχα|ουαστι|ουασθι|φρουραι|πουριμ|(?<![α-ω])αμαν(?![α-ω]).{0,300}(?:ιουδαι|βασιλ|μαρδοχ|εσθηρ)|(?:ιουδαι|βασιλ|μαρδοχ|εσθηρ).{0,300}(?<![α-ω])αμαν(?![α-ω])|ασσουηρ|αχασουηρ|βουγαι|αμαδαθ'


def _cap(ctx):
    """Capítulos de Ester sugeridos pelo contexto (palavras da LXX e dos Padres)."""
    r = []
    if R(r'ουαστι|ουασθι|αστιν|συμποσι.{0,60}(?:βασιλ|ιουδαι)|εκατον εικοσι επτα χωρ|εκατον εικοσι επτα σατραπ|ανενευ|μη ελθειν|ου βουλεται ελθειν|εικοσιεπτα|δυο δρακοντ|ενυπνι', ctx): r.append(1)
    if R(r'παρθεν.{0,60}(?:ωραι|καλλ|βασιλ)|δωδεκα μην.{0,60}(?:μυρ|αλειφ|θεραπ)|μυρισμ|(?<![α-ω])γαι(?![α-ω])|υπεδειξεν το γενοσ|ουκ υπεδειξεν|υποδειξ.{0,30}γενοσ|ανατραφ|ηδυνατο.{0,40}θρεπτ|επιβουλ.{0,40}ευνουχ|βαγαθα|(?<![α-ω])θαρρ?α(?![α-ω])|διαδημα.{0,30}βασιλισσ|εγημεν.{0,40}εσθηρ', ctx): r.append(2)
    if R(r'αμαδαθ|βουγαι|βουγαιον|αγαγιτ|προσεκυν.{0,60}μαρδοχαι|ουκ προσεκυν|ουχ υπεκλιν|κληρο[υσ].{0,60}(?:ημερ|μην)|πουρ(?![α-ω])|δεκατεσσαρ|τρισκαιδεκατ|μυρια ταλαντ|αργυρι.{0,40}μυρι|εθνοσ διεσπαρμεν|διεσπαρμενον.{0,30}εθνοσ|απολεσαι.{0,40}(?:γενοσ|εθνοσ).{0,40}ιουδαι|αναιρεθηναι.{0,40}ιουδαι|επιστολ.{0,60}αναιρε|εκτρ?ιψαι|ολεθρ.{0,40}ιουδαι', ctx): r.append(3)
    if R(r'σακκον και σποδον|σακκον.{0,20}σποδον|αχραθαι|τισ οιδεν ει εισ τον καιρον|εισ τον καιρον τουτον|ουκ εισελθ.{0,30}(?:βασιλ|χωρισ κλ)|τρεισ ημερασ.{0,40}(?:νηστ|μη φαγ)|νηστευσα|κυριε κυριε βασιλευ|βασιλευ παντοκρατορ|μονη.{0,20}ουκ εστιν βοηθοσ|ο κινδυνοσ μου εν χειρι|δοσ λογον ευρυθμον|εκ βιβλιου πατριασ|ανεγνωριζ.{0,20}ηκουον|βδελυσσομαι.{0,30}κοιτ|ακαθαρτ.{0,30}λεχοσ|ο θεοσ ο ισχυων επι παντασ|θεοσ ο ισχυων|εξαιρου ημασ|αδωναι|πεποιθ|ρυσαι ημασ|μνησθητι κυριε', ctx): r.append(4)
    if R(r'τριτη ημερα|τη τριτη ημερα|ενεδυσατο.{0,40}δοξ|ραβδον χρυσην|ηψατο.{0,30}ακρου τησ ραβδου|ακρου τησ ραβδου|ευρεν χαριν|εξεστη.{0,30}βασιλισσ|μετεβαλεν.{0,40}πνευμα|ηπιασεν|ημισου τησ βασιλειασ|εωσ ημισουσ τησ βασιλειασ|το ημισυ τησ βασιλειασ|ξυλον.{0,30}πεντηκοντα πηχ|πεντηκοντα πηχων|διπνον|δειπνον.{0,60}αμαν|εκαλεσεν.{0,30}ζωσαρα|ζωσαρα', ctx): r.append(5)
    if R(r'υπνοσ|ακοιμ|αγρυπν|βιβλιον μνημοσυν|βιβλιον υπομνηματ|υπομνηματων|βιβλον.{0,20}μνημοσυν|αναγινωσκ.{0,40}βιβλι|στολην δοξησ|περιβαλ.{0,40}στολ|ιππον|ιππω|πλατεια|εκηρυξεν.{0,60}ουτωσ εσται|οτι καλον|ουτωσ ποιηθησεται|αμαν.{0,200}(?:στολ|ιππ|πλατει)', ctx): r.append(6)
    if R(r'εκρεμασ|εκρεμασθη|σταυρω|ξυλω.{0,60}(?:ητοιμασ|εκρεμ)|εκρεμασαν.{0,30}αμαν|ηρβωνα|αρβωνα|ετοιμασ.{0,60}ξυλον|ξυλον.{0,40}ητοιμασεν|ουα.{0,3}ηλθον|κλινη|κλινησ|τισ.{0,20}ο τολμησασ|εν τω οικω|εδεηθη.{0,30}βασιλισσ|κατεκλιν|επι τησ κλινησ', ctx): r.append(7)
    if R(r'δακτυλ|δακτυλιον|αντιγραφον|απογραφον.{0,60}επιστολ|επιστολ.{0,60}ιουδαι.{0,60}(?:ζην|νομ|χρησθαι)|χρησθαι τοισ ιδιοισ νομοισ|τοισ ιδιοισ νομοισ|δικαιοτατοισ|υιοι.{0,30}υψιστου|θεου ζωντοσ|δεκατη τριτη|τρισκαιδεκατ.{0,40}αδαρ|ησυχ.{0,20}ιουδαι|εσωσεν.{0,30}ιουδαι|επιστολ.{0,40}αρταξερξ|εγγραφ.{0,30}βασιλ', ctx): r.append(8)
    if R(r'φρουραι|πουριμ|φρουραισ|τεσσαρεσκαιδεκατ|δεκατη τεταρτη|πεντεκαιδεκατ|δεκα υιουσ|οι δεκα υιοι|ημερα.{0,40}ευφροσυν|ημερασ.{0,30}φρουρ|εορτ.{0,30}φρουρ|ημερασ.{0,30}πουρ|μνημοσυν.{0,40}ημερ|αναγραφ.{0,30}ημερ|εκτεινα.{0,20}χειρα|πουρ(?![α-ω])|σουσοισ.{0,60}(?:τριακοσ|πεντακοσ)|πεντακοσιουσ ανδρασ', ctx): r.append(9)
    if R(r'πηγη μικρα|πηγη η μικρα|ποταμοσ.{0,60}(?:φωσ|ηλιοσ)|φωσ και ηλιοσ και υδωρ|υδωρ πολυ|οι δυο δρακοντεσ|εγω ειμι.{0,20}και αμαν|εσωσεν κυριοσ τον λαον|ερρυσατο ημασ κυριοσ|κληρουσ δυο|δευτεροσ.{0,30}(?:βασιλ|αρταξερξ)|εθνη.{0,20}συνηχθησαν|τα εθνη.{0,40}απολεσαι|το ονομα αυτων|υπερ.{0,30}αυτων.{0,50}ο λαοσ|σημεια και τερατα|επι τω βασιλει ασσουηρ|φορον|εκδοσισ|βασιλευσ.{0,20}φορολογ', ctx): r.append(10)
    return r


def _ester(ctx):
    """Ἐσθήρ (o livro, a rainha)."""
    r = _cap(ctx)
    if r:
        return r
    if R(r'εβραι|κανον|αποκρυφ|τωβι|ιουδιθ|σωσανν|μακκαβ|βιβλι|γραφ|εκκλησια|αναγινωσκ|ακανονιστ', ctx):
        return [1]  # o livro como um todo (cânon, uso nas Igrejas)
    return [4]  # a intercessão arriscada é o que mais se cita (1 Clem 55)


def _mard(ctx):
    r = _cap(ctx)
    return r or [3]


def _aman(ctx):
    if not R(CTX_EST, ctx):
        return []  # Ἀμάν = Amon/Amós ou outro
    r = [c for c in _cap(ctx) if c in (3, 5, 6, 7, 9)]
    return r or [7]


def _vasti(ctx):
    if not R(r'βασιλισσ|βασιλιση|εσθηρ|ασσουηρ|αρταξερξ|συμποσι|γυνα', ctx):
        return []
    r = [c for c in _cap(ctx) if c in (1, 2)]
    return r or [1]


def _purim(ctx):
    if not R(r'εσθηρ|μαρδοχα|ιουδαι|αμαν|εορτ|ημερ|κληρ', ctx) and R(r'φρουραι', ctx):
        return []  # φρουραί = guardas
    if not R(r'εσθηρ|μαρδοχα|ιουδαι|αμαν|εορτ|κληρ|πουριμ|ημερασ.{0,30}φρουρ', ctx):
        return []
    return [9]


def _artax(ctx):
    if not R(CTX_EST, ctx):
        return []  # o Artaxerxes de Esdras e Neemias; Assuero de Daniel e Tobias
    r = [c for c in _cap(ctx) if c in (1, 2, 3, 8)]
    return r or [1]


def _com(caps, extra=''):
    """Frase que tem paralelo noutro livro: só vale com contexto de Ester."""
    rx = CTX_EST + (('|' + extra) if extra else '')
    return lambda ctx: list(caps) if R(rx, ctx) else []


REGRAS_EST = [
    (NM_ESTER, _ester),
    (NM_MARD, _mard),
    (NM_AMAN, _aman),
    (NM_VASTI, _vasti),
    (NM_PURIM, _purim),
    (NM_ARTAX, _artax),
    # o sonho de Mardoqueu (1,1a-1k) e a sua explicação (10,3a-3k): as duas fontes, o rio e os dois dragões
    (r'δυο δρακοντεσ|οι δυο δρακοντεσ|πηγη μικρα η εγενετο εισ ποταμον|ποταμοσ ο φωσ και ηλιοσ', _com([1, 10], r'δρακοντ')),
    (r'εσωσεν κυριοσ τον λαον αυτου|ερρυσατο ημασ κυριοσ εκ παντων των κακων τουτων', _com([10])),
    # as orações de Mardoqueu e de Ester (4,17a-17kk)
    (r'κυριε κυριε βασιλευ παντοκρατορ εν γαρ εξουσια σου|κυριε βασιλευ των θεων|βοηθησον μοι τη μονη|μονη και μη εχουση βοηθον πλην σου|ο κινδυνοσ μου εν χειρι μου|δοσ λογον ευρυθμον εισ το στομα μου|μεταβαλε την καρδιαν αυτου εισ μισοσ|εγω δε εκ βιβλιου πατριασ|ουκ ανεκλινα|ουκ εφαγεν η δουλη σου τραπεζαν αμαν|ουκ εφαγον τραπεζαν αμαν', _com([4])),
    # «quem sabe se não foi para um momento como este que chegaste ao reino» (4,14)
    (r'τισ οιδεν ει εισ τον καιρον τουτον εβασιλευσασ|εισ τον καιρον τουτον εβασιλευσασ|ει εισ τον καιρον τουτον', _com([4], r'βασιλισσ|μαρδοχ')),
    # a súplica a Deus antes de entrar (4,17; 5,1): «tinha a face de quem ama, mas o coração apertado de medo»
    (r'ιλαρω προσωπω|καρδια δε αυτησ ην εστενωμενη απο του φοβου|ωσ ειδεν η βασιλισσα εσθηρ.{0,60}χαριν|ετεροισ ευρεν χαριν', _com([5])),
    # «Deus dos hebreus» e o decreto a favor dos judeus (8,12a-12cc; «nossos salvadores... Deus dos judeus»): só com contexto de Ester
    (r'τοισ ιουδαιοισ χρησθαι τοισ εαυτων νομοισ|τουσ δε ιουδαιουσ.{0,40}υιουσ του υψιστου|υιουσ του υψιστου μεγιστου ζωντοσ θεου|τον κατευθυνοντα ημιν τε και τοισ προγονοισ ημων την βασιλειαν', _com([8])),
    # o edito de Amã (3,13a-13h): «ἔθνος ... ἀντίθετον πᾶσιν»; «uma nação malévola, rebelde às leis de todas as nações»
    (r'εθνοσ τι δυσμενεσ|εθνοσ.{0,40}ανθρωπων.{0,60}νομοισ.{0,40}αλλοιοσ|διαφορουσ.{0,30}νομουσ|δυσνουν.{0,60}εθνοσ|διαστρεφον.{0,60}νομουσ|απωλεια.{0,30}ιουδαιων', _com([3])),
    # Mardoqueu e Ester como exemplos (1 Clem 55; Orígenes; Atanásio; Crisóstomo): lista de mulheres e homens fortes
    (r'(?:ιουδιθ|δεββωρα|ιαηλ|σωσαννα|ρουθ|ανναν?)[^.]{0,80}εσθηρ|εσθηρ[^.]{0,80}(?:ιουδιθ|δεββωρα|ιαηλ|σωσαννα|ρουθ)', lambda ctx: _cap(ctx) or [4]),
    # a festa de Purim com outro nome: «dias dos Φρουραί» (9,26.28); «ἡμέρα τῶν Φρουραί»
    (r'ημερασ τουσ φρουρα|ημεραι των φρουραι|ημερασ των φρουραι', lambda ctx: [9]),
]


def sa(t):
    idx, buf = [], []
    for k, ch in enumerate(t):
        for d in unicodedata.normalize('NFD', ch):
            if not unicodedata.combining(d):
                buf.append(d.lower().replace('∆', 'δ').replace('ς', 'σ').replace('\n', ' '))
                idx.append(k)
    # junta a palavra partida no fim da linha («δεξα- μένοις»)
    ob, oi, k, n = [], [], 0, len(buf)
    while k < n:
        if buf[k] == '-' and k + 1 < n and buf[k + 1] == ' ' and k > 0 and buf[k - 1].isalpha():
            k += 2
            continue
        ob.append(buf[k])
        oi.append(idx[k])
        k += 1
    buf, idx = ob, oi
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


def lxx_regioes(t, minimo=8):
    """[(a, b, cap, n)] regiões de citação da LXX de Ester: >= minimo quatro-gramas distintos (de <= 3 capítulos) num intervalo de 40 palavras, mesmo capítulo."""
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
    regras = regras or REGRAS_EST
    s, idx = sa(t)
    por = {}  # cap -> [(a, b, origem)]
    for pat, f in regras:
        for m in re.finditer(pat, s):
            a, b = idx[m.start()], idx[min(m.end(), len(idx)) - 1] + 1
            ctx = s[max(0, m.start() - 320):m.end() + 320]
            caps = sorted(set(f(ctx)))
            if len(caps) > 3:  # passagem que resume o livro inteiro (ou nomes demais): vai ao capítulo 1, como menção geral
                caps = [1]
            for cap in caps:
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


# ---------------------------------------------------------------- varredura e gravação por autor
NOTA_PADRAO = ('Passagens de máquina: a janela em volta de cada ocorrência (entre «[…]» quando o corte é no meio da frase), achada por nome (Ἐσθήρ, Μαρδοχαῖος, Ἀμάν, Ἀρταξέρξης/Ἀσσουῆρος, Οὐαστί, Φρουραί/Πουρίμ), por frase típica (τίς οἶδεν εἰ εἰς τὸν καιρὸν τοῦτον ἐβασίλευσας; ξύλον πεντήκοντα πηχῶν; δός λόγον εὔρυθμον εἰς τὸ στόμα μου) ou por citação da LXX de Ester. '
               'Nenhum Padre grego comentou Ester seguidamente: são citações e alusões. Texto da «Ψηφιακή Πατρολογία» (Univ. do Egeu) da PG, domínio público; as marcas numéricas («5.118», «29.395») são páginas/colunas da edição; hifens e espaços no meio de palavras são da digitação. '
               'O capítulo é atribuído pelo conteúdo e pode estar errado; Ἀρταξέρξης aparece também em Esdras e Neemias, e Ἀμάν, Φρουραί (guardas) e Ἀστίν têm homônimos (ver _pistas-gregos-paralelos.md). Numeração: a nossa tradução segue o grego, com os versículos da Nova Vulgata.')
MAXB = 30


def varrer(fontes, grupo, prefixo, AUT, VOL, nota=None, ed_extra='', url_extra=''):
    """fontes: [(texto, autor_chave, titulo, url)]. Grava <prefixo>-<autor>-passagens.md em cada capítulo (as pistas ficam por conta do script). Devolve (arquivos, caps, tem{cap:set(autor)})."""
    ARQ, A_HITS = {}, []
    for t, aut, tit, url in fontes:
        por = extrair(t, REGRAS_EST)
        tot = 0
        for cap in sorted(por):
            if cap == 0:
                bl = blocos_de(t, tit, por, 0)
                A_HITS += [(aut, tit, url, b) for b in bl]
                continue
            if cap not in C.CAPS:
                continue
            blocos = blocos_de(t, tit, por, cap)
            ARQ.setdefault((aut, cap), []).append((tit, url, blocos))
            tot += len(blocos)
        print(f'{aut:12s} {tit[:55]:55s} {tot:3d} trechos', {c: len(v) for c, v in sorted(por.items())})
    arquivos, tem = [], {}
    for (aut, cap), obras in sorted(ARQ.items(), key=lambda x: (x[0][1], x[0][0])):
        corpo, titulos, urls = [], [], []
        for tit, url, blocos in obras:
            titulos.append(tit)
            urls.append(url)
            corpo += blocos
        nb = len(corpo)
        extra = ''
        if nb > MAXB:
            corpo = corpo[:MAXB]
            extra = f' (cortado nos primeiros {MAXB} de {nb})'
        campos = {'Autor': AUT[aut], 'Obra': '; '.join(titulos), 'Passagem': f'Est {cap} (passagens que citam ou recordam o livro; capítulo atribuído por palavra-chave ou citação da LXX, a conferir; numeração da nossa tradução = Nova Vulgata)',
                  'Edição': f'PG {VOL[aut]} (marcas «NN.xxx» no texto = coluna)' + ed_extra, 'Fonte': ' | '.join(urls) + url_extra,
                  'Cobre': f'só {len(corpo)} trecho(s) em que as obras citam ou recordam este capítulo{extra} (janelas em volta da palavra-chave ou da citação da LXX; não é comentário contínuo)',
                  'Oriental': 'sim', 'Língua': 'grc'}
        C.gravar(cap, f'{prefixo}-{slug(aut)}-passagens', f'{AUT[aut].split(" (")[0]}: passagens sobre Ester', campos, '\n\n'.join(corpo), nota or NOTA_PADRAO)
        tem.setdefault(cap, set()).add(aut)
        arquivos.append(f'{cap:03d}/base/{prefixo}-{slug(aut)}-passagens.md')
    return arquivos, tem, A_HITS


def baixar_lista(pasta, arquivos, aut, pref, falhas, ts_cabecalho=''):
    """arquivos: [(arquivo.pdf, titulo)]. Devolve [(texto, aut, titulo, url)]; anota em `falhas` o que não veio (ou veio truncado)."""
    fontes = []
    for arq, tit in arquivos:
        nome = f'{pref}-' + re.sub(r'\W+', '-', arq.replace('.pdf', '')) + '.pdf'
        t = texto_pdf(pasta, arq, nome)
        if t is None:
            falhas.append(f'{tit} ({arq}): não baixado ou captura truncada')
            continue
        url = C.khazarzar_url(pasta, arq) + ' (fora do ar em 12/2026; cópia do Wayback Machine: http://web.archive.org/web/2024/' + KH + up.quote(pasta) + '/' + up.quote(arq) + ')'
        fontes.append((t, aut, tit, url))
    return fontes


# ---------------------------------------------------------------- roteiro comum dos scripts est-gregos-<autor>
def lote(script, GR, prefixo, AUT, VOL, fontes, falhas=(), pistas=(), nota=None, descr='', caps_ausente=True, obras_txt=''):
    """Varre `fontes` [(texto, autor_chave, titulo, url)], grava <prefixo>-<autor>-passagens.md por capítulo, ausentes/pistas e o registro.
    pistas: [(cap, texto)]."""
    arquivos, tem, A_HITS = varrer(fontes, GR, prefixo, AUT, VOL, nota=nota)
    chaves = list(AUT)
    if caps_ausente:
        for cap in C.CAPS:
            falt = [a for a in chaves if a not in tem.get(cap, set())]
            if falt:
                C.ausente(cap, GR, 'Varridos por nome, frase típica e citação da LXX, sem passagem que trate deste capítulo: ' + ', '.join(AUT[a].split(' (')[0] for a in falt) + (' (obras varridas: ' + obras_txt + ')' if obras_txt else '') + '.')
    for f in falhas:
        C.pista(1, GR, 'Obra não varrida (' + f + '); tentar de novo ou ler direto na PG.')
    for cap, tx in pistas:
        C.pista(cap, GR, tx)
    if A_HITS:
        print(len(A_HITS), 'trechos sem capítulo (cap 0) descartados')
    C.gravar_extras(GR)
    C.finalizar()
    caps = sorted(set(c for c, s in tem.items() if s))
    registrar(script, descr or GR, caps, arquivos, ('não baixado: ' + '; '.join(falhas) + '; ' if falhas else '') + 'janelas aproximadas; capítulo por palavra-chave')
    return arquivos, tem


def colher(pasta, aut, lista, falhas, pref):
    """lista: [(arquivo.pdf, titulo)]. Usa o .txt já extraído na pasta de cache de outros livros (nomes `g-<arquivo em minúsculas, hifens>.pdf.txt`, de Samuel) ou baixa pelo Wayback (nome `<pref>-<arquivo>.pdf`)."""
    fontes, novas = [], []
    for arq, tit in lista:
        base = arq.replace('.pdf', '')
        ach = None
        slugg = re.sub(r'[^a-z0-9]+', '-', base.lower()).strip('-')
        for outro in [C.CACHE] + C.CACHES_OUTROS:
            for nome in (f'g-{slugg}.pdf.txt', f'{pref}-' + re.sub(r'\W+', '-', base) + '.pdf.txt'):
                q = os.path.join(outro, nome)
                if os.path.exists(q):
                    ach = q
                    break
            if ach:
                break
        if ach:
            url = C.khazarzar_url(pasta, arq) + ' (fora do ar em 12/2026; cópia do Wayback Machine: http://web.archive.org/web/2024/' + KH + up.quote(pasta) + '/' + up.quote(arq) + ')'
            fontes.append((C.ler(ach), aut, tit, url))
        else:
            novas.append((arq, tit))
    fontes += baixar_lista(pasta, novas, aut, pref, falhas)
    return fontes
