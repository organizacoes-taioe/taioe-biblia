"""Auxiliar dos scripts 2mc-gregos-* e 2mc-ori-* (II Macabeus 1–15; adaptado de _1macabeus_gregos.py): obter()/texto_pdf() baixam os PDFs da PG (khazarzar, ou pelo Wayback; reaproveita os .txt já extraídos nas outras pastas de cache);
extrair() varre por nome, frase típica e citação da LXX de II Macabeus (REGRAS_2MC). Ao contrário de I Macabeus há obras inteiras sobre o livro (Or. 15 de Gregório de Nazianzo, De Maccabaeis e De Eleazaro de Crisóstomo): essas vão por obra_inteira(). O capítulo atribuído é por palavra-chave (aproximado; conferir). O que parece ser de I Macabeus (Judas, Matatias, Antíoco V, Nicanor de 1 Mc) é descartado e contado como pista (DESC)."""
import os, sys, re, json, unicodedata, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_comum as C

WB_PASTAS = ['2024id_', '2023id_', '2022id_', '2021id_']
KH = 'http://khazarzar.skeptik.net/pgm/PG_Migne/'


def obter(pasta, arquivo, nome):
    """Baixa o PDF da PG pelo Wayback (tenta várias capturas; recusa a captura truncada em exatamente 1 MiB). Devolve o caminho ou None."""
    p = C.caminho(nome)
    if os.path.exists(p + '.txt'):
        return p
    ult = None
    for ts in [None] + WB_PASTAS:
        url = (f'http://web.archive.org/web/{ts}/' if ts else '') + KH + up.quote(pasta) + '/' + up.quote(arquivo)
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

# Textos sem acento, minúsculos, ς -> σ (ver sa()). Cada regra: (padrão, função(contexto) -> capítulos de II Macabeus na nossa tradução).
# Nomes: Μακκαβαῖοι (quase sempre os sete irmãos e a mãe, 2 Mc 7, com Eleazar, 2 Mc 6), Ἐλεάζαρ (só com contexto de 2 Mc 6), Σαλαμωνή/Σμουνή (a mãe, na tradição),
# Ἡλιόδωρος (3), Ἰάσων/Μενέλαος/Ὀνίας (3-4; 15), Ῥαζίς (14), Νικάνωρ (8; 14-15), Γοργίας/Τιμόθεος/Λυσίας/Ἀντίοχος (homônimos e 1 Mc: só com contexto),
# frases típicas (ἐξ οὐκ ὄντων 7,28; ὑπὲρ νεκρῶν εὔχεσθαι 12,43-45; Ὀνίας e Ἱερεμίας 15,12-16; Ἱερεμίας esconde a tenda e a arca 2,4-8; Ναφθαρ 1,36).
DESC = {}  # (título da obra, motivo) -> n.º de ocorrências descartadas (pistas)
TITULO = ['']


def descartar(motivo):
    k = (TITULO[0], motivo)
    DESC[k] = DESC.get(k, 0) + 1
    return []


S = r'(?<![α-ω])'
SEP = S
NM_MAC = S + r'μακ+αβ[α-ω]*'
NM_ELE = S + r'ελεαζαρ(?![α-ω])'
NM_SAL = S + r'σαλαμων[ηι]|' + S + r'σμουν[ηι](?![α-ω])|' + S + r'σαμων[ηι](?![α-ω])|' + S + r'σομων[ηι](?![α-ω])'
NM_HEL = S + r'ηλιοδωρ[α-ω]*'
NM_RAZ = S + r'ραζι(?:σ|ν|ου|ω|ασ)(?![α-ω])'
NM_ONI = S + r'ονια(?:σ|ν|ου|ι)(?![α-ω])'
NM_JAS = S + r'ιασων(?:ι|ασ|οσ|α|ου)?(?![α-ω])'
NM_MEN = S + r'μενελα(?:οσ|ου|ον|ω|ο)(?![α-ω])'
NM_NIC = S + r'νικανορ[α-ω]*'
NM_GOR = S + r'γοργια(?:σ|ν|ου|ι)(?![α-ω])'
NM_TIM = S + r'τιμοθε(?:οσ|ου|ον|ω)(?![α-ω])'
NM_LYS = S + r'λυσια(?:σ|ν|ου|ι)(?![α-ω])'
NM_ANT = S + r'αντιοχ(?:οσ|ου|ον|ω)(?![α-ω])[^.]{0,60}επιφαν|επιφαν(?:ησ|ουσ|η)(?![α-ω])[^.]{0,40}αντιοχ|αντιοχ(?:οσ|ου|ον|ω)(?![α-ω])[^.]{0,30}(?:ο|τω) εκλ(?:ηθεισ|ηθεντ)'
NM_JUD = S + r'ιουδασ ο (?:καλουμενοσ|επικαλουμενοσ) μακ+αβ[α-ω]*|' + S + r'ασαμωνα[α-ω]*|' + S + r'ασμωνα[α-ω]*|' + S + r'ματ[τθ]αθι(?:ασ|ου|αν|α|αι)(?![α-ω])'
NM_NEF = S + r'ναφθαρ|' + S + r'νεφθαρ|' + S + r'νεφθαι'
NM_NEH = S + r'νεεμι(?:ασ|ου|αν|α)(?![α-ω])'

