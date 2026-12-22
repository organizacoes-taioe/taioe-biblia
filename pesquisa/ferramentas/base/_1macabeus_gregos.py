"""Auxiliar dos scripts 1mc-gregos-* e 1mc-ori-* (I Macabeus 1–16; adaptado de _judite_gregos.py): obter()/texto_pdf() baixam os PDFs da PG (khazarzar, pelo Wayback; reaproveita os .txt já extraídos nas outras pastas de cache);
extrair() varre por nome, frase típica e citação da LXX de I Macabeus (REGRAS_1MC). Não há comentário grego corrido a I Macabeus: tudo é PASSAGEM. O capítulo atribuído é por palavra-chave (aproximado; conferir). Ocorrências de «Macabeus» que são dos sete irmãos (2 Mc 6-7) e homônimos são descartadas (contadas em DESC e anotadas como pista)."""
import os, sys, re, json, unicodedata, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1macabeus_comum as C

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


# Textos sem acento, minúsculos, ς -> σ (ver sa()). Cada regra: (padrão, função(contexto) -> capítulos de I Macabeus na nossa tradução).
# Nomes: Ματταθίας (há outro nas genealogias de Lc 3), Μακκαβαῖος/Μακκαβαῖοι (quase sempre os sete irmãos e Eleazar de 2 Mc 6-7: descartado),
# Ἀντίοχος ὁ Ἐπιφανής, Ἰωνάθαν/Σίμων/Δημήτριος/Λυσίας/Τρύφων/Νικάνωρ (homônimos: só com contexto macabaico), Βακχίδης, Ἄλκιμος,
# Ἐλεάζαρ do elefante (6,43-46), βδέλυγμα ἐρημώσεως (1,54), ἐγκαίνια (4,36-59), Μωδεΐν (2,1), Ἀσιδαῖοι (2,42; 7,13).
DESC = {}  # título da obra -> n.º de ocorrências descartadas por serem de 2 Mc ou de homônimos
TITULO = ['']


def descartar(motivo):
    k = (TITULO[0], motivo)
    DESC[k] = DESC.get(k, 0) + 1
    return []


NM_MAT = SEP + r'ματ[τθ]αθι(?:ασ|ου|αν|α|αι)(?![α-ω])'
NM_MAC = SEP + r'μακ+αβ[α-ω]*'
NM_ASM = SEP + r'ασαμωνα[α-ω]*|' + SEP + r'ασμωνα[α-ω]*'
NM_ANT = SEP + r'αντιοχ(?:οσ|ου|ον|ω)(?![α-ω])[^.]{0,60}επιφαν|επιφαν(?:ησ|ουσ|η)(?![α-ω])[^.]{0,40}αντιοχ|αντιοχ(?:οσ|ου|ον|ω)(?![α-ω])[^.]{0,30}(?:ο|τω) εκλ(?:ηθεισ|ηθεντ)'
NM_JON = SEP + r'ιωναθ(?:αν|ασ|ου)(?![α-ω])'
NM_SIM = SEP + r'σιμων(?:οσ|ι|α|ασ|ου)?(?![α-ω])'
NM_NIC = SEP + r'νικανορ[α-ω]*'
NM_BAK = SEP + r'βακχιδ[α-ω]*'
NM_ALK = SEP + r'αλκιμ(?:οσ|ου|ον|ω)(?![α-ω])'
NM_LYS = SEP + r'λυσια(?:σ|ν|ου|ι)(?![α-ω])'
NM_TRY = SEP + r'τρυφων(?:οσ|ι|α|ασ|ου)?(?![α-ω])'
NM_DEM = SEP + r'δημητρι(?:οσ|ου|ον|ω)(?![α-ω])'
NM_ELE = SEP + r'ελεαζαρ(?![α-ω])[^.]{0,200}ελεφ|ελεφαντ[α-ω]*[^.]{0,200}ελεαζαρ'
NM_BDE = r'βδελυγμα[α-ω]* (?:τησ )?ερημωσεωσ|βδελυγμα τησ ερημωσεωσ'
NM_ENK = SEP + r'εγκαινι[α-ω]*'
NM_MOD = SEP + r'μωδ(?:ει|αι|ι|εε)[ιν]?[α-ω]*'
NM_ASI = SEP + r'α[σ]+ιδαι[α-ω]*'
CTX_MAC = r'μακ+αβ|ματ[τθ]αθι|μωδ(?:ει|αι)ν|ασαμωνα|ασμωνα|βακχιδ|αλκιμοσ|νικανορ|αντιοχ.{0,40}επιφαν|επιφαν.{0,40}αντιοχ|ιουδασ.{0,40}(?:μακ+αβ|ματ[τθ]αθ|στρατηγ.{0,40}ισραηλ)|ιωναθ.{0,40}(?:μακ+αβ|ιουδα.{0,10}αδελφ|αλεξανδρ|δημητρι)|εγκαιν.{0,120}(?:μακ+αβ|αντιοχ|επιφαν)'
CTX_MAC2 = r'επτα.{0,30}(?:αδελφ|παιδ|μαρτυρ|μητρ)|(?:αδελφ|παιδ).{0,30}επτα|ελεαζαρ.{0,60}(?:γερων|γραμματ|χοιρει|μαρτυρ|συκ)|μητηρ.{0,60}(?:μακ|παιδ|επτα)|σαλαμων[ηι]|τυμπαν|μαρτυρ|αθλ|θρησκευσ|εν τη εβραιδι'
CTX_MAC1 = r'μωδ(?:ει|αι)ν|ασαμωνα|ασμωνα|βδελυγμα.{0,10}ερημωσ|βακχιδ|νικανορ|ματ[τθ]αθ|ιουδασ.{0,40}μακ|μακ+αβ.{0,40}ιουδασ|ιωναθ.{0,60}αλεξανδρ'
P = SEP
S = r'(?<![α-ω])'


