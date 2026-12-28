"""Eclesiástico: sinopses pseudo-Atanásio (PG 28, 376–384) e pseudo-Crisóstomo (PG 56, 375–376), seção do Sirácida, cortada por capítulo pelo
conteúdo da recapitulação (paráfrase em tópicos: o capítulo não se mede por C.pontuar; marcas postas à mão). A ordem das sinopses é a grega
(30,25–36,16a trocados): por isso os capítulos 31–36 não vêm em sequência.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/eo-gregos-sinopses.py"""
import os, sys, re, unicodedata, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastico_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eo-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)


def plano(s):  # sem acentos, 1 caractere por caractere
    return ''.join(unicodedata.normalize('NFD', c)[0] for c in s).lower()


# (capítulo, começo do trecho), na ordem do texto
ATA = [(2, 'περι πειρασμων και υπομονης'), (3, 'περι τιμης της εις τους γονεις'), (4, 'και ελεημονος'), (5, 'περι του μη δειν δεδεσθαι'), (6, 'περι φιληδονου'),
       (7, 'περι του μη κακο'), (8, 'και περι του μη παροραν διηγημα'), (9, 'εξ οσων γινεται'), (10, 'και κριτου διδασκαλου'), (11, 'οτι μικρον εν πετεινοις'),
       (12, 'περι του μη γνησιαζειν'), (13, 'περι του μη κοινωνειν υπερηφανοις'), (14, 'περι μικρολογων'), (15, 'περι αυτεξουσιου'), (16, 'οτι κρεισσον απαιδα'),
       (17, 'περι της του ανθρωπου πλα'), (18, 'περι επιεικους αποκρι'), (19, 'περι του μη ασωτευεσθαι'), (20, 'περι σοφιας της δια'), (22, 'περι θυγατρος θρασειας'),
       (23, 'περι παι ?δειας, και του μη αιτεισθαι'), (24, 'προφητεια περι'), (25, 'περι των δεκα μακαρισμων'), (26, 'περι πλημμελειας εμπορου'), (27, 'περι των αποκαλυπτοντων'),
       (28, 'περι ανθρωπου θυμωδους'), (29, 'περι του δανι'), (30, 'περι του μη επιστροφη'), (33, 'περι διδασκαλιας χρηματων'), (34, 'περι ενυπνιων'), (31, 'οτι τρυφης'),
       (32, 'περι επαιρομε'), (33, 'περι διαθηκης θεου'), (36, 'τισι δει κοινωνειν'), (37, 'οποιους δει φιλους'), (38, 'περι του τιμαν τους ιατρους'),
       (39, 'περι φυλακης ψυχης ανθρωπου'), (40, 'οτι ασχολια'), (41, 'περι θανατου πικρου'), (42, 'περι ων ου δει αισχυνεσθαι'), (43, 'περι ηλιου'), (44, 'επιλογος περι ενωχ'),
       (45, 'μωυσεως, και ων'), (46, 'οτι ιησους ναυη'), (47, 'τα περι ναθαν'), (48, 'τα περι ηλιου του'), (49, 'ως ιωσιας'), (50, 'οτι σιμων'), (51, 'περι της προσευχης ιησου')]
CRI = [(2, 'περι πειρασμων'), (3, 'περι τιμης της εις τους γονεις'), (4, 'περι ελεημοσυνης και ορφανων'), (5, 'περι του μη δειν δεδοσθαι'), (6, 'περι φιλων δοκιμασιας'),
       (7, 'περι του μη αμαρτανειν'), (8, 'περι του μη μαχεσθαι'), (9, 'περι σωφροσυνης'), (10, 'περι κριτου συνετου'), (11, 'περι του μη ακριτως'),
       (12, 'περι του φυλαττεσθαι'), (13, 'περι της των πλουσιων'), (14, 'περι μικρολογων'), (15, 'περι του αυτεξουσιου'), (16, 'περι του απαιδα'),
       (17, 'περι της του ανθρωπου πλασεως'), (19, 'περι του μη ασωτευεσθαι'), (20, 'περι αφρονος αισχυνης'), (21, 'περι του μετανοειν'), (22, 'περι θυγατρος'),
       (23, 'περι του κατανυττεσθαι'), (25, 'περι γυναικος πονηρας'), (26, 'περι εμπορων'), (27, 'περι εκλαλουντων'), (28, 'περι του αφιεναι'), (29, 'περι του δανειζειν'),
       (30, 'περι του επιστροφως'), (33, 'περι οικετων, περι αλογων'), (34, 'περι ενυπνιων'), (31, 'περι φιλαργυριας'), (33, 'οτι η μεν κατασκευη'), (38, 'περι ιατρειας'),
       (39, 'περι του δειν τω νομω'), (40, 'περι της ανθρωπινης φυσεως'), (42, 'περι των του θεου εργων\\. συνοψις')]