CTX_7 = r'επτα.{0,60}(?:αδελφ|παιδ|νεανισκ|μαρτυρ|αθλητ|μακ+αβ).{0,250}(?:μητ[ηρ]|τυμπαν|αντιοχ|μαστιγ|τηγαν|λεβητ|γλωσσ|μαρτυρ)|(?:μητηρ|μητρ).{0,150}(?:επτα.{0,40}(?:παιδ|υιο|αδελφ|μαρτυρ)|μακ+αβ)|σαλαμων[ηι]|σμουν[ηι]|τυμπαν|εν τη εβραιδι|μακ+αβ.{0,150}(?:μητ[ηρ]|αδελφ|παιδ|μαρτυρ|αθλ|βασανι|τηγαν|εκτεμ)|(?:μητ[ηρ]|αδελφ|παιδ|μαρτυρ|αθλ|βασανι|τηγαν).{0,150}μακ+αβ'
CTX_6 = r'ελεαζαρ.{0,250}(?:γραμματ|χοιρει|μαρτυρ|συκ|ευγενω|βασανι|μακ+αβ|ο γερων|γεροντ)|(?:γερων|γραμματ|χοιρει|μαρτυρ|βασανι|μακ+αβ).{0,250}ελεαζαρ|χοιρει.{0,100}(?:κρε|σαρκ|γευσ)|ελεαζαρ ο γερων|ο γερων ελεαζαρ'
CTX_JUD = r'ιουδασ ο (?:καλουμ|επικαλ)|ματ[τθ]αθ|ασμωνα|ασαμωνα|μωδειν|μωδεϊν|ιουδασ.{0,60}(?:νικανορ|γοργι|τιμοθε|λυσι|στρατηγ)|(?:νικανορ|γοργι|τιμοθε|λυσι).{0,60}ιουδασ|ιουδα.{0,40}μακ+αβ|μακ+αβ.{0,40}ιουδα(?:σ|ν|ου)(?![α-ω])'
AARAO = r'ααρων|ελεαζαρ ο ιερευσ|ιερευσ ελεαζαρ|μωυσ|μωσησ|μωσην|ιησου|ιησουσ|μαδιαν|βαλααμ|χιλιαρχ|φινεε|ναυη|μαθθαν|γενεαλογ|ιωσηφ.{0,20}ελεαζαρ|ελεαζαρ.{0,20}ιωσηφ|ελεφαντ|λαζαρ'
CTX_NICK = r'(?:ιουδασ|μακ+αβ|αλκιμ|γοργι|δημητρι|ραζι|ιεροσολυμ|ιουδαι|τιμοθε|ναον|ιερον|γλωσσ|χειρ|κεφαλ)'


def R(rx, ctx):
    return re.search(rx, ctx) is not None


