"""Auxiliar dos scripts 2cr-gregos-* e 2cr-ori-* (II Crônicas): garantir() liga os arquivos já baixados para Samuel e Reis; extrair() varre por palavra-chave e citação da LXX de 2 Paralipômenos (REGRAS_2CR)."""
import os, sys, re, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2cronicas_comum as C


def garantir(url, nome, minimo=200):
    """Como C.baixar, mas deixa um link em cache/2cronicas (e do .txt extraído) para pdf_texto achar o arquivo."""
    p = C.baixar(url, nome, minimo=minimo)
    dest = C.caminho(nome)
    for suf in ('', '.txt'):
        src, dst = p + suf, dest + suf
        if os.path.exists(src) and not os.path.lexists(dst) and os.path.abspath(src) != os.path.abspath(dst):
            os.symlink(os.path.realpath(src), dst)
    return dest


SEP = r'(?<![α-ω])'
FOOT = re.compile(r'^(Ερευνητικό έργο|Εργαστήριο|Χρηματοδότηση|Χρηµατοδότηση|Πανεπιστήµιο|Πανεπιστήμιο|Επιτρέπεται|Εργαστήριο ∆ιαχείρισης).*$', re.M)

# Regras (palavra-chave sem acento -> função de contexto que devolve capítulos NV = LXX). Só episódios de 2 Cr que os Padres citam.
# Muito de 2 Cr é paralelo de 1 Rs 3-22 e 2 Rs 8-25 (e Is 36-39): o trecho achado pode ser de lá; ver _pistas-gregos-paralelos.md.
def R(rx, ctx):
    return re.search(rx, ctx) is not None


def _ezequias(ctx):
    r = []
    if R(r'πασχα|φασεχ|φασε(?![α-ω])', ctx): r.append(30)
    if R(r'θυρας του οικου|ηνοιξ|ανοιξ|ηγνισ|εκαθαρισ|καθαρισμ|αγιασμ|λευιτ', ctx) and R(r'ναο|οικο', ctx): r.append(29)
    if R(r'δεκατ|απαρχ', ctx): r.append(31)
    if R(r'σενναχηρ|σεναχηρ|ασσυρι|ραψακ|ραβσακ|αγγελος.{0,60}(?:απεκτειν|επαταξ|εξελθ)|ηρρωστησ|νοσησ|πεντεκαιδεκα ετη|ηλιου|επηρθη|υψωθη|επιδειξ|βαβυλων|θησαυρ|ωρολογι|αναβαθμ', ctx): r.append(32)
    return r


def _josias(ctx):
    r = []
    if R(r'βιβλ[ιο]ον? (?:του )?νομου|βιβλον της διαθηκης|βιβλον ευρεθ|ελκια|ολδα|προφητις|διερρηξ|σαφαν|μεγαλος.{0,20}δι', ctx): r.append(34)
    if R(r'νεχαω|νεχω|μαγεδδ|μεγιδδ|θρην|ιερεμι|πασχα|φασεχ', ctx): r.append(35)
    return r


def _zacarias(ctx):
    return [24] if R(r'ιωδαε|ιωιαδα|ιωαδα|υιον ιωδαε|ιωας|ελιθοβολ|λιθοβολ|κατελιθασ|μεταξυ του ναου', ctx) and R(r'ναο|θυσιαστηρ|λιθ|ιωδαε|ιωας', ctx) else []


def _ozias(ctx):
    return [26] if R(r'λεπρ|θυμιαμ|θυμιασ|ιερατευ|θυμιατηρ|οζιου.{0,40}λεπρ|μετωπ', ctx) and not R(r'ησαι|ησα[ιί]ας.{0,40}ειδον', ctx[:0]) else []


def _manasses(ctx):
    return [33] if R(r'αιχμαλω|βαβυλων|πεδαις|πεδη|μετενο|μετανο|εξομολογ|προσευχ|επεστρεψ|ηυξατο|ταπεινωθ|δεδεμ|εδεηθ|μολιβ|κλιβαν|ανοιγ|θυσιαστη|ειδωλ|ψευδοπροφ|εφαρμακ|τον υιον.{0,20}δι|εποιησε.{0,40}πονηρ', ctx) else []


def _ioas(ctx):
    r = []
    if R(r'ιωδαε|ιωιαδα|ιωαδα', ctx): r += [22, 23, 24]
    return r


