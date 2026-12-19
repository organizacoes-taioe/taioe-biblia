"""Auxiliar dos scripts tb-gregos-* e tb-ori-* (Tobias 1–14; adaptado de _neemias_gregos.py): obter()/texto_pdf() baixam os PDFs da PG (khazarzar, pelo Wayback; reaproveita os .txt já extraídos nas outras pastas de cache);
extrair() varre por nome, frase típica e citação da LXX de Tobias (REGRAS_TB; S longo + BA breve). Não há comentário grego corrido a Tobias: tudo é PASSAGEM. O capítulo atribuído é por palavra-chave (conferir)."""
import os, sys, re, json, unicodedata, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_comum as C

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


# Textos sem acento, minúsculos, ς -> σ (ver sa()). Cada regra: (padrão, função(contexto) -> capítulos de Tobias na nossa tradução).
# Nomes: Τωβίτ/Τωβίθ/Τωβείτ (o pai), Τωβίας/Τωβίου (o filho; em Neemias e Esdras há outro Τωβίας, o amonita: excluído com Σαναβαλλάτ etc.).
NM_TOBIT = SEP + r'τωβ(?:ει|ι|η)[τθ](?![α-ω])'
NM_TOBIAS = SEP + r'τωβι(?:ασ|ου|αν|α|ας)(?![α-ω])'
NM_RAFAEL = SEP + r'(?:ραφαηλ|ραφαελ|ραφαηλου|ραφαηλον|ραφαηλοσ)(?![α-ω])'
NM_ASMOD = SEP + r'(?:ασμοδαι|ασμοδε|ασμοδαιο|ασμοδαιου|ασμοδαιον|ασμοδαιοσ)'
NM_SARRA = SEP + r'σαρρα[σ]?(?![α-ω])|σαρρασ'
NM_RAGOUEL = SEP + r'(?:ραγουηλ|ραγουελ|ραγουηλου|ραγουηλον|ραγουηλοσ|ρεουηλ)(?![α-ω])'
NM_GABAEL = SEP + r'(?:γαβαηλ|γαβαελ|γαβαηλου|γαβαηλον|γαβαηλοσ|γαβελοσ)(?![α-ω])'
NM_ACHIKAR = SEP + r'(?:αχ[ει]+αχαρ|αχιχαρ|αχικαρ|αχ[ει]+χαρ)[α-ω]*'
NM_NEEMIAS = r'σαναβαλλατ|νεεμι|αμμωνιτ|εσδρασ|ζοροβαβελ|τειχ|ελιασιβ|αρταξερξ'