def _cap2(ctx):
    """Capítulos de II Macabeus sugeridos pelo contexto (palavras e frases que quase só ocorrem nele)."""
    r = []
    if R(S + r'ναφθαρ|νεφθαρ|νεφθαι|νεεμι.{0,200}(?:πυρ|φρεαρ|ιερεισ.{0,60}θυσιαστ)|πυρ.{0,150}φρεαρ.{0,100}(?:ιερεισ|νεεμι)|υδωρ παχυ.{0,60}(?:ναφθ|πυρ|θυσιαστ)|σκηνοπηγιασ.{0,60}ημερασ.{0,60}χασελευ|χασελευ', ctx): r.append(1)
    if R(r'ιερεμι.{0,300}(?:κιβωτ|σκηνη|θυμιαματ).{0,300}(?:σπηλαι|ορει|νεβω)|(?:κιβωτ|σκηνη).{0,300}ιερεμι.{0,200}(?:σπηλαι|ορει|νεβω)|ιερεμιασ.{0,100}εκρυψεν|εωσ ου συναγαγη ο θεοσ επισυναγωγην|βιβλιοθηκ.{0,150}νεεμι|νεεμιασ.{0,200}βιβλιοθηκ|ιασων(?:οσ)? του κυρηναιου|ιασων ο κυρηναιοσ|επιτομ.{0,60}ιασων', ctx): r.append(2)
    if R(S + r'ηλιοδωρ|παρακαταθηκ.{0,150}(?:χηρ|ορφαν).{0,250}(?:ονια|ηλιοδ|σελευκ)|χηρων και ορφανων.{0,150}ονια|(?<![α-ω])ονιασ.{0,300}(?:ηλιοδ|σιμων ο|σελευκ)|σιμων.{0,60}προστατησ του ιερου', ctx): r.append(3)
    if R(r'(?<![α-ω])ιασων.{0,200}(?:αρχιερ|γυμνασι|εφηβει|πεταση|(?<![α-ω])ονιασ|μενελα)|μενελα(?:οσ|ου|ον|ω).{0,200}(?:αρχιερ|ιασων|(?<![α-ω])ονιασ|ιουδαι|ιεροσολ)|(?:γυμνασι|πεταση).{0,200}(?:ιασων|ιεροσολυμ|ιερευσ)|(?<![α-ω])ονιασ.{0,200}(?:δαφν|ανδρονικ|αναιρεθ|ασυλ)|ανδρονικ.{0,200}ονια|λυσιμαχ.{0,100}(?:μενελα|ιερο)', ctx): r.append(4)
    if R(r'ου δια τον τοπον το εθνοσ|ουκ εδιωξεν ο κυριοσ το εθνοσ δια τον τοπον|ιππεισ.{0,100}διαθεοντ|ιππεισ.{0,100}χρυσοφορ|εν τω αερι.{0,100}ιππεισ|(?:ιασων|αντιοχ).{0,200}ιεροσολυμ.{0,200}(?:εισελθ|σκυλ|αρπαζ|ιερον).{0,150}(?:ταλαντ|χιλια|οκτακοσι|εκατον)|απολλωνι.{0,100}(?:μυσαρχ|αρχοντα)', ctx): r.append(5)
    if R(r'ολυμπι.{0,100}ναον|ναον.{0,100}ολυμπι|διοσ ολυμπι|κισσον.{0,60}διονυσ|διονυσι.{0,100}κισσ|σαββατ.{0,100}(?:κατεκαυ|επνιγ|εκαυθη)|σπηλαι.{0,100}σαββατ.{0,100}(?:κατεκαυ|επνιγ)|υποδειγμα γενναιοτητοσ|ανδρειωσ μεταλλαξαι|ανδρειωσ μεταλλαξαντεσ|ευγενωσ μεταλλαξαι|παιδεια του κυριου.{0,100}ουκ ειναι εισ ολεθρον|εισ παιδειαν ημων.{0,100}ουκ εισ ολεθρον', ctx): r.append(6)
    if R(r'εισ αιωνιον αναβιωσιν|μη νομισησ αθωοσ εσεσθαι θεομαχειν|θεομαχειν επιχειρησασ|ο του κοσμου βασιλευσ.{0,100}αναβιωσ|αναβιωσ.{0,50}ζωησ αιωνιου|αιρετον μεταλλασσοντασ υπο ανθρωπων|υπο ανθρωπων.{0,40}προσδοκαν.{0,40}ελπιδασ|ουκ οιδ οπωσ εισ την εμην κοιλιαν|ουκ οιδα οπωσ εφανητε|ουρανον και την γην.{0,100}εξ ουκ οντων|εξ ουκ οντων εποιησεν αυτα ο θεοσ|ο θεοσ αυτα εποιησεν.{0,20}εξ ουκ οντων|ο του παντοκρατοροσ οργη|οργην του παντοκρατοροσ.{0,60}(?:παντοσ|εθνουσ)|ειμι υιοσ.{0,80}ου πειθομαι τω προσταγματι|ου πειθομαι τω προσταγματι του βασιλεωσ', ctx): r.append(7)
    if R(r'νικανορ.{0,300}(?:γοργι|τιμοθε|εμποροι|ωνη|αιχμαλωτ.{0,60}(?:πωλ|μανγκ)|δισχιλι.{0,40}ταλαντ|δυο χιλιαδασ ταλαντ|τετρακισχιλι.{0,20}ταλαντ)|(?:γοργι|δισχιλι.{0,40}ταλαντ).{0,300}νικανορ|ιουδασ.{0,200}προσευχη.{0,100}διαθηκη|υπερ των πατριων νομων.{0,100}ιουδ', ctx): r.append(8)
    if R(r'(?<![α-ω])αντιοχ(?:οσ|ου|ον|ω)(?![α-ω]).{0,300}(?:σκωληκ|δυσωδ|σηπεδ|σηπομεν|ευωδ.{0,50}στρατ|περσεπολ|εκβατανα|εντερ.{0,60}αλγ)|σκωληκ.{0,300}(?:αντιοχ(?:οσ|ου|ον|ω)(?![α-ω]).{0,40}επιφαν|επιφαν.{0,40}αντιοχ|μακ+αβ)|εκ των του ασεβουσ σωματοσ σκωληκ|ο ανωτερω των ανθρωπων ειναι δοκων', ctx): r.append(9)
    if R(r'σκηνοπηγι.{0,100}(?:ναον|καθαρισ|ιουδασ|μακ+αβ)|(?:ναον|καθαρισ).{0,100}σκηνοπηγι|θυρσουσ.{0,100}(?:φοινικ|κλαδ|ιουδα)|κλαδουσ ωραιουσ|γαζαρα.{0,100}(?:τιμοθε|ιουδασ|μακ+αβ)|τιμοθε.{0,200}(?:γαζαρα|χαρακα(?![α-ω])|ιουδασ|μακ+αβ)|πεντε.{0,20}ιππεισ|πεντε ανδρεσ.{0,60}(?:λαμπρ|ουρανου)', ctx): r.append(10)
    if R(r'ιππευσ.{0,60}(?:λευκη|λευκην).{0,60}εσθ|εσθητι λευκη.{0,100}οπλα χρυσα|προηγουμενοσ.{0,100}ιππευσ|λυσιασ.{0,300}βαιθσουρ|επιστολ.{0,100}(?:κυιντοσ|μεμμιοσ|μανλιοσ|τιτοσ μανιοσ)|ξανθικου.{0,60}(?:επιστολ|μην)', ctx): r.append(11)
    if R(r'ιοππ.{0,100}ιουδαι.{0,100}(?:καταποντ|εμβιβ|πλοι)|ιαμνει|καρνιον|χαρακα(?![α-ω]).{0,100}ιουδαι|σκυθοπολ.{0,200}ιουδα.{0,100}ευμενω|ευμενω.{0,100}σκυθοπολ|(?:υπερ|περι) (?:των )?νεκρων.{0,80}(?:ευχ|προσευχ|θυσι|προσφορ|εξιλασ|εξιλαστ)|εξιλασμον.{0,30}περι των νεκρων|αγια και ευσεβησ η επινοια|δισχιλιασ δραχμασ|ιερα.{0,60}(?:δραχμ.{0,30}αργυρι)|εισ ιεροσολυμα.{0,60}θυσιαν περι αμαρτιασ|θυσιαν περι αμαρτιασ.{0,100}(?:νεκρ|πεσοντ)', ctx): r.append(12)
    if R(r'μενελα(?:οσ|ου|ον|ω).{0,250}(?:τεφρ|σποδ|πυργ|απολλυτ)|(?:τεφρ|σποδ).{0,250}μενελα|μωδειν.{0,100}(?:νυκτ|ευψυχ|νικη|αρχηγ)|υπερ νομου.{0,40}ιερου.{0,40}πολεωσ.{0,40}πατριδοσ|υπερ νομου.{0,40}ιερου.{0,40}πολιτειασ|τριημερον.{0,60}(?:ευχ|προσευχ|νηστ)|βεροια.{0,60}(?:μενελα|τεφρ)|ροδοκοσ', ctx): r.append(13)
    if R(S + r'ραζι(?:σ|ν|ου|ω)(?![α-ω]).{0,300}(?:ξιφ|τειχ|εαυτον|εντερ|σπλαγχν|ανδρειω|πατηρ των ιουδαιων|φιλοσοφ|ευγενω|αναιρ)|(?:ξιφ|τειχ|εαυτον|εντερ|σπλαγχν|ανδρειω|πατηρ των ιουδαιων|ευγενω).{0,300}ραζι(?:σ|ν|ου|ω)(?![α-ω])|αλκιμοσ.{0,150}(?:δημητρι.{0,100}νικανορ|νικανορ.{0,100}δημητρι)|νικανορ.{0,200}(?:παγιδ|ιουδασ.{0,100}(?:συνεβιω|συνεστιω|γαμ|τεκνοποι|φιλι))|ο πατηρ των ιουδαιων', ctx): r.append(14)
    if R(r'(?<![α-ω])ονιασ.{0,300}ιερεμι|ιερεμι.{0,300}ονιασ|ο πολλα προσευχομενοσ περι του λαου|φιλαδελφοσ ουτοσ ο πολλα|χρυσην ρομφαιαν|ρομφαια.{0,10}χρυση.{0,100}ιερεμι|ιερεμι.{0,100}ρομφαια.{0,10}χρυση|νικανορ.{0,300}(?:κεφαλ.{0,100}(?:κρεμ|αποτ|εκτεμ|ιεροσολ)|γλωσσ.{0,100}(?:εκτεμ|κοπ|ορνε|πτηνο)|χειρ.{0,100}(?:εκτεμ|κοπ|αποτ|κρεμ))|ημερα νικανορ|ημερασ νικανορ|εστιν ο ζων κυριοσ.{0,60}δυναστησ.{0,100}(?:εβδομαδ|σαββατ)|ενυπνιον.{0,100}(?:αξιοπιστ|ευπρεπ|ευφραινειν)|μαρδοχαι.{0,40}ημερα', ctx): r.append(15)
    return r