def _asa(ctx):
    r = []
    if R(r'ποδαγρ|ιατρ|ποδων αυτου|ηρρωστησ|νοσ.{0,40}ποδ|ετι ασα', ctx) and R(r'ασα', ctx): r.append(16)
    if R(r'ζαρε|ζαρα|χουσι|αιθιοπ|μαρησα|μαρισα', ctx): r.append(14)
    if R(r'βααση|βασα|αδερ|βενα[δ]|βαραδ|ανανι|αρα', ctx) and R(r'δαμασκ|ραμα|συρι|ανανι|οφθαλμοι κυριου', ctx): r.append(16)
    return r


def _josafat(ctx):
    r = []
    if R(r'αχααβ|ακαβ|μιχαι|ραμωθ|ψευδοπροφ|ψευδες|τετρακοσι|σεδεκι', ctx): r.append(18)
    if R(r'αμμων|μωαβ|σηιρ|ψαλτ|εξομολογ|ιασιηλ|αινου|ευλογι|ουκ οιδαμεν|οφθαλμοι ημων|ουκ υμων|ου προς υμας|ο πολεμος|ψαλμ|κοιλας|βηρακ', ctx): r.append(20)
    if R(r'διδασκ|εδιδαξ|βιβλον του νομου|περιηλθ|αρχοντας|αρχοντες', ctx): r.append(17)
    if R(r'ιηου|ασεβει βοηθ|αμαρτωλω βοηθ|κριτ|δικαστ', ctx): r.append(19)
    return r


def _abia(ctx):
    return [13] if R(r'ιεροβοαμ|μοσχ|διαθηκ αλος|αλος|ορος εφραιμ|ορους σεμεραιμ|σαλ?[ο]?μων|σαλ', ctx) and R(r'ιεροβοαμ|μοσχ|αλο|σεμερ|εφραιμ', ctx) else []


def _roboam(ctx):
    r = []
    if R(r'παιδαρι|νεοι|νεων|συμβουλ|μικρος.{0,20}δακτυλ|οσφυ|ζυγ|σκορπι|μαστιγ|συκιμ|σικιμ|ιεροβοαμ|αδωραμ|αδουραμ', ctx): r.append(10)
    if R(r'σουσακιμ|σωσακ|σεσακ|σησακ|ασπιδ|ταπεινωθ', ctx): r.append(12)
    if R(r'σαμαι|σεμει|μη αναβ|μη πολεμ|μααχα', ctx): r.append(11)
    return r


def _salomon_sab(ctx):
    r = []
    if R(r'γαβαων|γαβαον|χιλι.{0,6}ολοκαυτ|αιτησον τι δω|τι δω σοι|αιτηση|σοφιαν και συνεσιν|σοφιαν και γνωσιν', ctx): r.append(1)
    if R(r'βασιλισσα (?:νοτου|σαβα|του νοτου)|σαβα|νοτου', ctx) and R(r'σολομ|σοφι|αινιγμ|πεπειρα|ηλθ', ctx): r.append(9)
    return r


def _templo(ctx):
    r = []
    if R(r'ουχ υποισουσιν|ουκ υποισουσιν|τις γαρ ισχυσει οικοδομ', ctx): r.append(2)
    if R(r'ει αληθως οικησει|ουρανος και ο ουρανος του ουρανου ουχ|ουρανος των ουρανων ουκ|ουρανος και ο ουρανος του ουρανου ουκ|ουκ αρκεσουσιν|ουκ ικανωσουσιν|ουχ ικανωσουσιν|ουκ ηρκεσ|ουκ ικανωσ|ουρανος του ουρανου ουχ ικαν', ctx): r.append(6)
    if R(r'εισακουσον|εισακουση.{0,40}ουρανου|σου του ουρανου|προσευχη.{0,60}σολομ|προσευχης.{0,40}ναο', ctx) and R(r'σολομ|ναο|οικο', ctx): r.append(6)
    if R(r'πυρ (?:απο|εκ) του ουρανου|κατεβη πυρ|εγκαινι|εγκαινισμ|δοξα κυριου επλησεν', ctx) and R(r'σολομ|θυσι|οικο|ναο', ctx): r.append(7)
    if R(r'νεφελη επλησεν|ουκ ηδυναντο οι ιερεις στηναι|φωνη μια|ως ανθρωπος εις', ctx): r.append(5)
    if R(r'ορος μωρια|ορει μωρια|ορους μωρια|μωριαν|μωρια', ctx) and R(r'οικοδομ|ναο|ναου|ορναν|αραυν|σολομ|ισαακ', ctx): r.append(3)
    if R(r'ιαχιν|βοοζ|βααζ', ctx) and R(r'στυλ|κιον', ctx): r.append(3)
    if R(r'θαλασσα χωνευτη|θαλασσαν χωνευτην|θαλασσα χαλκη|δωδεκα βοες|δωδεκα βοων|λουτηρ', ctx) and R(r'ναο|οικο|σολομ|χαλκ', ctx): r.append(4)
    if R(r'θαδμωρ|θεδμωρ|θυγατερα φαραω|θυγατηρ φαραω|θυγατρι φαραω', ctx) and R(r'σολομ', ctx): r.append(8)
    return r


