"""Auxiliar dos scripts ne-gregos-* e ne-ori-* (Neemias 1–13): obter() baixa PDFs da PG (khazarzar, pelo Wayback; o .txt já extraído de Esdras, Samuel, Reis etc. é reaproveitado);
extrair() varre por palavra-chave e citação da LXX de Neemias (= 2 Esdras 11–23 de Rahlfs; REGRAS_NE). O Esdras A (1 Esdr) só entra como pista no cap. 8 (1 Esdr 9,37-55 = Ne 8,1-12)."""
import os, sys, re, json, unicodedata, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_comum as C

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


# Textos sem acento, minúsculos, ς -> σ (ver sa()). Cada regra: (padrão, função(contexto) -> capítulos de Neemias NV).
NM_NE = SEP + r'(?:νεεμια[ςσ]?|νεεμιου|νεεμιαν|νεεμια)(?![α-ω])'
NM_ESDRAS = SEP + r'(?:εσδρα[ςσ]?|εσδρου|εσδραν|εσδρα|εζρα[ςσ]?|εσρα[ςσ]?)(?![α-ω])'


def _ne(ctx):
    r = []
    if R(r'οινοχο|ποτηριοφορ|ποτηρ|αρταξερξ|βασιλε|πνευ|αιτησ|εικοστ', ctx): r += [1, 2]
    if R(r'προσευχ|νηστ|εκλαυσ|ηυξατο|εξομολογ|μνησθητι|ανανι|πενθ|σκυθρωπ|λυπ|τειχ.{0,30}πυρι|πυλαι.{0,30}ενεπρησ|ονειδος', ctx): r.append(1)
    if R(r'τειχ|οικοδομ|ανασταντες|αναστωμεν|ανεστημ|ιερουσαλημ|νυκτο|πυλ|φαραγγ|χειρ.{0,20}αγαθ|σαναβαλλατ|τωβια|γοσαμ|γησαμ', ctx): r += [2, 3, 4]
    if R(r'πυλη προβατικ|πυλη ιχθυων|ελιασιβ|πυργο|οικοδομουν|τεκωε', ctx): r.append(3)
    if R(r'αλωπεκ|ξιφ|σαλπιγγ|μια χειρ|ωπλισ|εργαζομεν|σαναβαλλατ|χωματ|ενεδρ', ctx): r.append(4)
    if R(r'τοκ|δανει|δανεισ|ενεχυρ|χρεο|αδελφ.{0,30}δουλ|δουλ.{0,30}αδελφ|εκατοστ|σεισμ|εξετιναξα|εκτιναξα|τραπεζ|σιτου|πεινα|λιμο|αρχοντ.{0,30}ανεσεισ', ctx): r.append(5)
    if R(r'σεμαια|νωαδια|προφητ|ονω|πεδιω|πεντηκοντα δυο|ελουλ|επιστολ|αποκριθ.{0,20}φοβ|εγκλεισ|ναο', ctx) and R(r'σαναβαλλατ|τωβια|γοσαμ|γησαμ|σεμαι|τειχ', ctx): r.append(6)
    if R(r'ανανι|ανανια|θυρωρ|γενεαλογ|βιβλον|συνοδι|ανοιχθ|πυλαι.{0,20}ιερουσ|φυλακ', ctx): r.append(7)
    if R(r'εσδρα|ανεγνω|βιβλο.{0,10}νομου|νομου μωυσ|βημα|σκηνοπηγ|εορτ|αγια|χαρα κυριου|ισχυς|μη πενθειτε|ευφρανθ|κλαδ', ctx): r.append(8)
    if R(r'σακκ|εξωμολογ|ουρ των χαλδαι|αβρα|στυλ.{0,10}νεφελ|μαννα|τραχηλ|διαθηκ', ctx): r.append(9)
    if R(r'σφραγ|ορκ|αρα|διαθηκ|σαββατ|δεκατ|πρωτογεν|ξυλ|θυγατερ|ουκ εγκαταλειψομεν', ctx): r.append(10)
    if R(r'κληρ|δεκατ|κατοικ|θυρωρ|βηρσαβεε|υιοι ιουδα|υιοι βενιαμιν|αγια πολι', ctx): r.append(11)
    if R(r'εγκαινι|χορο|ιωιαδα|ιεδδουα|ψαλ|κυμβαλ|νεβλ|κιθαρ|ευχαριστ|ιωναθαν', ctx): r.append(12)
    if R(r'αμμων|μωαβ|τωβια|γαζοφυλακ|σαββατ|ληνο|αζωτι|ξενων|γυναικ|ωμοσα|μνησθητι μου|ελιασιβ|παρελθ', ctx): r.append(13)
    return r