def _lat(ctx):
    return _cap2(ctx)


def _mac(ctx):
    if R(CTX_JUD, ctx) and not R(CTX_7 + '|' + CTX_6, ctx):
        return descartar('«Macabeu» de Judas Macabeu e Matatias (1 Mc, ou 2 Mc 8-15)')
    r = []
    if R(CTX_6, ctx):
        r.append(6)
    if R(CTX_7, ctx) or not r:
        r.append(7)
    return r


def _sal(ctx):
    return [7]


def _ele(ctx):
    if R(AARAO, ctx) and not R(r'χοιρει|γραμματευσ.{0,100}ελεαζαρ|ελεαζαρ.{0,100}γραμματευσ|μακ+αβ|επτα (?:παιδ|αδελφ|μαρτυρ)|συκα|ο γερων ελεαζαρ|ελεαζαρ ο γερων|τυμπαν', ctx):
        return descartar('Eleazar de outro contexto (filho de Aarão, genealogia, o elefante de 1 Mc 6, Lázaro)')
    if R(CTX_6, ctx) or R(CTX_7, ctx):
        r = []
        if R(CTX_6, ctx):
            r.append(6)
        if R(CTX_7, ctx):
            r.append(7)
        return r or [6]
    return descartar('Eleazar sem contexto de 2 Mc 6 (homônimo)')


def _hel(ctx):
    if R(r'ονια|σελευκ|ιεροσολυμ|ταμει|παρακαταθηκ|ναον|χρηματ.{0,200}ιερ|ιερ.{0,200}χρηματ|μακ+αβ', ctx):
        return [3]
    return descartar('Heliodoro sem contexto de 2 Mc 3 (outro Heliodoro, p. ex. bispo)')