def _cap(ctx):
    """Capítulos de I Macabeus sugeridos pelo contexto (palavras da LXX e dos Padres; só termos que quase não ocorrem noutros livros)."""
    r = []
    if R(r'αλεξανδρ.{0,40}φιλιππ.{0,60}(?:μακεδον|διαδοχ)|επιφαν.{0,80}(?:ιεροσολυ|ιερουσαλ)|βδελυγμα.{0,10}ερημωσ|γυμνασι.{0,80}(?:ιεροσολυ|ιουδαι)|ακροπολ.{0,80}(?:ιεροσολυ|ιουδαι)|ιεροσολυμ.{0,80}ακροπολ|περιτομ.{0,60}(?:απεκτειν|εκωλυσ).{0,40}αντιοχ', ctx): r.append(1)
    if R(S+r'ματ[τθ]αθι|μωδ(?:ει|αι)ν|ασιδαι|ιωαριβ|πασ ο ζηλων τω νομω|φινεεσ.{0,200}(?:ματ[τθ]αθ|μακ+αβ)|(?:ματ[τθ]αθ|μακ+αβ).{0,200}φινεεσ|σαββατ.{0,100}(?:μαχ|πολεμ|αποθαν).{0,100}(?:ματ[τθ]αθ|μακ+αβ|ασμων)|αποθανωμεν.{0,30}απλοτητ', ctx): r.append(2)
    if R(r'(?:μακ+αβ|ιουδασ ο καλουμενοσ).{0,80}(?:απολλωνι|σηρων|γοργι|λυσια|βαιθωρων|εμμαους|μασσηφα)|(?:απολλωνι|σηρων|γοργι|λυσια|βαιθωρων|εμμαους).{0,80}(?:μακ+αβ|ιουδασ ο καλουμενοσ)|ουκ εν πληθει στρατοπεδου|ου[κχ] εν πληθει.{0,30}νικη', ctx): r.append(3)
    if R(r'εγκαινι.{0,120}(?:μακ+αβ|αντιοχ|επιφαν|θυσιαστηρι)|θυσιαστηρι.{0,100}(?:ακαθαρ|βεβηλ).{0,100}(?:μακ+αβ|ιουδα|αντιοχ)|(?:μακ+αβ|ιουδασ).{0,100}(?:καθαρισ|ανεκαινισ).{0,60}(?:ναον|αγια|θυσιαστηρι)|ιουδασ.{0,60}ανεκαινισ|εορτη.{0,10}των φωτων', ctx): r.append(4)
    if R(r'(?:μακ+αβ|ιουδασ ο καλουμενοσ).{0,120}(?:ιδουμαι|γαλααδ|αμμωνιτ|τιμοθε|γαλιλαι)|τιμοθε.{0,80}(?:αμμων|ιουδασ|μακ+αβ)|ιωσηφ υιοσ ζαχαριου|αζαριασ.{0,60}ιωσηφ', ctx): r.append(5)
    if R(r'ελεφαντ.{0,200}(?:αντιοχ|ευπατ|μακ+αβ|ιουδασ ο καλουμενοσ|βαιθσουρ|πυργ)|(?:αντιοχ|ευπατ|μακ+αβ|ιουδασ ο καλουμενοσ|βαιθσουρ).{0,200}ελεφαντ|αιματι σταφυλησ και μορων|εν ελυμαιδι|αντιοχοσ ο ευπατωρ|αντιοχ.{0,40}ευπατωρ|ετελευτησεν ο αντιοχοσ|(?:αντιοχ.{0,100})θανατοσ.{0,30}(?:βασιλ|αντιοχ)', ctx): r.append(6)
    if R(S+r'αλκιμοσ|νικανορ|ασιδαι.{0,100}(?:ιουδα|ιωναθ|αλκιμ)|δημητριοσ ο σελευκου|τρισκαιδεκα.{0,20}αδαρ.{0,100}νικανορ|ημερα νικανορ', ctx): r.append(7)
    if R(r'(?:μακ+αβ|ιουδασ ο καλουμενοσ|ιουδασ).{0,100}(?:ρωμαι|ρωμαιων|φιλια).{0,100}(?:συμμαχ|φιλια|διαθηκ)|ρωμαι.{0,100}(?:ιουδασ|μακ+αβ).{0,40}(?:φιλια|συμμαχ|διαθηκ)|φιλια και συμμαχια.{0,100}(?:ρωμαι|ιουδα)', ctx): r.append(8)
    if R(S+r'βακχιδ|βαιθβασι|μακ+αβ.{0,80}(?:επεσεν|ετελευτησ|απεθανεν|αναιρεθ)|ιωναθαν.{0,50}αδελφ.{0,60}ιουδα|ποσ επεσεν.{0,20}δυνατοσ.{0,100}(?:ιουδασ|μακ+αβ)|αποθανωμεν εν ανδρεια', ctx): r.append(9)
    if R(S+r'αλεξανδρ.{0,40}(?:επιφαν.{0,40}(?:ιωναθ|δημητρι)|βαλασ)|βαλασ.{0,60}(?:αλεξανδρ|ιωναθ)|ιωναθαν.{0,80}(?:πορφυρ|πορπη|στολη|χρυσην)|ιωναθαν.{0,60}αρχιερ.{0,60}(?:αλεξανδρ|δημητρι)|πορπη χρυση', ctx): r.append(10)
    if R(r'τρυφων.{0,100}(?:ιωναθ|αντιοχ.{0,30}(?:παιδ|υιο)|δημητρι)|δημητρι.{0,40}νεωτερ|ιωναθαν.{0,60}(?:δημητρι.{0,40}(?:συμμαχ|δωρ)|ακκαρων)|ακκαρων', ctx): r.append(11)
    if R(S+r'σπαρτιατ|λακεδαιμον.{0,100}(?:ιουδαι|ιωναθ|αδελφ)|ιωναθαν.{0,100}(?:ρωμαι|σπαρτι|λακεδαιμ)|ονιασ.{0,40}(?:αρχιερ|επιστολ)|αρειοσ.{0,60}(?:σπαρτ|λακεδ)|τρυφων.{0,100}ιωναθαν.{0,100}(?:πτολεμαισ|βαιθσαν)|πτολεμαισ.{0,60}ιωναθ', ctx): r.append(12)
    if R(r'επτα πυραμιδ|πυραμιδ.{0,100}(?:μωδ|σιμων)|μνημει.{0,60}μωδ|σιμων.{0,100}(?:ακρα|γαζαρα)|γαζαρα.{0,80}σιμων|ιωαννησ ο υιοσ σιμων|σιμων.{0,60}ατελεια', ctx): r.append(13)
    if R(r'αναστηναι προφητην πιστον|καθεσθ.{0,30}υπο την αμπελον.{0,100}σιμων|σιμων.{0,100}(?:εθναρχ|αρχιερ.{0,40}στρατηγ)|χαλκ.{0,5}πινακ.{0,100}σιμων|εθναρχ', ctx): r.append(14)
    if R(r'αντιοχ.{0,40}σιδητ|κενδεβαι|αθηνοβιου|σιδητησ|αντιοχοσ.{0,60}σιμων.{0,60}επιστολ|επιστολ.{0,60}ρωμαι.{0,60}σιμων|λουκιοσ.{0,40}ρωμαι|υπατοσ.{0,40}λουκι', ctx): r.append(15)
    if R(S+r'ιωαννησ ο υπεροσ|ιωαννησ.{0,60}υρκαν|υρκανοσ|πτολεμαι.{0,40}αβουβ|αβουβου|ιεριχω.{0,80}(?:πτολεμαι|αβουβ|σιμων)|βιβλ.{0,30}ημερ.{0,30}αρχιερωσ|κενδεβ', ctx): r.append(16)
    return r


