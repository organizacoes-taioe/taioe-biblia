"""Auxiliar dos scripts esd-gregos-* e esd-ori-* (Esdras 1–10): obter() baixa PDFs da PG (khazarzar, pelo Wayback); extrair() varre por palavra-chave e citação da LXX de Esdras B (REGRAS_ESD);
achados_esdras_a() acha os trechos do Esdras A (apócrifo: três pajens de Dario, Zorobabel, «a verdade vence»), que só vão como pista."""
import os, sys, re, json, unicodedata, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_comum as C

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


NM_ESDRAS = SEP + r'(?:εσδρα[ςσ]?|εσδρου|εσδραν|εσδρα|εζρα[ςσ]?|εσρα[ςσ]?)(?![α-ω])'


def _esdras(ctx):
    r = []
    if R(r'γραμματ|νομου|νομον|βιβλ|γραφ|ανεγνω|ανενε|ανεκαιν|ανεκτησ|ανεγραψ|διδασκ|ιερευ|ανεβη|ανοδ|αρταξερξ|χειρ κυριου|χειρ του θεου', ctx): r.append(7)
    if R(r'νηστει|νηστευ|ποταμ|αουα|ευθειαν|φυλακ|αργυρ|σκευη|ευ ιδοντες|βαβυλ.{0,40}ανοδ', ctx): r.append(8)
    if R(r'γυναικ|αλλογεν|αλλοφυλ|ξεν|μιγ|μιξ|πορνει|σχισμ|διερρηξ|ηγνοησ|ετεκνοποι|εξομολογ|μετανο|προσευχ', ctx): r += [9, 10]
    return r


def _zorobabel(ctx):
    r = []
    if R(r'γενεαλογ|αρχων|αρχοντ|λαου|εκ σπερματος|σπερματ|δαυιδ|σαλαθιηλ|φαδαια|ηγουμεν|απο βαβυλ|επανελθ|ανεβη|επεστρεψ|επανοδ', ctx): r.append(2)
    if R(r'θεμελι|ναον|ναο |οικοδομ|ιησου|ιωσεδεκ|ιησουν|ιεσου|θυσιαστηρ|ολοκαυτ|αναστ', ctx): r += [3, 5]
    if R(r'αγγαι|αγγαιο|ζαχαρι|ορος|ο μεγας.{0,20}ορος|πεδιον|ουκ εν δυναμει|εν δυναμει|πνευματ|σφραγιδ|λιθον τον πρωτον|κορυφ|ελαι|λυχν', ctx): r += [5, 6]
    return r


def _ciro(ctx):
    r = []
    if R(r'ιερεμι|ησαι|χριστ|εβδομηκοντα|ναον|ναο |οικοδομ|αιχμαλω|ανεβ|περσ|ανεγερ|ηγειρ|επανελθ|επανοδ|βαβυλ|χρισ|ανοιξ|θυρας|εγω κυριος|σκευ', ctx): r.append(1)
    if R(r'σκευ.{0,40}ναβουχοδονοσορ|ναβουχοδονοσορ.{0,60}σκευ|σαναβασσαρ|σασαβασσαρ|μιθραδατ|αποσταλ|αποδοθ', ctx): r.append(1)
    if R(r'διαβαλ|κωλυ|εμποδ|αντικειμεν|σαμαρει|κουθαι|βασιλεια περσ|ετη κυρου|εως ετους δαρει', ctx): r.append(4)
    if R(r'ανευρ|ευρεθ.{0,30}κυρο|δαρει.{0,60}κυρο|κυρο.{0,60}δαρει|αρχεια|βιβλιοθηκ|διαταγμ|προσταγμ|δογμ', ctx): r.append(6)
    return r


def _dario(ctx):
    r = []
    if R(r'αγγαι|ζαχαρι|δευτερω ετει|δευτερου ετους|ετους δαρει|εως ετους|κωλυθ|επαυσ|ανεπαυσ|αργησ|ανεστη το εργον|διεκοπ', ctx): r += [4, 5]
    if R(r'αρχεια|βιβλιοθηκ|προσταγμ|διαταγμ|δογμ|εξεδοθ|ευρεθ|ανευρ|τελει|εξετελ|εγκαιν|τεσσαρων|περας|εξοδ', ctx): r += [5, 6]
    return r