def _esdras_ne(ctx):
    """Esdras em contexto de Neemias: a leitura da Lei (Ne 8), a confissão (9), o dia das Tendas e a dedicação do muro (12)."""
    r = []
    if R(r'νομου|νομον|βιβλο|ανεγνω|ανεγινωσκ|βημα|γραμματ|ερμηνε|διδασκ|συνιεν|διεστελλ|ησυχασ|μη πενθειτε', ctx): r.append(8)
    if R(r'σκηνοπηγ|κλαδ|καλαμ|εορτ|εβδομου μηνο|εβδομω μηνι', ctx): r.append(8)
    if R(r'νηστ|σακκ|εξομολογ|προσευχ|ευλογητο|ταυτα|βοησα|ανεστησαν.{0,40}λευιτ|βαναι|σαβανι', ctx): r.append(9)
    if R(r'εγκαινι|χορο|ιωιαδα|ιεδδουα|υπερανω του τειχ|ευχαριστ|ψαλ', ctx): r.append(12)
    return r


def _artaxerxes_ne(ctx):
    r = []
    if R(r'εικοστ|εικοστω|ποτηρ|οινοχο|νεεμι|τειχ|οικοδομ|ιερουσαλημ.{0,60}οικοδομ|προσταγμ|διαταγμ|εξοδο', ctx): r += [1, 2]
    if R(r'τριακοστ|δευτερ.{0,20}ετ.{0,20}τριακοστ|ετη δωδεκα|δωδεκα ετη|πελεθ|αρχοντ.{0,20}ιουδα|τοπαρχ', ctx): r += [5, 13]
    return r


def _semanas_ne(ctx):
    r = []
    if R(r'εβδομαδ|προσταγμ|εξοδο|εικοστ|νεεμι|τειχ|ιερουσαλημ.{0,40}οικοδομ|οικοδομ.{0,40}ιερουσαλημ|πλατεια|περιτειχισμ', ctx): r += [2, 3]
    return r