OBRAS = [('ps-atanasio-sinopse', 'Pseudo-Atanásio (séc. V–VI?)', 'PG 28, 376–384', 'https://khazarzar.skeptik.net/pgm/PG_Migne/Athanasius%20the%20Great%20of%20Alexandria_%20PG%2025-28/',
          'cache/cantico/ath-synopsis.pdf.txt', 'βιβλιον σοφιας ιησου', 'αρκτεον δε', ATA),
         ('ps-crisostomo-sinopse', 'Pseudo-Crisóstomo (séc. VI?)', 'PG 56, 375–376', 'https://khazarzar.skeptik.net/pgm/PG_Migne/John%20Chrysostom_PG%2047-64/Synopsis%20scripturae%20sacrae.pdf',
          'cache/sabedoria/crys-synopsis.pdf.txt', 'συνοψις του σιραχ', 'συνοψις των τω προφητη ησαια', CRI)]
arqs, caps = 0, set()
for slug, autor, ed, url, fonte, ini, fim, marcas in OBRAS:
    t = G.limpo(C.ler(os.path.join(C.RAIZ, fonte)))
    t = re.sub(r' \d{1,4} (?=\D)', ' ', t)  # números de página do PDF no meio do texto
    p = plano(t)
    a = p.index(ini)
    b = p.index(fim, a + 200)
    s, ps = t[a:b].strip(), p[a:b].strip()
    cortes = [(1, 0)]
    for cap, rx in marcas:
        if rx.endswith('συνοψις'):
            rx = rx.split('\\.')[0]
            ms = list(re.finditer(rx, ps))
            m = ms[-1] if ms and ms[-1].start() > cortes[-1][1] else None
        else:
            m = re.compile(rx).search(ps, cortes[-1][1] + 1)
        if not m:
            print('  marca não achada', slug, cap, rx)
            continue
        cortes.append((cap, m.start()))
    por = {}
    for k, (cap, i) in enumerate(cortes):
        j = cortes[k + 1][1] if k + 1 < len(cortes) else len(s)
        por.setdefault(cap, []).append(s[i:j].strip())
    for cap, tr in por.items():
        C.gravar(cap, slug, f'{autor}, Synopsis Scripturae sacrae: Eclesiástico {cap}',
                 G.campos(autor, 'Synopsis Scripturae sacrae', f'resumo de Eclo {cap}', ed, url, 'o resumo deste capítulo' + (' e a apresentação do livro' if cap == 1 else '')), '\n\n'.join(tr),
                 nota='Sinopse atribuída (obra espúria; edição da PG). Paráfrase do livro em tópicos, na ordem do texto grego (30,25–36,16a trocados); o corte por capítulo é pelo '
                      'conteúdo, feito à mão, aproximado nas fronteiras.')
        arqs += 1; caps.add(cap)
    falta = [c for c in C.CAPS if c not in por]
    for c in falta:
        C.ausente(c, 'gregos-sinopses', f'{autor}, *Synopsis Scripturae sacrae* ({ed}): a sinopse não traz tópico reconhecível deste capítulo.')
    print(slug, len(por), 'caps; sem tópico:', falta, {c: sum(map(len, v)) for c, v in por.items()})
C.gravar_extras('gregos-sinopses'); C.finalizar()
G.registrar('eo-gregos-sinopses', 'Sinopses pseudo-Atanásio e pseudo-Crisóstomo (seção do Sirácida)', caps, arqs, 'corte por conteúdo, fronteiras aproximadas')