def _tobit(ctx):
    r = []
    if R(r'αιχμαλ|ναφθαλι|σαλμανασαρ|σενναχηριμ|νινευη|δεκατ|απαρχ|ιεροσολυμ|ηγαπησ.{0,20}θεο|πορευεσθαι.{0,40}οδο.{0,10}αληθει|πτωχ.{0,30}ελεη|ελεημοσυν.{0,40}εποι|ενδυμα.{0,20}γυμν|γυμνοι.{0,20}ενεδυ|πεινωντ.{0,20}αρτ', ctx): r.append(1)
    if R(r'θαπτ|ενταφι|νεκρο|ταφ|ετυφλωθη|τυφλ|στρουθ|χελιδον|λευκωματα|οφθαλμ|πεντηκοστ|αμαρτυρ|ελοιδορει|ονειδ|ιωβ|αναστα.{0,20}απο του δειπνου|ουκ ηδυνατο|ενθαδε', ctx): r.append(2)
    if R(r'προσευχ|ηυξατο|αποθανει|θανατ|εξομολογ|τιμωρι|σαρρ|ασμοδ|δαιμον|ευχ.{0,10}θανατ', ctx): r.append(3)
    if R(r'υιε|τεκνον|εντολ|ελεημοσυν|ο μισεισ|μισεισ|πορνει|υπερηφαν|μισθο|γαβαηλ|αρτον|οινον|μεθυ', ctx): r.append(4)
    if R(r'ραφαηλ|αζαρι|αγγελ|οδηγ|συμπορευ|ηγεμων|ποδηγ|πορευ.{0,30}ρωμ', ctx): r.append(5)
    if R(r'ιχθυσ|ιχθυν|ηπαρ|χολη|τιγρη|ποταμ|κυων|καπν|δαιμον|ασμοδ|νυμφ|τρεισ νυκτ|τριτη νυκτ|εγκρατ', ctx): r.append(6)
    if R(r'ραγουηλ|εδνα|γαμο|συγγραφ|θυγατηρ|σαρρ|συνεκαθισ|εφαγον|επιον', ctx): r.append(7)
    if R(r'νυμφων|θαλαμ|ευλογητοσ ει|ευξ|προσευχ|υιοι αγιων|ου δια πορνειαν|βοηθον|ανθρακ|ταφον|ορθρο|ωρυξ|χωματ|γαμο', ctx): r.append(8)
    if R(r'γαβαηλ|ραγαι|ρωμαι|χειρογραφ|αργυρι|δεκα ταλαντ|πορευ.{0,30}ρηγ|ρηγα', ctx): r.append(9)
    if R(r'αννα|καθημεν|σκοπ|μητηρ|ουκ ηλθ|χρονισ|αθυμ|τεθνηκ|λυπ|πενθ', ctx): r.append(10)
    if R(r'επεβαλ|οφθαλμ|λευκωμ|χολη|ανεβλεψ|ειδεν|ιδε.{0,10}φωσ|προσεδραμ|παιδαρι|κυων|αννα|νινευη|τυφλοσ ο|θεραπ|αποκατεσταθ', ctx): r.append(11)
    if R(r'ραφαηλ|μισθο|ηυχ|προσευχ|ελεημοσυν|μυστηριον|βασιλεωσ|αγγελ|αποκαλυπτ|ευλογειτε|εγραψ|εν βιβλιω|επτα αγιων', ctx): r.append(12)
    if R(r'υμνο|ευλογητοσ|ευλογ.{0,10}θεον|εξομολογ|μαστιγοι|ελεα|ιερουσαλημ|οικοδομ|λιθοισ|σαπφειρ|σμαραγδ|αλληλουια|ιερα πολισ|πολισ αγια', ctx): r.append(13)
    if R(r'ιωνασ|νινευη|καταστραφ|ναουμ|ελεημοσυν.{0,40}(?:ερρυσ|ρυετ)|αχιαχαρ|αμαν|θαναθ|ταφ|τελευτ|εκατον|μηδια|εκβατανα|προφητ|προεθεσπισ|ναοσ', ctx): r.append(14)
    return r or [1]


def _tobias(ctx):
    """Τωβίας (o filho), recusando o amonita de Neemias e Esdras."""
    if R(r'επισκοπ|διαδοχ.{0,40}ιεροσολυμ|ζακχαι|βενιαμιν.{0,30}ιωαννησ|ματτιασ', ctx) and not R(r'ραφαηλ|τωβ(?:ει|ι|η)[τθ]|ασμοδ|ραγουηλ|σαρρ|ιχθυ|τιγρη|αγγελ', ctx):
        return []  # Τωβίας bispo de Jerusalém (Eusébio, HE IV 5,3)
    if R(NM_NEEMIAS, ctx) and not R(r'ραφαηλ|τωβ(?:ει|ι|η)[τθ]|ασμοδ|ραγουηλ|σαρρ|ιχθυ|τιγρη|αννα|αγγελ', ctx):
        return []
    if R(r'τωβι.{0,30}(?:ο του τωβ|υιοσ του τωβ|υιοσ τωβ)|ραφαηλ|αζαρια|ασμοδ|ραγουηλ|σαρρ|ιχθυ|τιγρη|τφυλ|τυφλ|αννα|κυων|ηπαρ|χολη|εδνα', ctx):
        return _tobit(ctx)
    if R(r'νινευη|ελεημοσυν|θαπτ|τυφλ|γεροντ|πατηρ|υιοσ|διδαξ|ευσεβε|δικαιο|ορκ|ιουδαιο.{0,20}τωβι|τωβι.{0,30}(?:δικαι|θεοσεβ|ελεημον)', ctx):
        return _tobit(ctx)
    if R(r'εβραι|κανον|αποκρυφ|ιουδηθ|ιουδιθ|σωσαννα|βιβλι|γραφ|εκκλησια', ctx):
        return [1]  # o livro como um todo (cânon, uso nas Igrejas)
    return []


