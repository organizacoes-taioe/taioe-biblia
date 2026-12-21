"""Auxiliar dos scripts jdt-gregos-* e jdt-ori-* (Judite 1–16; adaptado de _tobias_gregos.py): obter()/texto_pdf() baixam os PDFs da PG (khazarzar, pelo Wayback; reaproveita os .txt já extraídos nas outras pastas de cache);
extrair() varre por nome, frase típica e citação da LXX de Judite (REGRAS_JDT). Não há comentário grego corrido a Judite: tudo é PASSAGEM. O capítulo atribuído é por palavra-chave (conferir)."""
import os, sys, re, json, unicodedata, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _judite_comum as C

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


# Textos sem acento, minúsculos, ς -> σ (ver sa()). Cada regra: (padrão, função(contexto) -> capítulos de Judite na nossa tradução).
# Nomes: Ἰουδίθ/Ἰουδήθ/Ἰουδείθ (em Gn 26,34 há outra, mulher de Esaú: excluída), Ὀλοφέρνης, Ἀχιώρ, Βαγώας (há outro, o eunuco
# persa de Josefo e dos historiadores: só com contexto de Judite), Βαιτυλούα, Ὀζίας (o de Betúlia, não o rei Ozias), Ἀρφαξάδ
# (o rei dos medos de Jdt 1, não o de Gn 10–11).
NM_JUDITE = SEP + r'ιουδ(?:ει|ι|η)[θτ](?![α-ω])'
NM_OLOF = SEP + r'ολο[φπ]ερν[α-ω]*'
NM_AQUIOR = SEP + r'αχιωρ(?![α-ω])'
NM_BAGOAS = SEP + r'βαγω(?:ασ|α|ου|αν|ασ)(?![α-ω])'
NM_BETULIA = SEP + r'β[αε][ιυ]?τ[υο]+λου[α-ω]*'
NM_OZIAS = SEP + r'οζι(?:ασ|ου|αν|α)(?![α-ω])'
NM_ARFAXAD = SEP + r'αρφαξα[δτ](?![α-ω])'
CTX_JDT = r'ιουδ(?:ει|ι|η)[θτ](?![α-ω])|ολο[φπ]ερν|αχιωρ|β[αε][ιυ]?τ[υο]+λου'