REGRAS_NE = [
    (NM_NE, _ne),
    (NM_ESDRAS, _esdras_ne),
    (SEP + r'(?:αρταξερξ[ηου]?[νςσ]?|αρθασασθ|αρθασασθα|αρταξερξου|αρταξερξην)', _artaxerxes_ne),
    (SEP + r'(?:σαναβαλλατ|σαναβαλλα|σαναβαλλατου|τωβια[ςσ]?|τωβιου|γησαμ|γοσαμ|γοσεμ|σεμαια[ςσ]?|νωαδια[ςσ]?|αναβαλατ|αναβαλλατ|σαναβαλ|ελιασιβ)(?![α-ω])', lambda ctx: _ne(ctx)),
    (r'εβδομηκοντα εβδομαδ|εβδομαδ[αεων]+.{0,200}(?:προσταγμ|εξοδο|οικοδομ|τειχ|ιερουσαλημ)|(?:προσταγμ|εξοδο).{0,100}εβδομαδ|εικοστ[ωου]+ ετ[ειου]+.{0,30}αρταξερξ|αρταξερξ.{0,40}εικοστ', _semanas_ne),
    (r'αναστωμεν και οικοδομησωμεν|ανασταντες οικοδομησωμεν|οικοδομησωμεν το τειχος|ανοικοδομ.{0,30}τειχ|τειχ.{0,30}ιερουσαλημ.{0,60}(?:οικοδομ|ανοικοδομ|κατεσκαμμ|καθηρημ|πυρι)|πυλαι.{0,30}ενεπρησθ|πυλαι αυτης ενεπρησ', lambda ctx: [1, 2, 3, 4, 6] if R(r'νεεμι|αρταξερξ|σαναβαλλατ|ονειδος|οικοδομ', ctx) else []),
    (r'μια χειρι.{0,40}(?:εργ|οπλ|βελ)|μια των χειρων.{0,40}(?:εργ|οπλ)|μιαν χειρα.{0,40}(?:εργ|οπλ)|ενα ξιφος|εν μια χειρι.{0,30}ξιφ|εκαστος ειχεν ξιφος|τη μια χειρι εποιει', lambda ctx: [4]),
    (r'εχοντες.{0,20}ξιφος.{0,40}(?:τειχ|οικοδομ)|οικοδομουντες.{0,40}ξιφ|σαλπιγγ.{0,30}εν τω τειχ|ο σαλπιζων.{0,30}παρ εμοι', lambda ctx: [4]),
    (r'ο.κ αποδωσω? .{0,20}τοκ|μη.{0,20}εκτοκιζ|τοκον.{0,20}αδελφ|αδελφ.{0,30}τοκ|εκατοστ.{0,20}(?:σιτου|οινου|ελαιου|αργυρ)', lambda ctx: [5] if R(r'νεεμι|αδελφ|δανει|ενεχυρ|χρεο', ctx) else []),
    (r'ετη δωδεκα.{0,60}(?:αρχων|ηγουμεν|τοπαρχ)|ουκ εφαγον.{0,30}αρτους του αρχοντος|σιτος.{0,10}της τραπεζης μου|τραπεζη μου.{0,60}(?:εκατον|πεντηκοντα)', lambda ctx: [5]),
    (r'ποιησω.{0,40}επιστολ.{0,40}ουκ.{0,20}καταβ|μεγαλον εργον εγω ποιω.{0,40}καταβηναι|ου δυναμαι καταβηναι|εγω εργον μεγα ποιω|τω ουκ.{0,20}καταβησομαι', lambda ctx: [6]),
    (r'πεντηκοντα δυο ημερ|τετελεσται το τειχος.{0,40}ελουλ|πεντε και εικοστη.{0,20}ελουλ|ελουλ.{0,40}τειχ', lambda ctx: [6]),
    (r'βημα ξυλιν|βημα εξυλον|βιβλιον νομου μωυσ.{0,60}(?:ανεγνω|ανεγινωσκ)|ανεγινωσκεν εν τω βιβλιω|διεστελλον.{0,30}λαον|ερμηνευ.{0,20}ανεγινωσκ|ησυχαζον.{0,20}λαο|μη πενθειτε|χαρα κυριου|ισχυς ημων.{0,10}(?:εστιν|εσται)|ευφρανθ.{0,20}(?:επι|εν) .{0,10}κυρι|ανεγνω.{0,30}νομον.{0,40}(?:ωσιν|εκκλησ|ανδρ)', lambda ctx: [8]),
    (r'σκηνοπηγι.{0,60}(?:ισραηλ|νομ|εβδομ|κλαδ)|εν σκηναις.{0,40}(?:εβδομ|καθησθ)|κλαδους ελαιας|κλαδους κυπαρισσου|κλαδους μυρσινης|λαβετε.{0,20}κλαδ', lambda ctx: [8] if R(r'νεεμι|εσδρα|νομ|ισραηλ|ιερουσαλημ', ctx) else []),
    (r'ουρ των χαλδαιων|ο.{0,6}εκλεξαμενος τον αβραμ|εξαγαγων αυτον εκ της χωρας των χαλδαιων|ευρες την καρδιαν αυτου πιστην|συνεταξω ανθ?ρωπος|ευλογητος.{0,30}ονομα δοξης|εξομολογησις.{0,20}ευλογητ.{0,20}ο θεος ο.{0,10}δοξης', lambda ctx: [9] if R(r'νεεμι|εσδρα|αβρα|χαλδαι|εκλεξ|ευλογ', ctx) else []),
    (r'συ ει.{0,6}κυριος ο θεος μονος.{0,40}(?:εποιησας|ουρανον)|ο θεος μονος.{0,40}εποιησας τον ουρανον|εποιησας τον ουρανον.{0,60}και παντα τα εν αυτοις|συ ζωοποιεις τα παντα|στρατια των ουρανων σοι προσκυνει', lambda ctx: [9] if R(r'νεεμι|εσδρα|ευλογ|εξομολογ', ctx) else []),
    (r'στυλ.{0,10}νεφελ.{0,60}(?:οδηγ|ωδηγ|ημερας).{0,60}στυλ.{0,10}πυρος|εν στυλω νεφελης.{0,60}ηγη|μαννα.{0,30}ουκ.{0,20}απεστερησας|ουκ ετεκτηναν|ιματια αυτων ου κατεβη', lambda ctx: [9] if R(r'νεεμι|εσδρα|εξομολογ|ευλογητ', ctx) else []),
    (r'(?:εν σακκω|σακκω|σακκον).{0,40}(?:γη|χωμα|νηστ).{0,40}(?:εξωμολογ|εξωμολογουντο)|νηστεια.{0,20}και σακκοις|και σακκοις και γη επι τας κεφαλας', lambda ctx: [9] if R(r'νεεμι|εσδρα|εξομολογ|αμαρτι', ctx) else []),
    (r'διαθηκη.{0,40}πιστ.{0,20}εγγραφ|εγγραφον.{0,20}διαθηκ|σφραγιζον.{0,20}(?:αρχοντ|λευιτ|ιερε)|εν αρα και εν ορκω|ορκ.{0,20}πορευεσθαι εν νομω|ο.κ δωσομεν τας θυγατερας|τας θυγατερας ημων ο.κ δωσομεν|ουκ εγκαταλειψομεν τον οικον|απαρχας.{0,20}φυρ|πρωτογεν.{0,30}υιων.{0,30}και κτην|πρωτοτοκ.{0,20}(?:μοσχ|βοων)|καρπωσ.{0,20}ξυλ|ξυλων.{0,20}(?:καρπω|κληρο)', lambda ctx: [10] if R(r'νεεμι|εσδρα|ορκ|αρα|διαθηκ|ιερε|λευιτ|θυγατερ', ctx) else []),
    (r'ε.{0,3}λου.{0,10}ο κληρος.{0,30}(?:δεκατ|εν ιερουσαλημ|ενα)|εκ δεκα.{0,15}ενα.{0,30}(?:οικ|κατοικ)|δεκατη μερις.{0,30}(?:ιερουσαλημ|κατοικ)|ευλογησαν.{0,30}ανδρας.{0,30}εκουσιως|εκουσιασθεντας.{0,20}κατοικ|κατοικειν εν ιερουσαλημ.{0,30}πολει', lambda ctx: [11]),
    (r'εγκαινι.{0,20}(?:του )?τειχ|εγκαινι.{0,15}ιερουσ|χορους.{0,20}(?:δυο|β)|δυο χορο.{0,30}(?:ευχαριστ|ευχ)|ο χορος ο.{0,20}(?:ευχαριστ)|ανεβιβασα.{0,30}αρχοντας ιουδα.{0,30}τειχ|υπερανω του τειχους|ευφρανθ.{0,20}ιερουσαλημ.{0,30}απο μακροθεν|ηκουσθη η ευφροσυνη.{0,30}ιερουσαλημ', lambda ctx: [12]),
    (r'μνησθητι μου.{0,20}(?:ο )?θεο.{0,30}εις αγαθ|μνησθητι μοι.{0,20}(?:ο )?θεο.{0,30}εις αγαθ|μη εξαλειψ.{0,30}(?:ελεη|δικαιοσυν).{0,40}(?:οικου|οικον)|μνησθητι μου.{0,20}ο θεος μου.{0,40}(?:σαββατ|ιερ|λευιτ|ξυλ)', lambda ctx: [13] if R(r'νεεμι|σαββατ|ιερε|λευιτ|ελεη|οικο|εφημερι|ξυλ', ctx) else []),
    (r'αμμανιτη[ςσ]? και μωαβιτη[ςσ]?|αμμανιτ.{0,20}μωαβιτ.{0,40}εκκλησια|ουκ εισελευσεται.{0,40}εκκλησια κυριου|αμμωνιτ.{0,20}μωαβιτ|ασδωδιτ|αζωτι.{0,30}γυναικ|γυναικας? .{0,20}(?:ασδωδιτ|αμμανιτ|μωαβιτ|αζωτ)|ο.κ ελαλουν ιουδαιστι|και ουκ ηπιστατο.{0,30}λαλειν ιουδαιστι|ουχι επι ταυταις ημαρτεν σολομων', lambda ctx: [13] if R(r'γυναικ|εκκλησια|ιουδαιστι|σολομων|νεεμι|ιερουσ', ctx) else []),
    (r'σολομων.{0,80}(?:γυναικ|αλλοτρι|ημαρτ|εξεπλανησ)|(?:γυναικ|αλλοτρι).{0,80}σολομων.{0,80}(?:ημαρτ|εξεπλαν|ηπατ)|ουχι.{0,20}σολομων.{0,40}ημαρτεν', lambda ctx: [13] if R(r'νεεμι|αμμωνιτ|μωαβιτ|αζωτ|ασδωδ|θυγατερ.{0,20}ο.κ|ιερου|ουκ εδωκ|αλλογεν|αλλοφυλ|ιουδαιστι|ησαν των υιων|ξενα[ςσ]? γυναικ', ctx) else []),
    (r'(?:φορτι[αον]+|φορτους|ληνου?[ςσ]?).{0,50}σαββατ|σαββατ.{0,50}(?:φορτι|ληνο|αγοραζ|πωλ|πιπρασκ|ιχθυ|πολο)|κλεισθηναι.{0,20}πυλας.{0,30}σαββατ|πυλ.{0,30}ιερουσ.{0,30}σκοτο|ανεπαυσα? .{0,20}λευιτ.{0,30}φυλασσ.{0,20}πυλ|εμαρτυρησα.{0,30}αυτοις.{0,20}σαββατ|ινα εισαγαγητε επι ημαρας|τυριοι.{0,30}(?:ιχθυ|πωλ)', lambda ctx: [13] if R(r'νεεμι|πυλ|σκοτ|τυρι|ιχθυ|εμαρτυρ|αγορα|ληνο|λευιτ|φορτι', ctx) else []),
    (r'δεκατ.{0,30}(?:λευιτ|γαζοφυλ|ταμει|αποθηκ)|γαζοφυλακιον.{0,60}(?:τωβια|ελιασιβ)|εξεβαλον.{0,30}σκευη.{0,30}τωβια|σκευη του οικου του τωβια', lambda ctx: [13] if R(r'τωβια|ελιασιβ|γαζοφυλ|νεεμι|λευιτ|εξεβαλ|ταμει', ctx) else []),
    (r'εγω.{0,15}ο.κ ωκοδομηκα|οι ιουδαιοι.{0,20}σαμαρει|νεεμι.{0,50}(?:ποτηρ|οινοχο|αρχων|τειχ|αρταξερξ)|τειχ.{0,30}ιερουσαλημ.{0,30}(?:νεεμι|ανοικοδομ)|ανοικοδομησ.{0,20}(?:νεεμι|ιερουσαλημ.{0,20}τειχ)', lambda ctx: [1, 2, 3, 4, 6, 12] if R(r'νεεμι|ιερουσαλημ|τειχ|αρταξερξ', ctx) else []),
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
    """[(a, b, cap, n)] regiões de citação da LXX de Neemias: >= minimo quatro-gramas distintos (de <= 3 capítulos) num intervalo de 40 palavras, mesmo capítulo."""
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
    regras = regras or REGRAS_NE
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
               'numéricas («5.118», «29.395») são páginas/colunas da edição; hifens e espaços no meio de palavras são da digitação. O contexto completo está no PDF citado em Fonte. Muito de Neemias tem paralelos em '
               'Esd 2–10, Ag, Zc, Is 58 e 65, Jr 17 (sábado) e Dt 23 e 7: o trecho pode ser de lá (ver _pistas-gregos-paralelos.md). Os Padres citam a LXX, em que Neemias é «2 Esdras 11–23» (Esdras B); '
               'o apócrifo 1 Esdras (Esdras A) tem o paralelo de Ne 8 em 1 Esdr 9,37-55.')