def _raf(ctx):
    r = []
    if R(r'προσευχ|ηυξατο|ακουσθ|εισηκουσθ|εισηλθ.{0,30}ενωπιον|επτα αγιων|επτα αγγελ|ανεβιβ|μνημοσυν|ελεημοσυν|αποκαλυπ|ανεκαλυψ|εκρυψ|μυστηριον|ουκ εσθιω|ουδε πινω', ctx): r.append(12)
    if R(r'ασμοδ|εδησ|εδησεν|εδεσεν|εδεσ|δαιμον|επτα ανδρ|σαρρ|ιασ|ιαθηναι|ιασασθαι|θεραπευ|ποδηγ|απεσταλ|απεστειλ|ηκουσθη η προσευχη', ctx): r.append(3)
    if R(r'αζαρι|οδηγ|συμπορευ|ποδηγ|ηγεμων|αγγελοσ αγαθο|ταξ.{0,20}οδον|συνοδοιπορ|ιχθυσ|τιγρη|ηπαρ|χολη|καπν', ctx): r += [5, 6]
    if R(r'ραγουηλ|εδνα|νυμφη|γαμο|συνηψε|σαρρ.{0,30}τωβι', ctx): r.append(7)
    if R(r'γαβαηλ|ρηγα|ραγαι|εκομισ.{0,20}αργυρι|χειρογραφ', ctx): r.append(9)
    if R(r'επιβαλ|οφθαλμ.{0,30}τωβ|λευκωμ|ανεβλεψ', ctx): r.append(11)
    return r or [12]


def _asmod(ctx):
    r = [3]
    if R(r'ιχθυ|ηπαρ|καπν|εδησ|εφυγ|ανω αιγυπτ|αιγυπτ|φευγ|εδεσ|ραφαηλ|εδησεν|ποδοσ|ελεγχ|δεσ', ctx): r.append(6)
    if R(r'νυμφων|θαλαμ|ηπαρ.{0,40}καπν|θυμια|αιγυπτ|εφυγεν|εκλεισ|επτα', ctx): r.append(8)
    return r


def _sarra(ctx):
    """Σάρρα: só a de Tobias (a de Gn 11–23 é outra); exige o contexto de Tobias."""
    if not R(r'τωβι|ασμοδ|ραφαηλ|ραγουηλ|επτα ανδρ|οι επτα|αποπνιγ|αποκτειν.{0,40}ανδρα|δαιμον.{0,40}νυμφ|εκβατανα|θυγατηρ ραγουηλ|θυγατ.{0,10}ραγουηλ|αποστραγγαλ|οναιδισ.{0,30}δουλη|ονειδισ.{0,30}ανδρ', ctx):
        return []
    r = []
    if R(r'ονειδ|ονειδι|αγχονη|απαγξ|προσευχ|ευχ|δουλ|πατρ.{0,20}ραγουηλ|θανατ|ηυξατο|ασμοδ.{0,40}ανδρ|επτα', ctx): r.append(3)
    if R(r'ιχθυ|τωβι|τριτη|δαιμον|ηπαρ|καπν|εγκρατ|συνεκα|θυγατ|νυμφ', ctx): r += [6, 7]
    if R(r'θαλαμ|ηπαρ|ευλογ|ευξ|τωβι.{0,60}ανεστ|υιοι αγιων|ταφ|φοβο|ωρυξ|χωματ|τεθνηκ', ctx): r.append(8)
    return r or [3]