def _joram(ctx):
    r = []
    if R(r'ιωραμ|ιεζαβελ|ιεζαβελ|αθαλι|γοθολι', ctx) and R(r'αδελφ|εσφαξ|ηλι|επιστολ|γραμμα|σπλαγχν|εντερ|εξεπεσ|ναθαν|ιωραμ.{0,30}ιουδα|εδωμ|λιβνα', ctx) and R(r'επιστολ|γραμμα|αδελφους|εσφαξ|σπλαγχν|εντερ|εδωμ|λιβνα|ηλι', ctx): r.append(21)
    if R(r'οχοζι|αχαζια|αχοζι', ctx): r.append(22)
    return r


def _amasias(ctx):
    r = []
    if R(r'αμασι|αμεσσι', ctx) and R(r'εκατον ταλαν|ιδουμα|ιωας|θεους|υιων σηιρ|κοιλαδ|αλων|κεδρο|ακανθ|σηιρ|ισραηλιτ', ctx): r.append(25)
    if R(r'ακανθα.{0,80}κεδρ|κεδρον.{0,80}ακανθ|κεδρον του λιβανου.{0,60}ακανθ', ctx): r.append(25)
    return r


def _acaz(ctx):
    r = []
    if R(r'ωδηδ|ωδαδ', ctx): r.append(28)
    if R(r'αχαζ', ctx) and R(r'αιχμαλω|τηγλαθ|θεοις|δαμασκ|ωδηδ|ναον.{0,60}εκλεισ|θυρας.{0,30}ναου|εθυσε|ισραηλ.{0,60}ιουδα|εκλεισ|ιδουμα|φαλεκ|φακεε|ρασιν|ρεσσων', ctx): r.append(28)
    return r


def _ezra_ciro(ctx):
    r = []
    if R(r'κυρο[νςυ]|κυρω', ctx) and R(r'ιερεμι|εβδομηκοντα|ναον|οικοδομ|ηγειρ|περσ|ιουδα|αιχμαλω|ανεβ', ctx): r.append(36)
    if R(r'εβδομηκοντα ετ', ctx) and R(r'ερημ|σαββατ|ιερεμι|αιχμαλω|βαβυλων|πληρωθ', ctx): r.append(36)
    if R(r'ετη σαββατισμ|επλησθη η γη τα σαββατα|τα σαββατα αυτης', ctx): r.append(36)
    return r


def _mixed(ctx):
    r = []
    if R(r'εαν εκζητησητε|εαν ζητησητε|ευρεθησεται υμιν|κυριος μεθ υμων', ctx) and R(r'αζαρι|ωδηδ|ασα', ctx): r.append(15)
    if R(r'ουκ οιδαμεν τι ποιησωμεν|επι σε οι οφθαλμοι ημων|ουκ οιδαμεν', ctx) and R(r'οφθαλμοι|ποιησωμεν', ctx) and R(r'ιωσαφατ|μωαβ|αμμων|ιασιηλ|ναος|προσευχ', ctx): r.append(20)
    if R(r'ουκ εστιν υμων ο πολεμος|ουχ υμων ο πολεμος|του θεου ο πολεμος|ουχ υμιν ο πολεμος', ctx): r.append(20)
    if R(r'πνευμα ψευδες|πνευμα ψευδους|ψευδες πνευμα', ctx) and R(r'στομα|προφητ|ακαβ|αχααβ|μιχαι|κυριου', ctx): r.append(18)
    if R(r'οι οφθαλμοι κυριου επισκοπουσιν|οφθαλμοι κυριου επιβλεπ', ctx) and R(r'ανανι|ασα|γην|καρδι', ctx): r.append(16)
    if R(r'επηρθη η καρδια|υψωθη η καρδια|υψωθη αυτου η καρδια|εγκατελιπ.{0,30}πειρασαι|πειρασαι αυτον', ctx) and R(r'εζεκι|βασιλ|οζι|υψω|επηρθ', ctx): r.append(32)
    if R(r'επηρθη η καρδια|υψωθη η καρδια|υψωθη αυτου η καρδια', ctx) and R(r'οζι|θυμι|λεπρ|ιερατ', ctx): r.append(26)
    return r