def _raz(ctx):
    if R(r'ξιφ|τειχ|εαυτον|εντερ|σπλαγχν|ανδρειω|πατηρ των ιουδαιων|φιλοσοφ|ευγενω|νικανορ|ιουδαι|αναιρ|μακ+αβ', ctx):
        return [14]
    return descartar('Ῥαζίς/Ῥαζίν sem contexto (rei Rason de Is 7-8 ou homônimo)')


def _oni(ctx):
    r = _cap2(ctx)
    if r:
        return [c for c in r if c in (3, 4, 15)] or r
    if R(r'αρχιερ|ιερευσ|ιουδαι|ιεροσολυμ|σελευκ|ηλιοδ|μενελα|ιασων', ctx):
        return [3]
    return descartar('Ὀνίας sem contexto (outro Onias, p. ex. o de Josefo)')


def _jas(ctx):
    r = [c for c in _cap2(ctx) if c in (2, 4, 5)]
    if r:
        return r
    if R(r'αρχιερ|ιεροσολυμ|γυμνασι|μενελα|(?<![α-ω])ονιασ|αντιοχ|ιουδαι.{0,60}(?:ελλην|εθνη)', ctx):
        return [4]
    return descartar('Ἰάσων sem contexto (Jasão dos Argonautas, Jasão de At 17, Rm 16)')


def _men(ctx):
    r = [c for c in _cap2(ctx) if c in (4, 13)]
    if r:
        return r
    if R(r'αρχιερ|ιεροσολυμ|ιασων|(?<![α-ω])ονιασ|ιουδαι|αντιοχ|ιερευσ.{0,40}ιουδ', ctx):
        return [4]
    return descartar('Μενέλαος sem contexto (o de Homero e a tragédia)')


def _nic(ctx):
    r = [c for c in _cap2(ctx) if c in (8, 14, 15)]
    if r:
        return r
    if R(CTX_NICK, ctx):
        return descartar('Nicanor em contexto macabaico sem sinal que distinga 1 Mc 3 e 7 de 2 Mc 8, 14 e 15 (pista)')
    return descartar('Nicanor sem contexto macabaico (o diácono de At 6 ou homônimo)')


def _gor(ctx):
    r = [c for c in _cap2(ctx) if c in (8, 10, 12)]
    if r:
        return r
    if R(CTX_JUD, ctx) or R(r'ιδουμαι|ιουδαι.{0,100}γοργι|γοργι.{0,100}ιουδαι', ctx):
        return descartar('Górgias em contexto macabaico sem sinal de 2 Mc (1 Mc 3-5 ou 2 Mc 8, 10, 12; pista)')
    return descartar('Górgias sem contexto macabaico (o sofista)')


def _tim(ctx):
    r = [c for c in _cap2(ctx) if c in (8, 10, 12)]
    if r:
        return r
    if R(CTX_JUD + r'|γαζαρ|χαρακ|αμμων', ctx):
        return descartar('Timóteo em contexto macabaico sem sinal de 2 Mc (1 Mc 5 ou 2 Mc 8, 10, 12; pista)')
    return descartar('Timóteo sem contexto macabaico (o de Paulo)')


def _lys(ctx):
    if R(r'κλαυδι|χιλιαρχ|φηλικ|παυλ|ρητορ|δικαστ|λογοσ', ctx) and not R(r'μακ+αβ|ιουδασ ο|βαιθσουρ|γοργι|νικανορ', ctx):
        return descartar('Lísias sem contexto macabaico (o orador ou Cláudio Lísias)')
    r = [c for c in _cap2(ctx) if c in (10, 11, 13)]
    if r:
        return r
    if R(CTX_JUD + r'|αντιοχ.{0,60}ευπατ|ευπατ.{0,60}αντιοχ|βαιθσουρ|γοργι|νικανορ', ctx):
        return descartar('Lísias em contexto macabaico sem sinal de 2 Mc (1 Mc 3-4, 6, 11 ou 2 Mc 10-13; pista)')
    return descartar('Lísias sem contexto macabaico (o orador ou Cláudio Lísias)')


def _ant(ctx):
    r = _cap2(ctx)
    if r:
        return r[:3]
    if R(CTX_7, ctx):
        return [7]
    return descartar('Antíoco Epifânio sem sinal de 2 Mc (1 Mc 1, Dn 8 e 11 ou 2 Mc 4-9; pista)')


def _jud(ctx):
    if R(CTX_7 + '|' + CTX_6, ctx):
        return _mac(ctx)
    return descartar('«Macabeu» de Judas Macabeu e Matatias (1 Mc, ou 2 Mc 8-15)')


def _nef(ctx):
    return [1]


def _neh(ctx):
    r = [c for c in _cap2(ctx) if c in (1, 2)]
    if r:
        return r
    return descartar('Neemias sem sinal de 2 Mc 1-2 (livro de Neemias)')


def _fr(*caps, pos=None, motivo='frase de 2 Mc sem o contexto'):
    def f(ctx):
        if pos and not R(pos, ctx):
            return descartar(motivo)
        return list(caps)
    return f