def _geral(ctx):
    """Sem capítulo claro: o livro como um todo (cânon, uso nas Igrejas) vai ao 1."""
    return [1]


def _mat(ctx):
    if R(r'λουκ|γενεαλογ|ιωσηφ.{0,40}ματ[τθ]αθ|ματ[τθ]αθι.{0,40}(?:ιωσηφ|μαατ|αμωσ|ναουμ|σεμειν)|ιωδα|ιωαναν', ctx) and not R(CTX_MAC, ctx):
        return descartar('Ματταθίας de genealogia')
    r = [c for c in _cap(ctx) if c in (2, 1, 3)] or [2]
    return r


def _mac(ctx):
    if R(CTX_MAC2, ctx) and not R(CTX_MAC1, ctx):
        return descartar('«Macabeus» dos sete irmãos e de Eleazar (2 Mc 6-7)')
    r = _cap(ctx)
    return r or _geral(ctx)


def _asm(ctx):
    r = [c for c in _cap(ctx) if c in (2, 14, 16)] or [2]
    return r


def _ant(ctx):
    return _cap(ctx) or [1]


def _com(caps=None, pos=CTX_MAC, motivo='homônimo, sem contexto macabaico'):
    def f(ctx):
        if not R(pos, ctx):
            return descartar(motivo)
        r = _cap(ctx)
        if caps:
            r = [c for c in r if c in caps] or [caps[0]]
        return r or [1]
    return f