MAXB = 30


def varrer(fontes, grupo, prefixo, AUT, VOL, nota=None, ed_extra='', url_extra=''):
    """fontes: [(texto, autor_chave, titulo, url)]. Grava <prefixo>-<autor>-passagens.md em cada capítulo (as pistas ficam por conta do script). Devolve (arquivos, caps, tem{cap:set(autor)})."""
    ARQ, A_HITS = {}, []
    for t, aut, tit, url in fontes:
        por = extrair(t, REGRAS_NE)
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
        campos = {'Autor': AUT[aut], 'Obra': '; '.join(titulos), 'Passagem': f'Ne {cap} (trechos que citam ou recordam o episódio; achados por palavra-chave ou citação da LXX)',
                  'Edição': f'PG {VOL[aut]} (marcas «NN.xxx» no texto = coluna)' + ed_extra, 'Fonte': ' | '.join(urls) + url_extra,
                  'Cobre': f'só {len(corpo)} trecho(s) em que as obras citam ou recordam este capítulo{extra} (janelas em volta da palavra-chave ou da citação da LXX; não é comentário contínuo)',
                  'Oriental': 'sim', 'Língua': 'grc'}
        C.gravar(cap, f'{prefixo}-{slug(aut)}-passagens', f'{AUT[aut].split(" (")[0]}: passagens sobre Neemias', campos, '\n\n'.join(corpo), nota or NOTA_PADRAO)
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