def _ragouel(ctx):
    """Ῥαγουήλ: só o de Tobias (em Ex 2,18 e Nm 1,14; 2,14 é Jetro/Reuel)."""
    if not R(r'τωβι|σαρρ|εκβατ|εδνα|ασμοδ|ραφαηλ|αζαρι|ταλαντ', ctx):
        return []
    r = []
    if R(r'εκβατανα|σαρρ|ονειδ|συγγενη|εδνα|ασμοδ|επτα ανδρ|θυγατ|δουλη|αναγκη|γαμος', ctx): r += [3, 7]
    if R(r'γαβαηλ|ταξιδ|ρηγα|υιοσ ανανιου|κεφαλαι|ευχαριστ|ηυλογ|δωδεκα|ανεπαυσ|χειρογραφ|σφραγ|εγραψ|τεσσαρα|τεσσαρεσκαιδεκα|επτα|ηπαρ|χολη|ανεστ', ctx): r += [7, 8]
    if R(r'κρυψ|ωρυξ|χωματ|ταφ|θαλαμ|ανακαμψ|τεθνηκ|ανδρασ|φοβ|απεστειλ.{0,20}παιδ|εκπεμψ|θεραπαινα|θεραπ', ctx): r += [8]
    if R(r'ουκ ηλθ|χρονισ|δεκατεσσαρ|τεσσαρεσκαιδ|ημερ.{0,20}γαμου|εκρατησε|παρεκαλ|ορκ', ctx): r += [10]
    return sorted(set(r)) or [7]


def _gabael(ctx):
    if not R(r'τωβι|ραγουηλ|ραφαηλ|ταλαντ|ρηγα|ραγαι|χειρογραφ|αζαρι', ctx):
        return []
    r = []
    if R(r'δεκα ταλαντ|χειρογραφ|αργυρι|παρεθετο|ρηγα|ραγαι|μηδεια|παρακαταθ|καταθηκη|καταθε', ctx): r += [1, 4]
    if R(r'ραφαηλ|πορευ.{0,30}ρηγ|γαμο|γαμων|γαμου|εδνα|ραγουηλ|εκομισ|αργυρι.{0,40}αιχμ|συνεκαθ', ctx): r += [5, 9]
    return sorted(set(r)) or [9]


def _achikar(ctx):
    r = []
    if R(r'νινευη|σενναχηριμ|ασσουρ|αρχιοινοχο|οινοχο|σφραγιστ|διοικητ|ελεημοσυν|ερρυσατο|αμαν|ετοιμασ|παγιδα|παγι|εφανερωσ|νεφελ|κρυπτ|τεθαπτ|εκλεισ', ctx): r += [1, 2, 14]
    if R(r'ονειδ|ελοιδορ|ενεπαιζ|ενεπαιξ|διεγελ|εφυγ|ηλθε|εκρυβ|θαπτ|εφοβ|ηκουσ', ctx): r.append(2)
    if R(r'ηγαλλιασ|ευφραν|γαμου|ευφροσυν|μετα τουσ|γαμο|δειπν|ευφραν|εκβατ|τον γαμον', ctx): r.append(11)
    if R(r'αμαν|εθαψεν|ερρυσατο|ελεημοσυνησ|ποιουσα|τελευτ|παγιδ|τα σκοτα', ctx): r.append(14)
    return sorted(set(r)) or [14]


def _esmola(ctx):
    r = [4]
    if R(r'αποκαθαρ|αμαρτι|ευρισκουσιν|πληρω|ζωη|πληρωθησ|προσευχ|νηστ', ctx): r.append(12)
    if R(r'αχιαχαρ|αμαν|ερρυσατο|αχικαρ', ctx): r.append(14)
    return sorted(set(r))