REGRAS_2CR = [
    (SEP + r'(?:εζεκια[ςσ]?|εζεκιου|εζεκιαν|εζεκια)(?![α-ω])', _ezequias),
    (SEP + r'(?:ιωσια[ςσ]?|ιωσιου|ιωσιαν|ιωσια)(?![α-ω])', _josias),
    (SEP + r'(?:ζαχαρια[ςσ]?|ζαχαριου|ζαχαριαν|ζαχαρια)(?![α-ω])', _zacarias),
    (SEP + r'(?:οζια[ςσ]?|οζιου|οζιαν|οζια|οζειας)(?![α-ω])', _ozias),
    (SEP + r'(?:μανασση[ςσ]?|μανασση|μανασσην|μανασσου|μανασση)(?![α-ω])', _manasses),
    (r'προσευχη (?:του )?μανασση', lambda ctx: [33]),
    (SEP + r'(?:ιωδαε|ιωιαδα|ιωδαου|ιωαδα)(?![α-ω])', _ioas),
    (SEP + r'(?:γοθολια|γοθολιαν|αθαλια|γοθολιας|αθαλιαν)(?![α-ω])', lambda ctx: [22, 23]),
    (SEP + r'(?:ιωσαβε[εθ]|ιωσαβεε)(?![α-ω])', lambda ctx: [22] if R(r'ιωας|οχοζι|γοθολι|αθαλι|ιωδαε', ctx) else []),
    (SEP + r'(?:ασα|ασα[ςσ]?)(?![α-ω])', _asa),
    (SEP + r'(?:ποδαγρ)', lambda ctx: [16] if R(r'ασα|ιατρ|βασιλ', ctx) else []),
    (SEP + r'(?:ιωσαφατ|ιωσαφατου|ιωσαφατος|ιωσαφαθ)(?![α-ω])', _josafat),
    (SEP + r'(?:αβια[ςσ]?|αβιου|αβιαν|αβιου)(?![α-ω])', _abia),
    (SEP + r'(?:ροβοαμ|ροβοαμου|ροβοαμος|ροβοαν)', _roboam),
    (SEP + r'(?:σουσακιμ|σωσακ|σεσακ|σησακ)', lambda ctx: [12] if R(r'ροβοαμ|ιερουσαλ|ασπιδ|θησαυρ|αιγυπτ|ταπεινωθ|σαμαι', ctx) else []),
    (SEP + r'(?:γαβαων|γαβαον|γαβαων)(?![α-ω])', lambda ctx: [1] if R(r'σολομ|θυσι|σκην', ctx) else []),
    (r'αιτησον τι δω σοι|αιτησαι τι δω σοι', lambda ctx: [1] if R(r'σολομ|βασιλ|σοφι', ctx) else []),
    (SEP + r'(?:βασιλισσα νοτου|βασιλισσα του νοτου|βασιλισσα σαβα|βασιλισσα των?)(?![α-ω])', _salomon_sab),
    (r'ουχ υποισουσιν|ουκ υποισουσιν|ει αληθως οικησει|ο ουρανος και ο ουρανος του ουρανου ουχ|πυρ (?:απο|εκ) του ουρανου|νεφελη επλησεν|θαλασσα χωνευτη|θαλασσαν χωνευτην|δωδεκα βοες|ορος μωρια|ορει μωρια|ορους μωρια|ιαχιν και βοοζ|θαδμωρ|θεδμωρ', _templo),
    (SEP + r'(?:ιωραμ|ιωραμου)(?![α-ω])', _joram),
    (SEP + r'(?:οχοζια[ςσ]?|οχοζιου|οχοζιαν|αχαζια[ςσ]?|οχοζια)(?![α-ω])', lambda ctx: [22] if R(r'ιου|ιωραμ|ιεζ|γοθολι|αθαλι|νεφθαλ|ιωδαε|ραμωθ|ιεζραελ|αβδιου|βασιλ', ctx) else []),
    (SEP + r'(?:αμασια[ςσ]?|αμεσσια[ςσ]?|αμασιου|αμασιαν)(?![α-ω])', _amasias),
    (r'ακανθα.{0,80}κεδρ|κεδρον.{0,80}ακανθ', _amasias),
    (SEP + r'(?:αχαζ|αχαζου|αχαζος|ωδηδ|ωδαδ|ωδηδ)(?![α-ω])', _acaz),
    (SEP + r'(?:σενναχηριμ|σεναχηριμ|σενναχηρειμ|σεννακηριμ|ραψακη[ςσ]?|ραβσακη[ςσ]?|ραψακην)(?![α-ω])', lambda ctx: [32]),
    (SEP + r'(?:νεχαω|νεχω|νεχαο)(?![α-ω])', lambda ctx: [35] if R(r'ιωσι|φαραω|μαγεδδ|μεγιδδ|βασιλ', ctx) else []),
    (SEP + r'(?:μαγεδδω|μεγιδδω|μαγεδδων|μεγεδδω|μαγεδων)', lambda ctx: [35] if R(r'ιωσι|νεχαω|φαραω|ιωσιαν', ctx) else []),
    (r'θρην.{0,60}ιωσι|ιερεμια[ςσ]?.{0,80}ιωσιαν|ιωσιαν.{0,80}θρην', lambda ctx: [35]),
    (SEP + r'(?:ελκια[ςσ]?|χελκια[ςσ]?|χελκιου|ελκιου|χελκιαν)(?![α-ω])', lambda ctx: [34] if R(r'ιωσι|βιβλ|νομου|ιερευς|ναο|οικο', ctx) else []),
    (SEP + r'(?:ολδα|ολδαν|ολδαμ|ολδας|ολδαμα|ολδαν)(?![α-ω])', lambda ctx: [34] if R(r'προφητ|ιωσι|βιβλ|νομου|ιερουσαλ|γυναι', ctx) else []),
    (r'βιβλ[ιο]ον? (?:του )?νομου.{0,100}ιωσι|ιωσι.{0,100}βιβλ[ιο]ον? (?:του )?νομου|βιβλον νομου.{0,60}ευρεθ|ευρεθη το βιβλ[ιο]ον', lambda ctx: [34] if R(r'ιωσι|ελκι|οικο|ναο|κυριου', ctx) else []),
    (SEP + r'(?:ιωσιας|ιωσιου|ιωσιαν)(?![α-ω])', _josias),
    (SEP + r'(?:ιωαχαζ|ιωακιμ|ιεχονια|ιωακειμ|σεδεκια[ςσ]?|ναβουχοδονοσορ|ναβουχοδονοσορ)(?![α-ω])', lambda ctx: [36] if R(r'εβδομηκοντα ετ|σαββατ|κυρο|2 παραλ|παραλειπ|ιουδα.{0,40}βασιλε|ιερουσαλ.{0,80}καταστρο', ctx) else []),
    (SEP + r'(?:κυρο[νςυ]?|κυρω)(?![α-ω])', _ezra_ciro),
    (r'εβδομηκοντα ετη|ετη εβδομηκοντα|εβδομηκοντα ετων', _ezra_ciro),
    (r'ετη σαββατισμ|επλησθη η γη τα σαββατα|τα σαββατα αυτης|εως επλησθη', _ezra_ciro),
    (r'εαν εκζητησητε αυτον|εαν ζητησητε αυτον|κυριος μεθ υμων εν τω ειναι υμας μετ|ουκ οιδαμεν τι ποιησωμεν|επι σε οι οφθαλμοι ημων|πνευμα ψευδες|πνευμα ψευδους|ουκ εστιν υμων ο πολεμος|ουχ υμων ο πολεμος|οι οφθαλμοι κυριου επισκοπουσιν|οφθαλμοι κυριου επιβλεπ|επηρθη η καρδια αυτου|υψωθη η καρδια αυτου|εγκατελιπεν αυτον κυριος|πειρασαι αυτον', _mixed),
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
    regras = regras or REGRAS_2CR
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