def _filt(caps, pos, motivo):
    def f(ctx):
        if not R(pos, ctx):
            return descartar(motivo)
        return [c for c in _cap(ctx) if c in caps] or [caps[0]]
    return f


_jon = _filt((9, 10, 11, 12, 13), CTX_MAC + r'|βακχιδ|τρυφων.{0,100}ιωναθ|ιωναθ.{0,100}τρυφων|ιωναθ.{0,100}(?:ασμων|ιουδασ ο καλουμ)', 'Jônatas sem contexto macabaico (Saul/Davi ou outro)')
_sim = _filt((13, 14, 15, 16, 12), CTX_MAC + r'|ασμων|τρυφων.{0,100}σιμων|σιμων.{0,100}τρυφων|σιμων.{0,80}(?:εθναρχ|αδελφ.{0,30}ιουδ.{0,20}μακ)|κενδεβ|γαζαρα.{0,60}σιμων|σιμων.{0,60}ιωναθ.{0,30}αδελφ', 'Simão sem contexto macabaico')
_nic = _filt((7, 3), r'(?:ιουδασ|μακ+αβ|αλκιμ|βακχιδ|δημητρι|γοργι|χαφαρσαλαμα|αδασα|βαιθωρων)', 'Nicanor sem contexto macabaico (ou diácono de At 6)')
_lys = _filt((3, 4, 6, 7, 11), CTX_MAC + r'|λυσιασ.{0,100}(?:αντιοχ.{0,40}(?:επιφαν|ευπατ)|ιουδα|γοργι|νικανορ|ευπατ)|(?:αντιοχ.{0,40}ευπατ|γοργι|νικανορ).{0,100}λυσιασ', 'Lísias sem contexto macabaico (orador ou Cláudio Lísias)')
_try = _filt((11, 12, 13, 15), r'τρυφων.{0,100}(?:ιωναθ|σιμων|αντιοχ.{0,40}(?:παιδ|υιο)|δημητρι|ακκαρων|μακ+αβ)|(?:ιωναθ|αντιοχ.{0,40}παιδ|δημητρι|μακ+αβ).{0,100}τρυφων', 'Trifão/τρυφῶν sem contexto macabaico (verbo «viver em luxo» ou o Diálogo de Justino)')
_dem = _filt((7, 10, 11, 13, 14), CTX_MAC + r'|δημητρι.{0,100}(?:ιωναθ|αλκιμ|βακχιδ|τρυφων|σελευκου|ασμων)|(?:ιωναθ|αλκιμ|βακχιδ|τρυφων|ασμων).{0,100}δημητρι', 'Demétrio sem contexto macabaico (outro Demétrio)')