REGRAS_TB = [
    (NM_TOBIT, _tobit),
    (NM_TOBIAS, _tobias),
    (NM_RAFAEL, _raf),
    (NM_ASMOD, _asmod),
    (NM_SARRA, _sarra),
    (NM_RAGOUEL, _ragouel),
    (NM_GABAEL, _gabael),
    (NM_ACHIKAR, _achikar),
    # esmola que livra da morte (Tb 4,10; 12,9; 14,10; cf. Pr 10,2; Eclo 3,30): só com ἐλεημοσύνη, para não cair em Pr 10,2 (δικαιοσύνη)
    (r'ελεημοσυν[ηα][σ]?[^.]{0,70}(?:ρυεται|ρυσεται|ερρυσατο|ρυεσθαι|ρυσασθαι|ρυομεν)[^.]{0,50}θανατ|εκ θανατου[^.]{0,30}ρυ[^.]{0,50}ελεημοσυν|ελεημοσυν[ηα][σ]?[^.]{0,50}εκ θανατου|ελεημοσυν[ηα][σ]? .{0,25}αποκαθαρ[^.]{0,40}(?:αμαρτι|πασαν αμαρτ)|ελεημοσυν[ηα][σ]? .{0,25}ουκ εασει εισελθειν εις το σκοτοσ', _esmola),
    # a oração e a esmola «livram da morte» sem a palavra ἐλεημοσύνη junto (2 Clem 16,4; Policarpo 10,2; Pr 10,2 fica de fora)
    (r'(?:προσευχη|νηστει|ελεημοσυν)[^.]{0,120}εκ θανατου [·ρ]υεται|εκ θανατου [·ρ]υεται[^.]{0,100}(?:ελεημοσυν|προσευχ|νηστει)', lambda ctx: [4, 12] if R(r'ελεημοσυν|ελεημοσ', ctx) else []),
    # Policarpo, Ad Phil. 10,2 (a parte grega está perdida; a versão latina diz «eleemosyna de morte liberat»): latim
    (r'eleemosyna de morte liberat|elemosyna de morte liberat|eleemosyna .{0,20}liberat de morte|eleemosyna a morte liberat', lambda ctx: [4, 12]),
    # oração com jejum e esmola (Tb 12,8)
    (r'(?:αγαθον|καλον)[^.]{0,15}προσευχη[^.]{0,10}μετα νηστει[ασ]+[^.]{0,15}και ελεημοσυν|προσευχη μετα νηστειασ και ελεημοσυνησ και δικαιοσυνησ|προσευχη μετ.{0,6}ελεημοσυνησ και νηστει', lambda ctx: [12]),
    # o segredo do rei (Tb 12,7)
    (r'μυστηριον βασιλεωσ[^.]{0,30}(?:κρυψαι|κρυπτειν|φυλαξαι|αποκρυψ)|κρυψαι μυστηριον βασιλεωσ|βασιλεωσ μυστηριον[^.]{0,25}κρυπ|καλον.{0,6}μυστηριον βασιλεωσ|μυστηριον βασιλεωσ.{0,10}καλον|τα δε εργα του θεου[^.]{0,20}(?:ανακαλυπτ|αποκαλυπτ|ενδοξω|εκφαινειν|εξομολογεισθαι)', lambda ctx: [12]),
    # a regra de ouro negativa (Tb 4,15)
    (r'ο (?:συ )?μισεισ[^.]{0,20}(?:αλλω|ετερω|τω πλησιον|τω αδελφω)[^.]{0,10}(?:ου|μη) ποι|ο μη θελεισ γενεσθαι σοι[^.]{0,40}(?:αλλω|ετερω|τω πλησιον)[^.]{0,10}(?:ου|μη) ποι|παν ο μη θελεισ γενεσθαι σοι[^.]{0,40}ποι|ο μισεισ[^.]{0,6}μηδενι[^.]{0,6}ποιησησ|ο μισεισ μηδενι ποιησησ|ο μισεισ[^.]{0,25}μη ποι[εη]|ο μη θελεισ παθειν[^.]{0,20}μη ποι|ο σοι μισεισ[^.]{0,20}ποι|ο μισεισ[^.]{0,10}ετερω μη ποι|ο μισεισ[^.]{0,10}αλλω μη ποι|ο μισεισ[^.]{0,10}μηδενι ποιησ', lambda ctx: [4]),
    # esmola e hospitalidade nos pobres (Tb 4,7-8.16-17)
    (r'εκ του αρτου σου δοσ τω πεινωντι|εκχεον τουσ αρτουσ σου επι τον ταφον|ποιει ελεημοσυνην[^.]{0,40}μη φθονεσατω|μη αποστρεψησ το προσωπον σου απο παντοσ πτωχου|ο σπεκουλ|θεμα αγαθον θησαυριζεισ σεαυτω|εξ υπαρχοντων σου ποιει ελεημοσυνην', lambda ctx: [4]),
    # o salário do operário (Tb 4,14), a soberba (4,13), a sobriedade (4,15), a oração em todo tempo (4,19), o conselho do prudente (4,18)
    (r'μισθοσ[^.]{0,30}(?:ουκ αυλισθησεται|μη αυλισθητω|μη αυλισθησεται|παρα σοι)|μη αυλισθητω[^.]{0,20}μισθοσ|εν παντι καιρω ευλογει κυριον|παρα παντοσ φρονιμου βουλην ζητησον|πολλα αγαθα εξεισ εαν φοβηθησ τον θεον|πολλα αγαθα εξουσιν.{0,30}φοβ|μη μεθυσθησ.{0,15}οινω.{0,30}μηδε.{0,20}οδω.{0,20}αμαρτ|ουδ.{0,3}μεθη.{0,20}οδευσατω μετα σου', lambda ctx: [4] if R(r'τωβι|ελεημοσυν|υιε|τεκνον|πατρ|υιον|μισθο|οδο|πορευ|ευσεβ', ctx) else []),
    # os anjos: «um bom anjo o acompanhará» (Tb 5,17.22), «sete anjos» (12,15), «ofereci a lembrança da vossa oração» (12,12)
    (r'αγγελοσ αγαθοσ συμπορευσεται|αγγελοσ αγαθοσ[^.]{0,20}συμπορευ|ο αγγελοσ ο αγαθοσ συμπορευ|ποδηγησει[^.]{0,20}αγγελοσ|ο αγγελοσ αυτου[^.]{0,15}σωσει|εισ των επτα αγιων αγγελων|εισ εκ των επτα|επτα αγγελοι[^.]{0,40}(?:προσευχ|ανεβιβ|μνημοσυν|ενωπιον|αναφερ)|επτα αγιων αγγελων[^.]{0,40}(?:προσευχ|ανεβιβ|ενωπιον|αναφερ)|προσηγαγον το μνημοσυνον|ανεβιβαζ.{0,20}τασ προσευχασ|ανεφερ.{0,10}τασ προσευχασ.{0,40}(?:ενωπιον|αγιου)', lambda ctx: [5] if R(r'αζαρι|συμπορευ|ποδηγ|οδον|τωβι', ctx) else [12]),
    (r'ο αγγελοσ.{0,30}ουκ εσθιω|ουκ εσθιω ουδε πινω|εδοκουν υμιν εσθιειν|οπτασια.{0,25}εδοκ.{0,15}εσθιειν|διοτι ο αγγελοσ.{0,25}απο γαρ.{0,15}εσθιων|φαντασια.{0,30}αγγελ', lambda ctx: [12] if R(r'τωβι|ραφαηλ|αζαρι|αγγελοσ|αγγελων', ctx) else []),
    # o peixe, o fígado, o coração e a fumaça (Tb 6,3-9.17; 8,2-3; 11,7-13)
    (r'(?:ηπαρ|ηπατοσ|ηπατι)[^.]{0,60}(?:καπν|θυμια|δαιμον|φευγ|διωκ)|(?:καπν|θυμια)[^.]{0,60}(?:ηπαρ|ηπατοσ)|(?<![α-ω])χολη[^.]{0,10}(?:του )?ιχθυοσ|ιχθυοσ[^.]{0,10}(?<![α-ω])χολη|ιχθυοσ[^.]{0,40}ηπαρ|ηπαρ[^.]{0,20}ιχθυοσ|(?<![α-ω])χολη[^.]{0,60}(?:οφθαλμ|λευκωμ|τυφλ)|λευκωμα[^.]{0,40}(?:οφθαλμ|χολη)', lambda ctx: [6, 8, 11] if R(r'τωβι|ασμοδ|ραφαηλ|δαιμον|τυφλ|οφθαλμ|γαμ|νυμφ|ιχθυ|ηπαρ|καπν', ctx) else []),
    # as três noites de continência e os «filhos de santos» (Tb 6,18; 8,4-5)
    (r'υιοι αγιων εσμεν|υιοι αγιων|τριτη νυκτι[^.]{0,50}(?:προσευχ|ευλογ|μιγη|ομιλ|γαμ)|τρεισ νυκτασ[^.]{0,50}(?:εγκρατ|προσευχ|σωφρονοσυνη|αγν|συνελθ)|ου δια πορνειαν λαμβανω|ου δια ηδονην λαμβανω|ουχ υπο επιθυμιασ|ου δι επιθυμιαν[^.]{0,40}(?:αδελφην|γυναικα)|ουκ επι πορνεια', lambda ctx: [6, 8] if R(r'τωβι|σαρρ|ασμοδ|γαμ|νυμφ|εγκρατ|αδελφην|προσευχ', ctx) else []),
    # a oração nupcial (Tb 8,5-8): Adão, Eva e o auxílio; «ευλογητοσ ει ο θεοσ των πατερων ημων» (3,11; 8,5)
    (r'ποιησωμεν αυτω βοηθον[^.]{0,40}στηριγμα|βοηθον στηριγμα|ευλογητοσ ει ο θεοσ των πατερων ημων[^.]{0,60}(?:αδαμ|ευα|βοηθ)|ο ποιησασ τον αδαμ[^.]{0,40}(?:ευα|βοηθ)', lambda ctx: [8] if R(r'τωβι|σαρρ|γαμ|νυμφ|ευξ|προσευχ|θαλαμ', ctx) else []),
    # a oração de Sara e de Tobit (3,2-6.11-15): «justo és, Senhor»
    (r'δικαιοσ ει κυριε[^.]{0,40}(?:αι οδοι σου ελεημοσυν|ελεημοσυναι και αληθεια|κριμα αληθινον)|δικαιοσ ει κυριε και πασαι αι οδοι σου|ελεημοσυνη και αληθεια και κρισισ αληθινη', lambda ctx: [3] if R(r'τωβι|σαρρ|προσευχ|ευχ|οδοι', ctx) else []),
    # o cântico de Tobit (Tb 13): «ele açoita e se compadece, faz descer ao Hades e faz subir»; a Jerusalém de safira
    (r'μαστιγοι και ελεα[^.]{0,50}(?:καταγει|αδου|αδην|ανα)|μαστιγοι και ελεα|καταγει εισ αδου και ανα(?:γει|βιβαζ)[^.]{0,60}(?:ουκ εστιν|χειρα|εκφευξεται)|ο ζων εισ τουσ αιωνασ και η βασιλεια αυτου|μεγασ ει κυριε εισ τον αιωνα και εισ πασασ τασ βασιλειασ', lambda ctx: [13] if R(r'τωβι|μαστιγ|ελεα|υμνο|ευλογ|αιωνα|ζων', ctx) else []),
    (r'ιερουσαλημ[^.]{0,80}(?:σαπφειρω|σμαραγδ|λιθ[οω]ι?σ? τιμι|καθαρω)|πλατειαι[^.]{0,30}ιερουσ[^.]{0,60}(?:λιθ|σαπφειρ)|οικοδομηθησεται[^.]{0,30}σαπφειρ|λιθον καθαρον και τιμιον[^.]{0,40}(?:ιερουσαλημ|τειχ|πυλ)', lambda ctx: [13] if R(r'τωβι|ταυτα|αινεσ|υμνο|ευλογ|ιεροσολυμ|ουτω|τειχη ιερουσ|οικοδομηθ', ctx) and not R(r'αποκαλυψ|ιωαννη', ctx) else []),
    # Jonas, Nínive e a destruição (Tb 14,4.8): «Nahum»
    (r'ιωνασ[^.]{0,60}νινευη[^.]{0,100}(?:ναουμ|τωβι|καταστραφ|ερημω|πεσειται)|ναουμ[^.]{0,50}νινευη[^.]{0,60}(?:τωβι|καταστρ)|νινευη[^.]{0,50}τωβι|τωβι[^.]{0,50}νινευη', lambda ctx: [14] if R(r'τωβι|θεσπι|προεφητευσ|προφητ|ιεροσολυμ', ctx) else []),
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
    """[(a, b, cap, n)] regiões de citação da LXX de Tobias: >= minimo quatro-gramas distintos (de <= 3 capítulos) num intervalo de 40 palavras, mesmo capítulo."""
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
    regras = regras or REGRAS_TB
    s, idx = sa(t)
    por = {}  # cap -> [(a, b, origem)]
    for pat, f in regras:
        for m in re.finditer(pat, s):
            a, b = idx[m.start()], idx[min(m.end(), len(idx)) - 1] + 1
            ctx = s[max(0, m.start() - 320):m.end() + 320]
            caps = sorted(set(f(ctx)))
            if len(caps) > 3 and R(r'επτα[^.]{0,40}αγγελ|αγγελ[^.]{0,40}επτα', ctx):
                caps = [12]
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
NOTA_PADRAO = ('Passagens de máquina: a janela em volta de cada ocorrência (entre «[…]» quando o corte é no meio da frase), achada por nome (Τωβίτ, Τωβίας, Ῥαφαήλ, Ἀσμοδαῖος, Σάρρα, Ῥαγουήλ, Γαβαήλ, Ἀχιάχαρος), por frase típica (ὃ μισεῖς μηδενὶ ποιήσῃς; ἐλεημοσύνη ἐκ θανάτου ῥύεται; μυστήριον βασιλέως) ou por citação da LXX (Tobias S, longo, e BA, breve). '
               'Nenhum Padre grego comentou Tobias seguidamente: são citações e alusões. Texto da «Ψηφιακή Πατρολογία» (Univ. do Egeu) da PG, domínio público; as marcas numéricas («5.118», «29.395») são páginas/colunas da edição; hifens e espaços no meio de palavras são da digitação. '
               'O capítulo é atribuído pelo conteúdo e pode estar errado; muito do que se acha (esmola que livra da morte, regra de ouro negativa, anjos, Raphael nas listas de arcanjos de Enoque) tem paralelos em Pr 10,2; 11,4; Eclo 3,30; 29,12; Mt 7,12; Lc 6,31; Ap 8,2 (ver _pistas-gregos-paralelos.md). Numeração: a nossa tradução segue o grego longo, com os versículos da Nova Vulgata.')
MAXB = 30


def varrer(fontes, grupo, prefixo, AUT, VOL, nota=None, ed_extra='', url_extra=''):
    """fontes: [(texto, autor_chave, titulo, url)]. Grava <prefixo>-<autor>-passagens.md em cada capítulo (as pistas ficam por conta do script). Devolve (arquivos, caps, tem{cap:set(autor)})."""
    ARQ, A_HITS = {}, []
    for t, aut, tit, url in fontes:
        por = extrair(t, REGRAS_TB)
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
        campos = {'Autor': AUT[aut], 'Obra': '; '.join(titulos), 'Passagem': f'Tb {cap} (passagens que citam ou recordam o livro; capítulo atribuído por palavra-chave ou citação da LXX, a conferir; numeração da nossa tradução = Nova Vulgata)',
                  'Edição': f'PG {VOL[aut]} (marcas «NN.xxx» no texto = coluna)' + ed_extra, 'Fonte': ' | '.join(urls) + url_extra,
                  'Cobre': f'só {len(corpo)} trecho(s) em que as obras citam ou recordam este capítulo{extra} (janelas em volta da palavra-chave ou da citação da LXX; não é comentário contínuo)',
                  'Oriental': 'sim', 'Língua': 'grc'}
        C.gravar(cap, f'{prefixo}-{slug(aut)}-passagens', f'{AUT[aut].split(" (")[0]}: passagens sobre Tobias', campos, '\n\n'.join(corpo), nota or NOTA_PADRAO)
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


# ---------------------------------------------------------------- roteiro comum dos scripts tb-gregos-<autor>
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