def _cap(ctx):
    """Capítulos de Judite sugeridos pelo contexto (palavras da LXX e dos Padres)."""
    r = []
    if R(r'αρφαξα|εκβατανα|ραγαυ|υδασπ|πυργ.{0,30}πηχ', ctx): r.append(1)
    if R(r'εκατον εικοσι χιλιαδ|καμηλ|ιαφεθ|αρχιστρατηγ|δευτερον οντα μετ|εκδικησ.{0,30}πασαν την γην', ctx): r.append(2)
    if R(r'στεφανων|χορων και τυμπανων|αλση|εξεκοψ|μονω τω ναβουχοδονοσορ|επικαλεσ.{0,30}εισ θεον|σκυθων πολ', ctx): r.append(3)
    if R(r'ιωακιμ|σακκ|σποδ|θυσιαστηρι|αναβασεισ τησ ορεινησ|εκραξαν.{0,30}θεον|εταπεινουσαν|ταπεινωσ.{0,30}νηστει', ctx): r.append(4)
    if R(r'αχιωρ.{0,300}(?:χαλδαι|μεσοποταμ|αιγυπτ|ερυθρα|αγνοημα|σκανδαλ|αμαρταν)|(?:χαλδαι|αγνοημα|σκανδαλον).{0,300}αχιωρ|ηγουμενοσ.{0,20}αμμων', ctx): r.append(5)
    if R(r'αχιωρ.{0,300}(?:εδησαν|παρεδωκ|προφητευσ|χαβρι|χαρμι|απερριμμεν|εκκλησια)|τισ θεοσ ει μη ναβουχοδονοσορ|συ αχιωρ και οι μισθωτοι', ctx): r.append(6)
    if R(r'πηγα[σι].{0,40}υδατ|υδραγωγ|εδιψ|διψ[ηα]|λακκοι|εξελιπ.{0,30}υδ|πεντε ημερ|ημερασ πεντε|τριακοντα τεσσαρ|παραδ.{0,20}την πολιν', ctx): r.append(7)
    if R(r'χηρ[αεο]|μεραρι|μανασση|θερισμου κριθων|ενηστευ|πρεσβυτερ|πειραζ|επειρασ|εκπειραζ|απειληθηναι|διαιτηθηναι|βαθοσ καρδιασ|ενεχυραζ|μακροθυμ|ευχαριστησωμεν|νουθετησ|εφοβειτο τον θεον|σωφροσυν|σωφρον', ctx): r.append(8)
    if R(r'συμεων|προσευχ|ηυξατο|εβοησ|ταπεινων ει|ελαττονων|αντιλημπτωρ|αντιληπτωρ|απεγνωσμεν|απηλπισμεν|σκεπαστησ|ου γαρ εν πληθει|χειλεων απατησ|εν χειρι θηλειασ|δινα', ctx): r.append(9)
    if R(r'εκοσμησ|εκαλλωπισ|καλλωπιζ|μυρω|μιτρα|χλιδων|ψελ[ιλ]ια|δακτυλιουσ|ιματια.{0,15}ευφροσυν|περιειλατο|προφυλακ|εθαυμα.{0,30}καλλ|τω καλλει|το καλλοσ', ctx): r.append(10)
    if R(r'θαρσησον γυναι|θαρσει γυναι|ζη.{0,12}ναβουχοδονοσορ|απαρχασ του σιτου|δεκατασ του οινου|σοφια.{0,20}λογων|καλω τω προσωπω|συνεσει λογων|ωσ προβατα οισ ουκ εστιν ποιμην', ctx): r.append(11)
    if R(r'βαγω|εβαπτιζετο|εν τη παρεμβολη επι τησ πηγησ|τετραημερ|τεταρτη|ποτον|δειπν|συμποσι|επιεν.{0,30}οινο|οινον πολυν|μεθ[ηυ]|εξεστη η καρδια|ου φαγομαι εξ αυτων', ctx): r.append(12)
    if R(r'κεφαλ|ακινακ|επαταξ|παταξ|τραχηλ|απετεμ|αποτεμ|αφειλ|πηρα|ανοιξατε.{0,20}πυλ|ευλογητη συ|κωνωπ|ανειλ|αναιρ|εφονευσ|απεκτειν|καρατομ|ξιφ|μαχαιρ|κραταιωσον με', ctx): r.append(13)
    if R(r'κρεμασ|περιετεμ.{0,60}αχιωρ|αχιωρ.{0,200}(?:επιστευσ|περιετεμ|προσετεθη)|διερρηξ|μια γυνη των εβραιων|εποιησεν αισχυνην|ολοφερνησ χαμαι|ουκ εστιν η κεφαλη', ctx): r.append(14)
    if R(r'εφυγον|εισ φυγην|σκυλ[αε]|υψωμα ιερουσαλημ|γαυριαμα|καυχημα μεγα|θυρσ|ελαια[σν]? .{0,20}εστεφαν|τριακοντα ημερ|εσκυλευσ', ctx): r.append(15)
    if R(r'υμν[οη]|ωδη|ασμα|ασατε|τυμπαν|κυμβαλ|συντριβων πολεμουσ|εξηλθεν ασσουρ|σανδαλιον.{0,20}ηρπασ|ηχμαλωτισεν ψυχην|σκωληκ|εχηρευ|εκατον πεντε|αναθημα|ανεθηκ|εγηρασ|κατεγηρασ|ουκ ην ετι ο εκφοβων|δουλευσατω πασα η κτισισ', ctx): r.append(16)
    return r


def _judite(ctx):
    """Ἰουδίθ: a de Betúlia (a mulher de Esaú, Gn 26,34, fica de fora)."""
    if R(r'ησαυ|βεηρ|χετταιου|βασεμαθ|βασεμμαθ|ελων', ctx) and not R(r'ολο[φπ]ερν|αχιωρ|β[αε][ιυ]?τ[υο]+λου|χηρ|εσθηρ', ctx):
        return []
    r = _cap(ctx)
    if r:
        return r
    if R(r'εβραι|κανον|αποκρυφ|τωβι|εσθηρ|σωσανν|μακκαβ|βιβλι|γραφ|εκκλησια|αναγινωσκ', ctx):
        return [1]  # o livro como um todo (cânon, uso nas Igrejas)
    return [13]  # a façanha é o que mais se cita


def _olof(ctx):
    r = [c for c in _cap(ctx) if c not in (8, 9)] or []
    if R(r'ιουδ(?:ει|ι|η)[θτ]|γυν[ηα]|θηλει|χηρ', ctx) and 13 not in r:
        r.append(13)
    return sorted(set(r)) or [2]


def _aquior(ctx):
    r = [c for c in _cap(ctx) if c in (5, 6, 11, 14)]
    return r or [5]


def _bagoas(ctx):
    if not R(CTX_JDT, ctx):
        return []
    r = [c for c in _cap(ctx) if c in (12, 13, 14)]
    return r or [12]


def _betulia(ctx):
    r = [c for c in _cap(ctx) if c in (4, 6, 7, 8, 10, 13, 15, 16)]
    return r or [7]