# 7,28 «ἐξ οὐκ ὄντων ἐποίησεν αὐτὰ ὁ θεός»: expressão muito comum nos Padres (Hermas, Rm 4,17...): só com sinal de 2 Mc 7
EXNIHILO = r'εξ ουκ οντων.{0,30}εποιησεν.{0,15}(?:αυτα|ο θεοσ)'
CTX_EXN = r'μακ+αβ|μητ[ηρ]|μητρ|επτα|γενναι|παιδιον|τεκνον|ουρανον και την γην|ανεβλεψ|αναβλεψ|μαρτυρ|βασιλευσ|αντιοχ|ιδουσ|το πυρ|γραφ|ειρηται|φησιν|ελεγεν|λεγει|ο ποιητησ|δευτερ.{0,10}των μακκαβ|εν τοισ μακκαβ'
# oração pelos mortos (12,43-45)
_PM_N = r'(?:νεκρων|κεκοιμημεν[α-ω]*|τελευτησαντων|αποθανοντων|ετελευτησαν|κοιμηθεντων|απελθοντων|αναπαυσαμενων|προκεκοιμημενων|προαπελθοντων|προαποθανοντων|εξελθοντων|τεθνεωτων|τεθνηκοτων|μεταστα[α-ω]*)'
_PM_V = r'(?:ευχ|προσευχ|θυσι|προσφορ|προσφερ|εξιλασ|εξιλαστ|λειτουργ|μνημοσυν|μνημην|μνημονευ|ελεημοσυν|τριακοστ|εννατ|τεσσαρακοστ)'
PMORT = r'(?:υπερ|περι) (?:των )?(?:[α-ω]+ ){0,3}' + _PM_N + r'.{0,100}' + _PM_V + '|' + _PM_V + r'[α-ω]*.{0,80}(?:υπερ|περι) (?:των )?(?:[α-ω]+ ){0,3}' + _PM_N
CTX_PM = r'μακ+αβ|ιουδασ|διαταξ|δραχμ|δισχιλι|αμαρτι.{0,60}λυθ|λυθηναι.{0,60}αμαρτι|ανασταση|ενθυμ|ευσεβησ η επινοια|αγια και ευσεβ|μισθον.{0,30}ευσεβ|πεσοντ'
EXTRA = [
    (EXNIHILO, lambda ctx: [7] if R(CTX_EXN, ctx) else descartar('«ἐξ οὐκ ὄντων ἐποίησεν» (criação do nada) sem sinal de que cita 2 Mc 7,28 (pista)')),
    (PMORT, lambda ctx: [12]),
    (S + r'κιβωτ[α-ω]*.{0,150}ιερεμι|ιερεμι.{0,150}κιβωτ[α-ω]*', lambda ctx: [2] if R(r'σπηλαι|ορει|νεβω|εκρυψ|κρυπτ|αγνοητ|θυμιαμα', ctx) else descartar('Jeremias e a arca sem sinal de 2 Mc 2,4-8 (pista)')),
    (r'ιερεμι.{0,200}(?:κρυπτ|εκρυψεν|απεκρυψεν).{0,100}(?:σκηνη|κιβωτ|θυμιαμα|θυσιαστ)|(?:σκηνη|κιβωτ|θυμιαμα|θυσιαστ).{0,100}(?:εκρυψεν|απεκρυψεν|κρυπτ).{0,100}ιερεμι', lambda ctx: [2]),
    (S + r'ιερεμι.{0,100}προσευχ.{0,100}(?:υπερ|περι).{0,40}(?:λαου|πολεωσ|ιερ)|(?<![α-ω])ονιασ.{0,60}προσευχ.{0,100}(?:υπερ|περι).{0,40}(?:λαου|πολεωσ|ιερ)', lambda ctx: [15] if R(r'(?<![α-ω])ονιασ|φιλαδελφ|μετα την τελευτην|μετα θανατον|μετα το αποθανειν|ιουδασ ο μακ|χρυση ρομφαια', ctx) else descartar('Jeremias que reza pelo povo sem sinal de 2 Mc 15,12-16 (pista)')),
    (S + r'ο ζων κυριοσ|' + S + r'ζων (?:εστιν )?ο κυριοσ', lambda ctx: [15] if R(r'νικανορ.{0,200}(?:δυναστ|σαββατ)|δυναστησ.{0,100}(?:εβδομαδ|σαββατ).{0,100}νικανορ', ctx) else []),
    (S + r'ουκ οιδ[α-ω]* οπωσ εισ την εμην κοιλιαν|' + S + r'τον του κοσμου βασιλεα|' + S + r'ο του κοσμου βασιλευσ ημασ αποθανοντασ|' + S + r'τον υπερ των αυτου νομων αποθανοντασ', lambda ctx: [7]),
    (r'τον ουρανον και την γην ιδων.{0,200}γνωναι οτι|αναβλεψον εισ τον ουρανον και την γην.{0,200}γνωθι', lambda ctx: [7]),
    (r'(?<![α-ω])ονιασ.{0,200}(?:ηλιοδ|παρακαταθηκ|χηρ)|ηλιοδωρ', lambda ctx: [3]),
]
REGRAS_2MC = [
    (NM_MAC, _mac),
    (NM_SAL, _sal),
    (NM_ELE, _ele),
    (NM_HEL, _hel),
    (NM_RAZ, _raz),
    (NM_ONI, _oni),
    (NM_JAS, _jas),
    (NM_MEN, _men),
    (NM_NIC, _nic),
    (NM_GOR, _gor),
    (NM_TIM, _tim),
    (NM_LYS, _lys),
    (NM_ANT, _ant),
    (NM_JUD, _jud),
    (NM_NEF, _nef),
    (NM_NEH, _neh),
] + EXTRA
# Cada capítulo também por suas frases típicas (função _cap2): rodada à parte, sobre a mesma varredura
FRASES_CAP = [(r'(?:%s)' % '|'.join([
    r'ιερεμι.{0,300}(?:κιβωτ|σκηνη|θυμιαματ).{0,300}(?:σπηλαι|ορει|νεβω)', r'εωσ ου συναγαγη ο θεοσ επισυναγωγην', r'ου δια τον τοπον το εθνοσ', r'ουκ εδιωξεν ο κυριοσ το εθνοσ δια τον τοπον',
    r'υποδειγμα γενναιοτητοσ', r'ανδρειωσ μεταλλαξ[α-ω]+', r'ευγενωσ μεταλλαξαι', r'εισ αιωνιον αναβιωσιν', r'αιρετον μεταλλασσοντασ υπο ανθρωπων', r'ουκ οιδ οπωσ εισ την εμην κοιλιαν',
    r'ιππευσ.{0,60}λευκη.{0,60}εσθ', r'αγια και ευσεβησ η επινοια', r'υπερ νομου.{0,40}ιερου.{0,40}πολεωσ.{0,40}πατριδοσ', r'ο πατηρ των ιουδαιων', r'ο πολλα προσευχομενοσ περι του λαου', r'φιλαδελφοσ ουτοσ ο πολλα',
    r'ναφθαρ', r'νεφθαρ', r'χασελευ', r'σκηνοπηγι.{0,100}(?:ναον|καθαρισ)', r'θυρσουσ.{0,100}φοινικ', r'(?<![α-ω])αντιοχ(?:οσ|ου|ον|ω)(?![α-ω]).{0,300}σκωληκ', r'θεομαχειν επιχειρ', r'ολυμπι.{0,100}ναον']),
    lambda ctx: _cap2(ctx) or descartar('frase de 2 Mc sem capítulo'))]