def _artaxerxes(ctx):
    r = []
    if R(r'επιστολ|ρεουμ|σαμσαι|βελτεεμ|βασανι|κωλυ|διαβολ|παυσον|διαλελυμεν|ανοικοδομ|τειχ|πολιν.{0,20}αποστατ|ποιεισθαι|μισθωσι|σαμαρει', ctx): r.append(4)
    if R(r'εσδρα|γραμματ|νομου|ανεβη|προσταγμ|διαταγμ|επιστολ|εβδομηκοντα|εβδομαδ|εικοστ|χορηγ|ιερευς|σκευη|ειδ.{0,30}ετ', ctx): r.append(7)
    return r


def _ageo(ctx):
    r = []
    if R(r'ζοροβαβελ|ιησου|ιωσεδεκ|ναον|ναο |οικοδομ|οικον|δαρει|ετους|ετος', ctx): r += [5, 6]
    return r


def _semanas(ctx):
    r = []
    if R(r'εσδρα|αρταξερξ|προσταγμ|ανεβη|εικοστ|εικοστω|τειχ|ιερουσαλημ.{0,40}οικοδομ', ctx): r.append(7)
    if R(r'κυρο|ναον|ναο |αιχμαλω|εβδομηκοντα ετ|ιερεμι|απολυθ|επανελθ|ανεβ', ctx): r.append(1)
    return r


def _mix(ctx):
    r = []
    if R(r'αντικειμεν|εχθρ|σαμαρ|οικοδομ.{0,30}ναο|ναον.{0,40}οικοδομ', ctx) and R(r'ζοροβαβελ|ιησου|ιωσεδεκ|ρεουμ|σαμσαι|ουχ υμιν και ημιν|ουκ υμιν και ημιν|θελομεν οικοδομ|ζητουμεν τον θεον|απο ημερων ασαραδδων', ctx): r.append(4)
    if R(r'ουχ υμιν και ημιν|ουκ υμιν και ημιν|οικοδομησομεν|ασαραδδων|ασορδαν|ασαραδδων', ctx): r.append(4)
    if R(r'νεφθαρ|μιθραδατ|νεφθαρ|αδωναι|σεσσαβασαρ|ζεροβαβελ', ctx): r.append(1)
    if R(r'ειδαν.{0,40}προσωπ|οι ιερεις.{0,40}λευιται.{0,60}πρεσβυτ|πρεσβυτεροι.{0,60}θεμελι|εκλαυσαν|αλαλαγμ|φωνη μεγαλη|αινειν|ψαλλ|αινεσ|ο.τι αγαθος', ctx) and R(r'θεμελι|ναο|οικοδομ|ζοροβαβελ|ιησου', ctx): r.append(3)
    if R(r'σκηνοπηγ|σκηνη|εβδομου μηνος|εβδομω μηνι|ολοκαυτ|θυσιαστηρ', ctx) and R(r'ζοροβαβελ|ιησου|ιωσεδεκ|ναο|θεμελι', ctx): r.append(3)
    if R(r'φασεχ|φασεκ|πασχα|εγκαινι|δεκα.{0,6}ετ|εκατον μοσχ|διακοσιους κριους', ctx) and R(r'ιερε|λευιτ|ναο|ζοροβαβελ|δαρει|εγκαινι', ctx): r.append(6)
    if R(r'ιερατ|ιερευς.{0,40}ναθιν|ναθιναιο|ουριμ|θουμμιμ|γενεαλογ|βεζαι|υιοι|ακολουθ|εξεζητ|εγγραφ|ιατρ|ως τεσσαρακοντα|σαραφ|χρυσ.{0,30}αργυρ|ζωμ|κατηριθμ', ctx) and R(r'ζοροβαβελ|ιησου|ιωσεδεκ|ναθιν|εσδρα|βαβυλ|ανεβησαν|επεστρεψ', ctx): r.append(2)
    if R(r'διερρηξα|εσχισα|εσκισα|ετιλα|τριχ|θαμβ|τεθαμβ|καθημενος|προσευξ|ηυξατο|προσηυξ|κατεπεσεν|γονατ|ησχυνθ|ηισχυνθ|ηρυθρ|ανομι|εξομολογ|ενωπιον σου|προς σε τον θεον|ουκ ευρισκ|σχοινισματ|παξιλλ', ctx) and R(r'εσδρα|θεος μου|ανομι|γυναικ|αλλογεν|λαο|ισραηλ|ανομια|αμαρτι', ctx): r += [9]
    if R(r'σεχενι|σεχανι|εκβαλ|γυναικα|γυναικας.{0,40}εκβ|ορκισ|ορκου|διαθηκ.{0,30}γυναικ|εκβαλωμεν|ποιησομεν.{0,40}γυναικ|πασας τας γυναικας|τα τεκνα|εξ αυτων', ctx) and R(r'σεχενι|σεχανι|εσδρα|αλλογεν|αλλοτρι|ξεν|ισραηλ|ιερε|λευιτ|γυναικ', ctx): r.append(10)
    if R(r'ουκ εστιν πιστοτερ|αληθεια ισχυ|ισχυει η αληθ|μεγας.{0,12}η αληθεια|μεγαλη η αληθεια|υπερισχυει|τρεις νεανισκ|τρεις.{0,12}σωματοφυλ|ο οινος ισχυρ|ισχυροτεροι? ο βασιλευς|αι γυναικες|ισχυρα η γυνη|ισχυρα εστιν η γυνη|πονουσι.{0,20}γυναικ|αμοιβ', ctx) and R(r'δαρει|ζοροβαβελ|βασιλ|οινος|γυν|νεανισκ|αληθει', ctx): r.append(0)  # 0 = Esdras A (pista)
    return r


