"""Sabedoria: sinopses pseudo-Atanásio (PG 28) e pseudo-Crisóstomo (PG 56), seção «Sofia de Salomão», cortada por capítulo
pelo conteúdo da recapitulação (paráfrase: o capítulo não se mede por C.pontuar; conferido à mão).

    python3 -I -X utf8 pesquisa/ferramentas/base/sb-gregos-sinopses.py"""
import os, sys, re, unicodedata, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _sabedoria_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sb-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)


def plano(s):  # sem acentos, 1 caractere por caractere
    return ''.join(unicodedata.normalize('NFD', c)[0] for c in s).lower()


# (capítulo, começo do trecho)
MARCAS = [(2, 'ποθεν οι'), (3, 'οτι τινες εσονται'), (4, 'οτι ουδε'), (5, 'καταβληθησονται|καμεγαλη|και μεγαλη κρισει'), (6, 'προτροπ\\w+ τοις αρχουσι'),
          (7, 'οτι καγω'), (8, 'την( \\d\\d\\.\\d+)? σοφιαν,?»? «?φησι'), (9, 'ωστε μοι δοθηναι'), (10, 'περι των εργων της σοφιας'), (11, 'και εκ πετρας'),
          (12, 'ως τοις \\S+ εθνεσιν'), (13, 'κατα στοιχειολ'), (14, 'οτι (εστι )?(και )?σωτηρια δια ξυλου|οτι εστι σωτηρια'), (15, 'περι του κεραμεως'),
          (16, 'οτι ευηργετησεν'), (17, 'οτι τοις αιγυπτιοις επεμψε'), (18, '(\\d\\d\\.\\d+ )?τοις δε οσιοις'), (19, 'επι δε θανατω αιγυπτιων')]

OBRAS = [('ps-atanasio-sinopse', 'Pseudo-Atanásio (séc. V–VI?)', 'Synopsis Scripturae sacrae', 'PG 28, 373–376',
          'https://khazarzar.skeptik.net/pgm/PG_Migne/Athanasius%20the%20Great%20of%20Alexandria_%20PG%2025-28/', ['cache/cantico/ath-synopsis.pdf.txt'], 'βιβλιον σοφιας σολομων', 'βιβλιον σοφιας ιησου'),
         ('ps-crisostomo-sinopse', 'Pseudo-Crisóstomo (séc. VI?)', 'Synopsis Scripturae sacrae', 'PG 56, 369–370',
          'https://khazarzar.skeptik.net/pgm/PG_Migne/John%20Chrysostom_PG%2047-64/Synopsis%20scripturae%20sacrae.pdf', ['cache/sabedoria/crys-synopsis.pdf.txt'], 'σοφια σολομωντος. σοφια σολομωντος καλειται', 'παροιμιαι\\s+σολομωντος')]
arqs, caps = 0, set()
for slug, autor, obra, ed, url, fontes, ini, fim in OBRAS:
    t = G.limpo(C.ler(os.path.join(C.RAIZ, fontes[0])))
    t = re.sub(r' \d{1,2} (?=συμβεβληται|οφεων, αιλουρων)', ' ', t)
    p = plano(t)
    a = re.search(ini, p).start()
    b = re.compile(fim).search(p, a + 400).start()
    s, ps = t[a:b].strip(), p[a:b].strip()
    cortes = [(1, 0)]
    for cap, rx in MARCAS:
        m = re.compile(rx).search(ps, cortes[-1][1] + 1)
        if not m:
            print('  marca não achada', slug, cap)
            continue
        cortes.append((cap, m.start()))
    for k, (cap, i) in enumerate(cortes):
        j = cortes[k + 1][1] if k + 1 < len(cortes) else len(s)
        corpo = s[i:j].strip()
        print(cap, len(corpo), corpo[:70])
        C.gravar(cap, slug, f'{autor}, {obra}: Sabedoria {cap}', G.campos(autor, obra, f'resumo de Sb {cap}', ed, url, 'o resumo deste capítulo' + (' e a apresentação do livro' if cap == 1 else '')), corpo,
                 nota='Sinopse atribuída (obra espúria; edição da PG). Paráfrase do livro em tópicos; o corte por capítulo é pelo conteúdo, aproximado nas fronteiras. A apresentação geral do livro está no cap. 1.')
        arqs += 1; caps.add(cap)
C.finalizar()
G.registrar('sb-gregos-sinopses', 'Sinopses pseudo-Atanásio e pseudo-Crisóstomo (seção da Sabedoria)', caps, arqs, 'corte por conteúdo, fronteiras aproximadas')