REGRAS_2MC += FRASES_CAP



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


def lxx_regioes(t, minimo=5):
    """[(a, b, cap, n)] regiões de citação da LXX de II Macabeus: >= minimo quatro-gramas distintos (de <= 3 capítulos) num intervalo de 40 palavras, mesmo capítulo."""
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
    regras = regras or REGRAS_2MC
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
NOTA_PADRAO = ('Passagens de máquina: a janela em volta de cada ocorrência (entre «[…]» quando o corte é no meio da frase), achada por nome (Μακκαβαῖοι, Ἐλεάζαρ, Σαλαμωνή, Ἡλιόδωρος, Ἰάσων, Μενέλαος, Ὀνίας, Ῥαζίς, Νικάνωρ, Ναφθαρ), por frase típica (ἐξ οὐκ ὄντων 7,28; ὑπὲρ νεκρῶν εὔχεσθαι 12,43-45; Ὀνίας e Ἱερεμίας 15,12-16; Ἱερεμίας esconde a tenda e a arca 2,4-8; ἀναβίωσις αἰώνιος 7,9; ἀνδρείως μεταλλάξαι 6,28) ou por citação da LXX de II Macabeus. '
               'Nenhum Padre grego comentou II Macabeus seguidamente: são citações, alusões (e, no cap. 12, passagens sobre a oração e a oferenda pelos mortos, que NÃO citam 2 Mc 12 necessariamente: são o tema) e homilias sobre os sete irmãos e Eleazar (essas, quando inteiras, vão em arquivos «obra inteira»). Texto da «Ψηφιακή Πατρολογία» (Univ. do Egeu) da PG, domínio público; as marcas numéricas («5.118», «29.395») são páginas/colunas da edição; hifens e espaços no meio de palavras são da digitação. '
               'O capítulo é aproximado, atribuído pelo conteúdo, e pode estar errado. Cuidado: Judas Macabeu, Matatias, Antíoco, Nicanor, Górgias, Timóteo e Lísias aparecem também em I Macabeus; o que não tem sinal claro de 2 Mc foi descartado e contado nas pistas do cap. 1 (reconferir na PG). «Os Macabeus» dos Padres são quase sempre 2 Mc 6-7. Numeração: a nossa tradução segue o grego, com os versículos da Nova Vulgata.')
MAXB = 30


def varrer(fontes, grupo, prefixo, AUT, VOL, nota=None, ed_extra='', url_extra=''):
    """fontes: [(texto, autor_chave, titulo, url)]. Grava <prefixo>-<autor>-passagens.md em cada capítulo (as pistas ficam por conta do script). Devolve (arquivos, caps, tem{cap:set(autor)})."""
    ARQ, A_HITS = {}, []
    for t, aut, tit, url in fontes:
        TITULO[0] = tit
        por = extrair(t, REGRAS_2MC)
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
        campos = {'Autor': AUT[aut], 'Obra': '; '.join(titulos), 'Passagem': f'2 Mc {cap} (passagens que citam ou recordam o livro; capítulo atribuído por palavra-chave ou citação da LXX, a conferir; numeração da nossa tradução = Nova Vulgata)',
                  'Edição': f'PG {VOL[aut]} (marcas «NN.xxx» no texto = coluna)' + ed_extra, 'Fonte': ' | '.join(urls) + url_extra,
                  'Cobre': f'aproximado: só {len(corpo)} trecho(s) em que as obras citam ou recordam este capítulo{extra} (janelas em volta da palavra-chave ou da citação da LXX; não é comentário contínuo)',
                  'Oriental': 'sim', 'Língua': 'grc'}
        C.gravar(cap, f'{prefixo}-{slug(aut)}-passagens', f'{AUT[aut].split(" (")[0]}: passagens sobre II Macabeus', campos, '\n\n'.join(corpo), nota or NOTA_PADRAO)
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
        url = C.khazarzar_url(pasta, arq) + ' (se o site estiver fora do ar: cópia do Wayback Machine: http://web.archive.org/web/2024/' + KH + up.quote(pasta) + '/' + up.quote(arq) + ')'
        fontes.append((t, aut, tit, url))
    return fontes