def _ele(ctx):
    return [6]


def _bde(ctx):
    if R(r'μακ+αβ|αντιοχ|επιφαν|ματ[τθ]αθ|ιουδασ ο καλουμ', ctx):
        return [1]
    return descartar('«abominação da desolação» de Dn/Mt, sem Antíoco')


def _enk(ctx):
    if R(r'μακ+αβ|αντιοχ.{0,200}εγκαιν|εγκαιν.{0,200}αντιοχ|επιφαν|ιουδασ ο καλουμ|ματ[τθ]αθ|ανεκαινισ.{0,60}θυσιαστ|ιουδασ.{0,100}καθαρισ.{0,60}(?:ναον|θυσιαστ)', ctx):
        return [4]
    return descartar('«Encênias» sem Macabeus (Jo 10,22 ou outras encênias)')


def _mod(ctx):
    return [c for c in _cap(ctx) if c in (2, 13)] or [2]


def _asi(ctx):
    r = [c for c in _cap(ctx) if c in (2, 7)] or [2]
    return r


REGRAS_1MC = [
    (NM_MAT, _mat),
    (NM_MAC, _mac),
    (NM_ASM, _asm),
    (NM_ANT, _ant),
    (NM_JON, _jon),
    (NM_SIM, _sim),
    (NM_NIC, _nic),
    (NM_BAK, _com([9, 7])),
    (NM_ALK, _com([7, 9])),
    (NM_LYS, _lys),
    (NM_TRY, _try),
    (NM_DEM, _dem),
    (NM_ELE, _ele),
    (NM_BDE, _bde),
    (NM_ENK, _enk),
    (NM_MOD, _mod),
    (NM_ASI, _asi),
    # frases da LXX de I Macabeus que ficaram na tradição: «Judas, chamado Macabeu» (2,4; 3,1), «não na multidão do exército está a vitória» (3,19),
    # «levantar um profeta fiel» (4,46; 14,41), «a lâmpada do povo» etc.
    (r'ιουδασ ο καλουμενοσ μακ+αβ|ιουδασ ο επικαλουμενοσ μακ+αβ', lambda ctx: [2, 3] if not R(CTX_MAC2, ctx) else descartar('Judas Macabeu em contexto de 2 Mc')),
    (r'ουκ εν πληθει στρατοπεδου η νικη του πολεμου|ουκ εν πληθει.{0,30}η νικη|εξ ουρανου η ισχυσ', lambda ctx: [3] if R(CTX_MAC, ctx) else descartar('frase de 1 Mc 3,19 sem contexto')),
    (r'εωσ του αναστηναι προφητην πιστον|(?:εωσ )?αναστηναι προφητην πιστον', lambda ctx: [14] if R(r'σιμων|ιωναθ|αρχιερ|ηγουμεν|εθναρχ|μακ+αβ|ασμων', ctx) else [4, 14]),
    (r'ουκ ην προφητησ|ουκ εγενετο προφητησ|(?:εωσ|απο) του επιφανηναι προφητην|επαυσατο προφητησ', lambda ctx: [9] if R(r'μακ+αβ|ιουδα|ιωναθ|θλιψισ.{0,30}μεγαλη', ctx) else descartar('profecia que cessou, sem contexto macabaico')),
    (r'ιουδασ.{0,80}(?:ρωμαι|ρωμαιων)|ρωμαι.{0,80}ιουδασ.{0,40}μακ+αβ', lambda ctx: [8] if R(CTX_MAC, ctx) else descartar('Judas e os romanos, sem contexto')),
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
    """[(a, b, cap, n)] regiões de citação da LXX de I Macabeus: >= minimo quatro-gramas distintos (de <= 3 capítulos) num intervalo de 40 palavras, mesmo capítulo."""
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
    regras = regras or REGRAS_1MC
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
NOTA_PADRAO = ('Passagens de máquina: a janela em volta de cada ocorrência (entre «[…]» quando o corte é no meio da frase), achada por nome (Ματταθίας, Μακκαβαῖος, Ἀντίοχος ὁ Ἐπιφανής, Ἰωνάθαν, Σίμων, Νικάνωρ, Βακχίδης, Ἄλκιμος, Λυσίας, Τρύφων, Δημήτριος, Μωδεΐν, Ἀσιδαῖοι), por frase típica (βδέλυγμα ἐρημώσεως, ἐγκαίνια, o elefante de Eleazar, ἀναστῆναι προφήτην πιστόν) ou por citação da LXX de I Macabeus. '
               'Nenhum Padre grego comentou I Macabeus seguidamente: são citações e alusões. Texto da «Ψηφιακή Πατρολογία» (Univ. do Egeu) da PG, domínio público; as marcas numéricas («5.118», «29.395») são páginas/colunas da edição; hifens e espaços no meio de palavras são da digitação. '
               'O capítulo é aproximado, atribuído pelo conteúdo, e pode estar errado; o que resume o livro inteiro foi posto no cap. 1. Cuidado: quase tudo o que os Padres dizem dos «Macabeus» é sobre os sete irmãos e Eleazar de 2 Mc 6-7 (descartado quando o contexto é claro; o que sobra pode ainda ser de 2 Mc); Antíoco, Demétrio, Simão, Jônatas, Judas e Nicanor têm muitos homônimos (e Nicanor aparece também em 2 Mc 14-15). Numeração: a nossa tradução segue o grego, com os versículos da Nova Vulgata.')
MAXB = 30


def varrer(fontes, grupo, prefixo, AUT, VOL, nota=None, ed_extra='', url_extra=''):
    """fontes: [(texto, autor_chave, titulo, url)]. Grava <prefixo>-<autor>-passagens.md em cada capítulo (as pistas ficam por conta do script). Devolve (arquivos, caps, tem{cap:set(autor)})."""
    ARQ, A_HITS = {}, []
    for t, aut, tit, url in fontes:
        TITULO[0] = tit
        por = extrair(t, REGRAS_1MC)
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
        campos = {'Autor': AUT[aut], 'Obra': '; '.join(titulos), 'Passagem': f'1 Mc {cap} (passagens que citam ou recordam o livro; capítulo atribuído por palavra-chave ou citação da LXX, a conferir; numeração da nossa tradução = Nova Vulgata)',
                  'Edição': f'PG {VOL[aut]} (marcas «NN.xxx» no texto = coluna)' + ed_extra, 'Fonte': ' | '.join(urls) + url_extra,
                  'Cobre': f'aproximado: só {len(corpo)} trecho(s) em que as obras citam ou recordam este capítulo{extra} (janelas em volta da palavra-chave ou da citação da LXX; não é comentário contínuo)',
                  'Oriental': 'sim', 'Língua': 'grc'}
        C.gravar(cap, f'{prefixo}-{slug(aut)}-passagens', f'{AUT[aut].split(" (")[0]}: passagens sobre I Macabeus', campos, '\n\n'.join(corpo), nota or NOTA_PADRAO)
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


# ---------------------------------------------------------------- roteiro comum dos scripts 1mc-gregos-<autor>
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
            url = C.khazarzar_url(pasta, arq) + ' (fora do ar em 12/2026; cópia do Wayback Machine: http://web.archive.org/web/2024/' + KH + up.quote(pasta) + '/' + up.quote(arq) + ')'
            fontes.append((C.ler(ach), aut, tit, url))
        else:
            novas.append((arq, tit))
    fontes += baixar_lista(pasta, novas, aut, pref, falhas)
    return fontes