def _ozias(ctx):
    if not R(CTX_JDT + r'|χαβρι|χαρμι', ctx):
        return []  # o rei Ozias (2 Cr 26; Is 6,1)
    r = [c for c in _cap(ctx) if c in (6, 7, 8, 10, 13, 15)]
    return r or [7]


def _arfaxad(ctx):
    if not R(r'εκβατανα|ναβουχοδονοσορ|μηδων|ραγαυ|ιουδ(?:ει|ι|η)[θτ]|ολο[φπ]ερν', ctx) or R(r'σαλα|καιναν|εβερ|σημ(?![α-ω])', ctx):
        return []  # o filho de Sem (Gn 10,22; 11,10-13; Lc 3,36)
    return [1]


def _com(caps, extra=''):
    """Frase que tem paralelo noutro livro: só vale com contexto de Judite."""
    rx = CTX_JDT + (('|' + extra) if extra else '')
    return lambda ctx: list(caps) if R(rx, ctx) else []


REGRAS_JDT = [
    (NM_JUDITE, _judite),
    (NM_OLOF, _olof),
    (NM_AQUIOR, _aquior),
    (NM_BAGOAS, _bagoas),
    (NM_BETULIA, _betulia),
    (NM_OZIAS, _ozias),
    (NM_ARFAXAD, _arfaxad),
    # «Deus não é como um homem para ser ameaçado» (Jdt 8,16; quase igual a Nm 23,19: só com contexto de Judite)
    (r'ουχ ωσ ανθρωποσ ο θεοσ απειληθηναι|ουδε ωσ υιοσ ανθρωπου διαιτηθηναι', lambda ctx: [8] if not R(r'βαλααμ|βαλακ|αριθμ', ctx) else []),
    (r'ουχ ωσ ανθρωποσ ο θεοσ[^.]{0,60}(?:απειληθηναι|διαιτηθηναι|διαρτηθηναι)', _com([8])),
    # «não achareis o fundo do coração do homem» (8,14); «demos graças ao Senhor, que nos prova como aos nossos pais» (8,25-27)
    (r'βαθοσ καρδιασ ανθρωπου[^.]{0,20}ουχ? ευρησ|ευχαριστησωμεν κυριω τω θεω ημων οσ πειραζει|πειραζει ημασ καθα και τουσ πατερασ|εισ νουθετησιν μαστιγοι κυριοσ τουσ εγγιζοντασ|ουκ εξεδικησεν[^.]{0,20}αλλ.{0,6}εισ νουθετησιν|μη ενεχυραζετε τασ βουλασ κυριου|υμεισ[^.]{0,10}μη ενεχυραζετε|ημερασ τησ χηρευσεωσ αυτησ', lambda ctx: [8]),
    # a oração de Judite (9,11): «Deus dos humildes, auxílio dos pequenos, amparo dos fracos, protetor dos desamparados, salvador dos desesperados»
    (r'ου γαρ εν πληθει το κρατοσ σου|ουδε η δυναστεια σου εν ισχυουσιν|ταπεινων ει θεοσ|ελαττονων ει βοηθοσ|αντιλη[μ]?πτωρ ασθενουντων|απεγνωσμενων σκεπαστησ|απηλπισμενων σωτηρ|θραυσον αυτων τ[ηο]ν? [α-ω]+ εν χειρι θηλειασ|εν χειρι θηλειασ', lambda ctx: [9] if not R(r'σισαρα|ιαηλ|δεββωρα', ctx) or R(CTX_JDT, ctx) else []),
    # «Senhor que esmaga as guerras» (9,7; 16,2; também Ex 15,3 LXX: só com contexto de Judite)
    (r'κυριοσ συντριβων πολεμουσ|θεοσ συντριβων πολεμουσ', _com([9, 16])),
    # o banho no acampamento (12,7) e «bendita és tu, filha» (13,18); «tu és a glória de Jerusalém» (15,9)
    (r'εβαπτιζετο εν τη παρεμβολη|εβαπτιζετο[^.]{0,30}επι τησ πηγησ του υδατοσ', lambda ctx: [12]),
    (r'ευλογητη συ θυγατερ[^.]{0,30}(?:τω θεω τω υψιστω|παρα πασασ τασ γυναικασ)|παρα πασασ τασ γυναικασ τασ επι τησ γησ', lambda ctx: [13]),
    (r'συ υψωμα ιερουσαλημ|συ γαυριαμα μεγα του ισραηλ|συ καυχημα μεγα του γενουσ ημων|υψωμα ιερουσαλημ', lambda ctx: [15]),
    # o cântico (16): a sandália e a beleza, «sirva-te toda a tua criatura», o fogo e os vermes, «quem teme o Senhor é grande para sempre»
    (r'σανδαλιον αυτησ ηρπασεν οφθαλμον|το καλλοσ αυτησ ηχμαλωτισεν ψυχην|διηλθεν ο ακινακησ τον τραχηλον|σοι δουλευσατω πασα η κτισισ|απεστειλασ το πνευμα σου και ωκοδομησ|ειπασ και εγενηθησαν απεστειλασ|πυρ και σκωληκασ? εισ σαρκασ αυτων|κλαυσονται εν αισθησει εωσ αιωνοσ|ο δε φοβουμενοσ τον κυριον μεγασ δια παντοσ|πετραι δ.{0,4}απο προσωπου σου ωσ κηροσ τακησονται|ουαι εθνεσιν επανιστανομενοισ τω γενει μου|εξηλθεν ασσουρ εξ ορεων απο βορρα|υμνησω τω θεω μου υμνον καινον', lambda ctx: [16]),
    # as mulheres fortes: Judite com Ester, Débora, Jael, Susana (1 Clem 55; listas dos Padres), sem o nome ao lado
    (r'(?:εσθηρ|δεββωρα|ιαηλ|σωσαννα)[^.]{0,80}ιουδ(?:ει|ι|η)[θτ]|ιουδ(?:ει|ι|η)[θτ][^.]{0,80}(?:εσθηρ|δεββωρα|ιαηλ|σωσαννα)', lambda ctx: _cap(ctx) or [13]),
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
    """[(a, b, cap, n)] regiões de citação da LXX de Judite: >= minimo quatro-gramas distintos (de <= 3 capítulos) num intervalo de 40 palavras, mesmo capítulo."""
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
    regras = regras or REGRAS_JDT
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
NOTA_PADRAO = ('Passagens de máquina: a janela em volta de cada ocorrência (entre «[…]» quando o corte é no meio da frase), achada por nome (Ἰουδίθ, Ὀλοφέρνης, Ἀχιώρ, Βαγώας, Βαιτυλούα, Ὀζίας, Ἀρφαξάδ), por frase típica (ταπεινῶν εἶ θεός; οὐχ ὡς ἄνθρωπος ὁ θεὸς ἀπειληθῆναι; σοὶ δουλευσάτω πᾶσα ἡ κτίσις σου; πῦρ καὶ σκώληκας) ou por citação da LXX de Judite. '
               'Nenhum Padre grego comentou Judite seguidamente: são citações e alusões. Texto da «Ψηφιακή Πατρολογία» (Univ. do Egeu) da PG, domínio público; as marcas numéricas («5.118», «29.395») são páginas/colunas da edição; hifens e espaços no meio de palavras são da digitação. '
               'O capítulo é atribuído pelo conteúdo e pode estar errado; parte do que se acha tem paralelos noutros livros (Jdt 8,16 ≈ Nm 23,19; «Senhor que esmaga as guerras», Jdt 9,7; 16,2 = Ex 15,3 LXX; «pela mão de uma mulher», Jdt 9,10; 13,15; 16,5 ≈ Jz 4,9; ver _pistas-gregos-paralelos.md). Numeração: a nossa tradução segue o grego, com os versículos da Nova Vulgata.')
MAXB = 30


def varrer(fontes, grupo, prefixo, AUT, VOL, nota=None, ed_extra='', url_extra=''):
    """fontes: [(texto, autor_chave, titulo, url)]. Grava <prefixo>-<autor>-passagens.md em cada capítulo (as pistas ficam por conta do script). Devolve (arquivos, caps, tem{cap:set(autor)})."""
    ARQ, A_HITS = {}, []
    for t, aut, tit, url in fontes:
        por = extrair(t, REGRAS_JDT)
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
        campos = {'Autor': AUT[aut], 'Obra': '; '.join(titulos), 'Passagem': f'Jdt {cap} (passagens que citam ou recordam o livro; capítulo atribuído por palavra-chave ou citação da LXX, a conferir; numeração da nossa tradução = Nova Vulgata)',
                  'Edição': f'PG {VOL[aut]} (marcas «NN.xxx» no texto = coluna)' + ed_extra, 'Fonte': ' | '.join(urls) + url_extra,
                  'Cobre': f'só {len(corpo)} trecho(s) em que as obras citam ou recordam este capítulo{extra} (janelas em volta da palavra-chave ou da citação da LXX; não é comentário contínuo)',
                  'Oriental': 'sim', 'Língua': 'grc'}
        C.gravar(cap, f'{prefixo}-{slug(aut)}-passagens', f'{AUT[aut].split(" (")[0]}: passagens sobre Judite', campos, '\n\n'.join(corpo), nota or NOTA_PADRAO)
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


# ---------------------------------------------------------------- roteiro comum dos scripts jdt-gregos-<autor>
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