REGRAS_ESD = [
    (NM_ESDRAS, _esdras),
    (SEP + r'(?:ζοροβαβελ|ζεροβαβελ|ζοροβαβελου|ζοροβαβελον|ζοροβαβελ)', _zorobabel),
    (SEP + r'(?:κυρο[νςυ]?|κυρω|κυρου)(?![α-ω])', _ciro),
    (SEP + r'(?:δαρει[οωοςσ]?[νςσ]?|δαρειου|δαρειον|δαρειω)', _dario),
    (SEP + r'(?:αρταξερξ[ηου]?[νςσ]?|αρθασασθ|αρθασασθα|αρταξερξου|αρταξερξην)', _artaxerxes),
    (SEP + r'(?:αγγαι[οωςσ]?|αγγαιου|αγγαιον|αγγαιο)(?![α-ω])', _ageo),
    (SEP + r'(?:ιωσεδεκ|ιωσεδεχ|ιωσεδεκ)(?![α-ω])', lambda ctx: [3, 5] if R(r'ιησου|ιησουν|ιερευ|αρχιερ|ζοροβαβελ|ναο', ctx) else []),
    (SEP + r'(?:σαναβαλλατ|σαμσαι|ρεουμ|βελτεεμ|βασανι|σεμελιος|σαμελιου)(?![α-ω])', lambda ctx: [4]),
    (r'εβδομαδ[αεων]+.{0,200}(?:εσδρα|αρταξερξ|κυρο|προσταγμ|ναον|ναο )|(?:προσταγμ|εξοδο).{0,100}εβδομαδ|εβδομηκοντα εβδομαδ|εβδομηκοντα ετη.{0,120}κυρο|κυρο.{0,120}εβδομηκοντα ετη', _semanas),
    (r'αλλογεν[ωεησ]+.{0,40}γυναικ|γυναικα[σς]? αλλογεν|γυναικα[σς]? αλλοφυλ|γυναικα[σς]? αλλοτρι|γυναικα[σς]? ξεν|γυναικ[εας]+ ξεν|εκβαλ.{0,30}γυναικ|σεχενι|σεχανι|μιγνυσθαι.{0,30}αλλοφυλ|επεμιχθη.{0,40}σπερμα|σπερμα αγιον', lambda ctx: [9, 10]),
    (r'νηστεια.{0,30}ποταμ|αουα|ευθειαν οδον|χειρ κυριου αγαθ|χειρ του θεου.{0,40}αγαθ|ουκ ησχυνθ.{0,60}βασιλ|ησχυνθην αιτησαι', lambda ctx: [8]),
    (r'ετους εκατον|εκατον.{0,10}ταλαντ|ταλαντα.{0,10}αργυρ.{0,40}εκατον', lambda ctx: [7] if R(r'αρταξερξ|εσδρα|ιερευς|ναο', ctx) else []),
    (r'διερρηξα το ιματιον|διερρηξα τα ιματια|ετιλα απο της κεφαλης|εξεσπασα τας τριχας|καθημενος τεθαμβημενος|ιδου νυν ημεν υπολελειμμενοι|εσχισα τα ιματια', _mix),
    (r'(?:ουκ υμιν και ημιν|ουχ υμιν και ημιν) (?:οικοδομ)|ασαραδδων|απο ημερων ασαραδδων|θεμελι.{0,30}ναο.{0,40}(?:ζοροβαβελ|ιησου)|ηγειραν.{0,40}θυσιαστηρ|εκλαυσαν φωνη μεγαλη|ψαλλοντες.{0,20}ο.τι (?:αγαθος|εις τον αιωνα)|ο.τι εις τον αιωνα το ελεος αυτου', _mix),
    (r'τρεις νεανισκ|οι τρεις νεανισκ|τρεις.{0,12}σωματοφυλ|υπερισχυει η αληθεια|μεγαλη η αληθεια.{0,40}υπερισχ|μεγας.{0,12}η αληθεια|ισχυροτατος ο οινος|ο οινος ισχυρ|ισχυρα η γυνη|ισχυροτερος ο βασιλευς|ουκ εστιν.{0,20}ισχυροτερ.{0,20}αληθει', _mix),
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
    """[(a, b, cap, n)] regiões de citação da LXX de 2 Paralipômenos: >= minimo quatro-gramas distintos (de <= 3 capítulos) num intervalo de 40 palavras, mesmo capítulo."""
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
    regras = regras or REGRAS_ESD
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


# ---------------------------------------------------------------- varredura e gravação por autor
NOTA_PADRAO = ('Trechos de máquina: a janela em volta de cada ocorrência (entre «[…]» quando o corte é no meio da frase). Texto da «Ψηφιακή Πατρολογία» (Univ. do Egeu) da PG, domínio público; as marcas '
               'numéricas («5.118», «29.395») são páginas/colunas da edição; hifens e espaços no meio de palavras são da digitação. O contexto completo está no PDF citado em Fonte. Muito de Esdras tem paralelos em '
               '2 Cr 36,22-23, Ne 7–8, Ag, Zc, Is 44–45, Jr 25 e 29 e Dn 9: o trecho pode ser de lá (ver _pistas-gregos-paralelos.md). Os Padres citam a LXX, e a LXX tem DOIS livros (Esdras B = Esd + Ne; '
               'Esdras A = apócrifo, «III Esdras» da Vulgata, com os três pajens de Dario): o que for só do Esdras A foi posto em _pistas, não aqui.')
MAXB = 30


def varrer(fontes, grupo, prefixo, AUT, VOL, nota=None, ed_extra='', url_extra=''):
    """fontes: [(texto, autor_chave, titulo, url)]. Grava <prefixo>-<autor>-passagens.md em cada capítulo e as pistas do Esdras A. Devolve (arquivos, caps, tem{cap:set(autor)})."""
    ARQ, A_HITS = {}, []
    for t, aut, tit, url in fontes:
        por = extrair(t, REGRAS_ESD)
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
        campos = {'Autor': AUT[aut], 'Obra': '; '.join(titulos), 'Passagem': f'Esd {cap} (trechos que citam ou recordam o episódio; achados por palavra-chave ou citação da LXX)',
                  'Edição': f'PG {VOL[aut]} (marcas «NN.xxx» no texto = coluna)' + ed_extra, 'Fonte': ' | '.join(urls) + url_extra,
                  'Cobre': f'só {len(corpo)} trecho(s) em que as obras citam ou recordam este capítulo{extra} (janelas em volta da palavra-chave ou da citação da LXX; não é comentário contínuo)',
                  'Oriental': 'sim', 'Língua': 'grc'}
        C.gravar(cap, f'{prefixo}-{slug(aut)}-passagens', f'{AUT[aut].split(" (")[0]}: passagens sobre Esdras', campos, '\n\n'.join(corpo), nota or NOTA_PADRAO)
        tem.setdefault(cap, set()).add(aut)
        arquivos.append(f'{cap:03d}/base/{prefixo}-{slug(aut)}-passagens.md')
    return arquivos, tem, A_HITS


def pistas_esdras_a(grupo, A_HITS, cap_alvo=3):
    """Os trechos do Esdras A (1 Esdr 3–4: os três pajens; Zorobabel e «a verdade vence») vão como pista, no cap. 5 (1 Esdr 5,7 ss. ≈ Esd 2–3), com a obra e o começo do trecho."""
    por_obra = {}
    for aut, tit, url, b in A_HITS:
        por_obra.setdefault((aut, tit, url), []).append(b)
    for (aut, tit, url), bs in por_obra.items():
        ini = re.sub(r'\s+', ' ', bs[0].split('\n\n', 1)[-1])[:260]
        C.pista(cap_alvo, grupo, f'Esdras A (1 Esdr 3–4, os três pajens de Dario, Zorobabel e «a verdade vence»; só do apócrifo, não de Esd): {aut}, {tit} ({url}): {len(bs)} trecho(s); começo do 1.º: «{ini}…» (ler no PDF; conferir se é mesmo o Esdras A).')
    return len(por_obra)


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