# ---------------------------------------------------------------- roteiro comum dos scripts 2mc-gregos-<autor>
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
    desc = {}
    for (tt, mot), n in DESC.items():
        desc.setdefault(mot, []).append(f'{tt} ({n})')
    for mot, l in sorted(desc.items()):
        C.pista(1, GR, f'Ocorrências descartadas ({mot}): ' + '; '.join(l) + '. Nada foi gravado; reconferir na PG se precisar.')
        print('  descartadas:', mot, sum(DESC[k] for k in DESC if k[1] == mot))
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
            url = C.khazarzar_url(pasta, arq) + ' (se o site estiver fora do ar: cópia do Wayback Machine: http://web.archive.org/web/2024/' + KH + up.quote(pasta) + '/' + up.quote(arq) + ')'
            fontes.append((C.ler(ach), aut, tit, url))
        else:
            novas.append((arq, tit))
    fontes += baixar_lista(pasta, novas, aut, pref, falhas)
    return fontes


# ---------------------------------------------------------------- obras inteiras sobre o livro (homilias sobre os sete irmãos e Eleazar)
KW_67 = {6: ['ελεαζαρ', 'γεροντ', 'γερων', 'γραμματ', 'χοιρει', 'συκ', 'πρεσβυτ', 'χοιρ'],
         7: ['επτα', 'μητερ', 'μητρ', 'παιδ', 'αδελφ', 'νεανισκ', 'τυμπαν', 'τηγαν', 'λεβητ', 'γλωσσ', 'κεφαλ', 'αρπαγ', 'σαλαμων', 'μακκαβ']}


def partir_67(t, tam=1200):
    """[(texto, cap)]: o texto de uma homilia, em partes de ~tam caracteres, cada uma no cap. 6 (Eleazar) ou 7 (os sete irmãos e a mãe)."""
    linhas = [l for l in FOOT.sub('', t).split('\n')]
    partes, atual = [], ''
    for l in linhas:
        atual += l + '\n'
        if len(atual) >= tam and re.search(r'[.·;]\s*$', l):
            partes.append(atual)
            atual = ''
    if atual.strip():
        partes.append(atual)
    out, ant = [], 7
    for p in partes:
        s, _ = sa(p)
        pt = {c: sum(min(s.count(k), 5) for k in ks) for c, ks in KW_67.items()}
        pt[6] = pt[6] * 2
        cap = 6 if pt[6] > pt[7] and pt[6] >= 4 else 7 if pt[7] > pt[6] or pt[7] >= 4 else ant
        out.append((p, cap))
        ant = cap
    return out


def obra_inteira(script, prefixo, autor, obra, vol, t, url, desc, nota_obra, caps_forcar=None, passagem_extra='', tipo='obra inteira', sufixo='inteira'):
    """Grava a obra inteira, repartida entre o cap. 6 (Eleazar) e o 7 (os sete irmãos e a mãe) por palavras-chave. Devolve (arquivos, caps)."""
    if caps_forcar:
        partes = [(FOOT.sub('', t), caps_forcar)]
    else:
        partes = partir_67(t)
    por = {}
    for p, cap in partes:
        por.setdefault(cap, []).append(p)
    arquivos = []
    for cap, ps in sorted(por.items()):
        corpo = ''.join(ps)
        corpo = re.sub(r'\n{2,}', '\n', corpo).strip()
        campos = {'Autor': autor, 'Obra': obra, 'Passagem': f'2 Mc {cap} ({tipo} sobre o livro, repartido por palavra-chave entre 6, Eleazar, e 7, os sete irmãos e a mãe; a repartição é aproximada){passagem_extra}',
                  'Edição': f'PG {vol} (marcas «NN.xxx» no texto = coluna)', 'Fonte': url,
                  'Cobre': f'{tipo} (TRECHO CONTÍNUO, sem cortes): {len(ps)} parte(s) de ~1200 caracteres atribuídas a este capítulo, de {len(partes)} no total; não é recorte por versículo',
                  'Oriental': 'sim', 'Língua': 'grc'}
        C.gravar(cap, f'{prefixo}-{sufixo}', f'{obra.split(" (")[0]}: {tipo} (parte do cap. {cap})', campos, corpo, nota_obra)
        arquivos.append(f'{cap:03d}/base/{prefixo}-{sufixo}.md')
    registrar(script, desc, sorted(por), arquivos, f'{tipo} repartido entre 6 e 7 por palavra-chave (aproximado)')
    return arquivos, sorted(por)
