"""Padres gregos que tocam em II Crônicas de passagem: trechos achados por palavra-chave e por citação da LXX (Salomão em Gabaon e o pedido de sabedoria; a oração da dedicação, «o céu dos céus não te contém»; a rainha de Sabá;
Roboão e os conselheiros jovens; Sesac; Abias; Asa e o médico; Azarias filho de Obed; Josafá e Micaías; Jeú; a oração de Josafá («não sabemos o que fazer»); Joiada e Joás; o apedrejamento de Zacarias; Ozias e a lepra; Acaz e Oded;
Ezequias, a Páscoa e Senaqueribe; Manassés cativo e a Oração de Manassés; Josias, o livro da Lei e Jeremias lamentando; os setenta anos e Ciro), por capítulo (NV = LXX).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 2cr-gregos-padres.py

Obras (PDFs da «Ψηφιακή Πατρολογία», khazarzar fora do ar em 12/2026; cópias do Wayback Machine de 2024): as mesmas de 2cr-gregos-padres.py, já extraídas em pesquisa/cache/2samuel/g-*.pdf.txt (Basílio, Nissa, Atanásio,
Pseudo-Atanásio, Nazianzo) e, para Crisóstomo, as 29 obras pequenas de cache/1reis/cris1-*.pdf.txt. Motor em _2cronicas_gregos.py (REGRAS_2CR). MÉTODO: (1) janelas de ~1400 caracteres em volta de cada
ocorrência de palavra-chave (texto sem acentos, minúsculo), fundidas se próximas, atribuídas ao capítulo pelo contexto (sem contexto que decida, descartada); (2) citações da LXX de 2 Paralipômenos: grupos de >=6
quatro-gramas distintos (C.pontuar) numa região de <=40 palavras, sempre do mesmo capítulo (2 Cr 1–36 é em boa parte igual a 3–4 Reinos e Is 36–39: o trecho pode ser de lá; ver _pistas-gregos-paralelos.md); (3) Pseudo-Atanásio,
Synopsis scripturae sacrae: o resumo do «Βιβλίον ια'» (Παραλιπόμεναι α' καὶ β'), de onde saem a frase sobre o 2.º livro (cap. 1) e as fontes proféticas de cada reinado (caps. 9, 12, 13, 16, 20, 24–28, 32, 33, 35, 36).
Aproximado: a janela é do trecho encontrado; ler o contexto no PDF antes de citar.
"""
import os, re, sys, unicodedata, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2cronicas_gregos as G, _2cronicas_comum as C

B = 'http://web.archive.org/web/2024id_/http://khazarzar.skeptik.net/pgm/PG_Migne/'
NOTA = ('Trechos de máquina: a janela em volta de cada ocorrência (entre «[…]» quando o corte é no meio da frase). Texto da «Ψηφιακή Πατρολογία» (Univ. do Egeu) da PG, domínio público; as marcas '
        'numéricas («5.118», «29.395») são páginas/colunas da edição; hifens e espaços no meio de palavras são da digitação. O contexto completo está no PDF citado em Fonte. Muito de 2 Cr é paralelo de 3–4 Reinos e Is 36–39: '
        'o Padre pode estar citando o paralelo (ver _pistas-gregos-paralelos.md); ler como paralelo, não como comentário de Crônicas, quando o trecho for de Reis.')
PASTAS = {'Basílio': 'Basilius Caesariensis_PG 29-32', 'Nissa': 'Gregory of Nyssa_PG 44-46', 'Atanásio': 'Athanasius the Great of Alexandria_ PG 25-28', 'Nazianzo': 'Gregory of Nazianzus_PG 35-38',
          'Crisóstomo': 'John Chrysostom_PG 47-64'}
AUT = {'Basílio': 'São Basílio de Cesareia (c. 330–379)', 'Nissa': 'São Gregório de Nissa (c. 335–c. 395)', 'Atanásio': 'Santo Atanásio de Alexandria (c. 296–373)',
       'PsAtanásio': 'Pseudo-Atanásio (obra atribuída a Santo Atanásio, de autoria incerta)', 'Nazianzo': 'São Gregório de Nazianzo (329–390)', 'Crisóstomo': 'São João Crisóstomo (c. 349–407; obras atribuídas: conferir)'}
VOL = {'Basílio': '29–32', 'Nissa': '44–46', 'Atanásio': '25–28', 'PsAtanásio': '28', 'Nazianzo': '35–38', 'Crisóstomo': '47–64'}
# (arquivo sem «g-»/«.pdf.txt», autor, título)
G_OBRAS = [('homiliae-super-psalmos', 'Basílio', 'Homiliae super Psalmos'), ('homilia-in-psalmum-xxxvii-1', 'Basílio', 'Homilia in Psalmum XXXVII (atribuída)'),
           ('homilia-dicta-tempore-famis-et-siccitatis', 'Basílio', 'Homilia dicta tempore famis et siccitatis'), ('homilia-in-illud-attende-tibi-ipsi', 'Basílio', 'Homilia in illud Attende tibi ipsi'),
           ('homilia-adversus-eos-qui-irascuntur', 'Basílio', 'Homilia adversus eos qui irascuntur'), ('homilia-de-gratiarum-actione', 'Basílio', 'Homilia de gratiarum actione'),
           ('homilia-de-invidia', 'Basílio', 'Homilia de invidia'), ('homilia-de-misericordia-et-judicio', 'Basílio', 'Homilia de misericordia et judicio'), ('homilia-de-paenitentia', 'Basílio', 'Homilia de paenitentia'),
           ('homilia-in-psalmum-cxv', 'Basílio', 'Homilia in Psalmum CXV'), ('homilia-in-psalmum-cxxii', 'Basílio', 'Homilia in Psalmum CXXII'), ('in-psalmum-xxviii', 'Basílio', 'Homilia in Psalmum XXVIII'),
           ('in-inscriptiones-psalmorum', 'Nissa', 'In inscriptiones Psalmorum'), ('de-vita-mosis', 'Nissa', 'De vita Moysis'), ('de-pauperum-amore', 'Nissa', 'De pauperum amore'),
           ('de-perfectione-christiana-ad-olympium-monachum', 'Nissa', 'De perfectione christiana ad Olympium monachum'), ('in-sanctum-pascha', 'Nissa', 'In sanctum Pascha'), ('in-sancta-lumina', 'Nissa', 'In sancta lumina'),
           ('de-pace-i', 'Nissa', 'De pace I'), ('de-pace-iii', 'Nissa', 'De pace III'), ('de-pythonissa-ad-theodosium-episcopum', 'Nissa', 'De pythonissa ad Theodosium episcopum'),
           ('expositiones-in-psalmos', 'Atanásio', 'Expositiones in Psalmos'), ('epistula-ad-marcellinum-de-interpretatione-psalmorum', 'Atanásio', 'Epistula ad Marcellinum'),
           ('orationes-contra-arianos', 'Atanásio', 'Orationes contra Arianos'), ('apologia-ad-constantium-imperatorem', 'Atanásio', 'Apologia ad Constantium'), ('apologia-de-fuga-sua', 'Atanásio', 'Apologia de fuga sua'),
           ('epistula-festalis-xxxix', 'Atanásio', 'Epistula festalis 39'), ('quaestiones-in-scripturam-sacram', 'PsAtanásio', 'Quaestiones in Scripturam sacram'), ('quaestiones-aliae', 'PsAtanásio', 'Quaestiones aliae'),
           ('doctrina-ad-antiochum-ducem', 'PsAtanásio', 'Doctrina ad Antiochum ducem'), ('apologetica', 'Nazianzo', 'Oratio 2 (Apologetica de fuga sua)'),
           ('funebris-in-laudem-caesarii-fratris-oratio', 'Nazianzo', 'Oratio 7 (Funebris in laudem Caesarii fratris)'), ('funebris-oratio-in-laudem-basilii-magni-caesareae-in-cappado', 'Nazianzo', 'Oratio 43 (Funebris in laudem Basilii)'),
           ('contra-julianum-imperatorem-i', 'Nazianzo', 'Oratio 4 (Contra Julianum I)'), ('de-moderatione-in-disputando', 'Nazianzo', 'Oratio 32 (De moderatione in disputando)'),
           ('in-laudem-heronis-philosophi-1', 'Nazianzo', 'Oratio 25 (In laudem Heronis philosophi)')]
CRIS = ['De siccitate', 'De pseudoprophetis', 'De prophetiarum obscuritate', 'De jejunio et eleemosyna', 'De eleemosyna', 'De eleemosyna_-', 'De eleemosyna_-_-', 'De eleemosyna_-_', 'De eleemosyna_', 'De Lazaro',
        'De Lazaro et divite', 'In Lazarum i', 'In Lazarum ii', 'In Lazarum iii', 'De patientia sermo 1', 'De patientia sermo 2', 'De Maccabeis', 'Comparatio regis et monachi', 'De perfecta caritate',
        'In illud Attendite ne eleemosynam vestram faciatis coram hom', 'Ad viduam juniorem', 'In illud Vidua eligatur', 'De futurae vitae deliciis', 'De profectu evangelii', 'In natale sancti Joannis prophetae',
        'De Davide et Saule', 'In illud Vidi dominum', 'De patientia et de consummatione huius saeculi', 'In filium viduae']


fontes = []  # (txt, aut, titulo, url, wb)
for arq, aut, tit in G_OBRAS:
    p = os.path.join(C.CACHES_OUTROS[3], f'g-{arq}.pdf.txt')
    if os.path.exists(p):
        fontes.append((C.ler(p), aut, tit, C.KHAZARZAR + up.quote(PASTAS.get(aut, PASTAS.get('Atanásio'))) + '/ (obra «' + tit + '»)', ''))
for n in CRIS:
    nome = 'cris1-' + re.sub(r'\W+', '-', n) + '.pdf.txt'
    p = os.path.join(C.CACHES_OUTROS[2], nome)
    if os.path.exists(p):
        fontes.append((C.ler(p), 'Crisóstomo', n, C.khazarzar_url(PASTAS['Crisóstomo'], n + '.pdf'), B + up.quote(PASTAS['Crisóstomo']) + '/' + up.quote(n + '.pdf')))
print(len(fontes), 'obras')
ARQ = {}  # (autor, cap) -> [(titulo, url, wb, blocos)]
for t, aut, tit, url, wb in fontes:
    por = G.extrair(t, G.REGRAS_2CR)
    tot = 0
    for cap in sorted(por):
        if cap not in C.CAPS:
            continue
        blocos = G.blocos_de(t, tit, por, cap)
        ARQ.setdefault((aut, cap), []).append((tit, url, wb, blocos))
        tot += len(blocos)
    print(f'{aut:10s} {tit[:55]:55s} {tot} trechos', {c: len(v) for c, v in sorted(por.items())})

# ---- Pseudo-Atanásio, Synopsis scripturae sacrae: o «Βιβλίον ια'», Παραλιπόμεναι α' καὶ β'
SYN = os.path.join(C.CACHES_OUTROS[3], 'g-synopsis-scripturae-sacrae.pdf.txt')
SYN_URL = C.khazarzar_url(PASTAS['Atanásio'], 'Synopsis scripturae sacrae.pdf')
t = unicodedata.normalize('NFC', re.sub(r'\s+', ' ', G.FOOT.sub('', C.ler(SYN))))
rx = lambda s: r'\s*'.join(re.escape(c) for c in unicodedata.normalize('NFC', s) if not c.isspace())
m0 = re.compile(rx('Βιβλίον ιαʹ, Παραλιπόμεναι')).search(t)
m1 = re.compile(rx('Βιβλίον ιβʹ, Ἔσδρας')).search(t, m0.end())
assert m0 and m1
sec = t[m0.start():m1.start()]
mf = re.compile(rx('Ἐν δὲ τῷ πρώτῳ βιβλίῳ γενεαλογία')).search(sec) or re.compile(rx('Ἔστι δὲ ἐν μὲν τῷ')).search(sec)
msrc = re.compile(rx('τὰ περὶ τοῦ ∆αβὶδ ἔγραψε')).search(sec) or re.compile(rx('τὰ περὶ τοῦ Δαβὶδ ἔγραψε')).search(sec)
assert msrc, 'âncora das fontes'
ROT = {'Σολομῶντος': (9, 'as fontes proféticas do reinado de Salomão (Natã e Aías; 2 Cr 9,29)'), 'Ἱεροβοὰμ': (12, 'as fontes do reinado de Roboão (Semaías e Ado; 2 Cr 12,15)'),
       'Ἀβιᾶ': (13, 'as fontes do reinado de Abias (o profeta Ado; 2 Cr 13,22)'), 'Ἀσᾶ': (16, 'as fontes do reinado de Asa (2 Cr 16,11)'), 'Ἰωσαφὰτ': (20, 'as fontes do reinado de Josafá (Jeú filho de Hanani; 2 Cr 20,34)'),
       'Ἰωᾶς': (24, 'as fontes do reinado de Joás (2 Cr 24,27)'), 'Ἀμεσία': (25, 'as fontes do reinado de Amasias (2 Cr 25,26)'), 'Ὀζίου': (26, 'as fontes do reinado de Ozias (o profeta Isaías; 2 Cr 26,22)'),
       'Ἰωάθαμ': (27, 'as fontes do reinado de Joatão (2 Cr 27,7)'), 'Ἀχὰζ': (28, 'as fontes do reinado de Acaz (2 Cr 28,26)'), 'Ἐζεκίου': (32, 'as fontes do reinado de Ezequias (a visão de Isaías; 2 Cr 32,32)'),
       'Μανασσῆ': (33, 'as fontes do reinado de Manassés (o «Λόγος τῶν ὁρώντων»; 2 Cr 33,18-19)'), 'Ἰωσίου': (35, 'as fontes do reinado de Josias (2 Cr 35,27)'), 'Ἰωακεὶμ': (36, 'as fontes do reinado de Joaquim (2 Cr 36,8)')}
SIN = [([1], 'o título do livro e o conteúdo do 2.º livro (as ações dos reis; II Par.)', sec[:sec.find('Εἴρηται')].strip())]
for m in re.finditer(r'τὰ περὶ (\S+)(.*?)(?=· τὰ περὶ|$)', sec[msrc.start():]):
    nome = unicodedata.normalize('NFC', m.group(1).strip(',·;. '))
    chave = next((k for k in ROT if nome.startswith(unicodedata.normalize('NFC', k))), None)
    if chave:
        SIN.append(([ROT[chave][0]], ROT[chave][1], m.group(0).strip()))
SYN_CAP = {}
for caps, rot, tx in SIN:
    for cap in caps:
        SYN_CAP.setdefault(cap, []).append((rot, tx))
for cap, itens in sorted(SYN_CAP.items()):
    campos = {'Autor': AUT['PsAtanásio'], 'Obra': "Synopsis scripturae sacrae (Σύνοψις τῆς θείας Γραφῆς), Βιβλίον ιαʹ: Παραλιπόμεναι αʹ καὶ βʹ", 'Passagem': f'2 Cr {cap}: ' + '; '.join(r for r, _ in itens),
              'Edição': 'PG 28, ~328–329 (marcas «28.329» no texto)', 'Fonte': SYN_URL + ' (fora do ar em 12/2026; cópia do Wayback Machine: ' + B + up.quote(PASTAS['Atanásio']) + '/' + up.quote('Synopsis scripturae sacrae.pdf') + ')',
              'Cobre': 'o resumo do livro (síntese de poucas linhas, não comentário)', 'Oriental': 'sim', 'Língua': 'grc'}
    C.gravar(cap, 'pseudo-atanasio-synopsis-paralipomena', 'Pseudo-Atanásio, Synopsis scripturae sacrae: os Paralipômenos (resumo)', campos,
             '\n\n'.join(f'**[{r}]**\n\n{tx}' for r, tx in itens), NOTA)
    print(f'2 Cr {cap}: Synopsis ({len(itens)})')

# ---- gravação dos trechos
GR = 'gregos-padres'
n = 0
tem = {}
ARQUIVOS = []
for (aut, cap), obras in sorted(ARQ.items(), key=lambda x: (x[0][1], x[0][0])):
    corpo, titulos, urls = [], [], []
    for tit, url, wb, blocos in obras:
        titulos.append(tit)
        urls.append(url + (f' (cópia do Wayback: {wb})' if wb else ''))
        corpo += blocos
    nb = len(corpo)
    campos = {'Autor': AUT[aut], 'Obra': '; '.join(titulos), 'Passagem': f'2 Cr {cap} (trechos que citam ou recordam o episódio; achados por palavra-chave ou citação da LXX)',
              'Edição': f'PG {VOL[aut]} (marcas «NN.xxx» no texto = coluna)', 'Fonte': ' | '.join(urls) + ' (domínio fora do ar em 12/2026; ver as cópias do Wayback Machine na pasta ' + B + up.quote(PASTAS.get(aut, PASTAS['Atanásio'])) + '/)',
              'Cobre': f'só {nb} trecho(s) em que as obras citam ou recordam este capítulo (janelas em volta da palavra-chave ou da citação da LXX; não é comentário contínuo)', 'Oriental': 'sim', 'Língua': 'grc'}
    C.gravar(cap, f'padres-{G.slug(aut)}-passagens', f'{AUT[aut].split(" (")[0]}: passagens sobre II Crônicas', campos, '\n\n'.join(corpo), NOTA)
    tem.setdefault(cap, set()).add(aut)
    ARQUIVOS.append(f'{cap:03d}/base/padres-{G.slug(aut)}-passagens.md')
    n += 1
print(n, 'arquivos de passagens')
for cap in C.CAPS:
    falt = [a for a in ('Basílio', 'Nissa', 'Atanásio', 'Nazianzo', 'Crisóstomo') if a not in tem.get(cap, set())]
    if falt:
        C.ausente(cap, GR, 'Varridos por palavra-chave e por citação da LXX, sem trecho que trate deste capítulo: ' + ', '.join(falt) + ' (as obras varridas são as das homilias sobre Salmos, esmola, paciência, os discursos, as Orationes contra Arianos etc.; não é comentário contínuo).')
C.pista(6, GR, 'A oração de Salomão (2 Cr 6; paralelo 1 Rs 8): «o céu e o céu dos céus não te contêm» e «ouve do céu»: Crisóstomo, Hom. in Ps. 4 e 41 e Basílio, Hom. in Ps. 28 (PG 29–30, 55): não varridos além das obras listadas; ver a base de 1 Reis 8.')
C.pista(9, GR, 'A rainha de Sabá (2 Cr 9; paralelo 1 Rs 10 e Mt 12,42): Crisóstomo, In Mt. hom. 43 (PG 57), Cirilo de Alexandria e Orígenes, In Cant.: não varridos além das obras listadas; ver a base de 1 Reis 10.')
C.pista(16, GR, 'Asa que «não buscou o Senhor, mas os médicos» (2 Cr 16,12): Basílio, Regulae fusius tractatae 55 (PG 31, sobre a medicina) e Crisóstomo, In 1 Tim. e In Mt.: não varridos; indicação de memória, a conferir.')
C.pista(20, GR, 'A oração de Josafá («não sabemos o que fazer, mas os nossos olhos estão em ti», 2 Cr 20,12): Crisóstomo e Basílio a citam; não varridos além das obras listadas (indicação de memória, a conferir).')
C.pista(24, GR, 'O apedrejamento de Zacarias, filho de Joiada, no átrio (2 Cr 24,20-22; Mt 23,35): Orígenes, In Mt. 10,18 (PG 13), Crisóstomo, In Mt. hom. 74 (PG 58), Basílio, Hom. de ieiunio?, Teodoreto, Cirilo de Alexandria: não varridos; o Zacarias de Mt 23 é questão de identidade. Indicação de memória, a conferir.')
C.pista(26, GR, 'Ozias e a lepra por querer o incenso (2 Cr 26,16-21): Crisóstomo (De Davide et Saule?), Cirilo de Alexandria (Glaphyra in Num.) e Basílio, Hom. in Ps. 33: não varridos além das obras listadas; ver a base de 2 Reis 15.')
C.pista(30, GR, 'A grande Páscoa de Ezequias (2 Cr 30): Crisóstomo, Hom. in Pascha e Cirilo de Alexandria, Glaphyra in Exodum: não varridos (indicação de memória, a conferir).')
C.pista(32, GR, 'Ezequias, Senaqueribe e a doença (2 Cr 32; paralelo 2 Rs 18–20 e Is 36–39): Crisóstomo, In Isaiam; Basílio, In Isaiam; Cirilo de Alexandria, In Isaiam (PG 70) e Teodoreto, In Isaiam: não varridos; ver a base de 2 Reis 18–20.')
C.pista(33, GR, 'Manassés cativo e convertido (2 Cr 33,11-13) e a Oração de Manassés (LXX, Odes; Constituições Apostólicas II,22): Crisóstomo, De paenitentia hom. 2 e In Ps. 50; Cirilo, Hom. in Lc.: não varridos além das obras listadas (indicação de memória, a conferir).')
C.pista(35, GR, 'Josias e a Páscoa; Jeremias que lamenta por Josias (2 Cr 35,25): Jerônimo, Hipólito e Crisóstomo, In Zachariam?: não varridos; ver a base de 2 Reis 23.')
C.pista(36, GR, 'O cativeiro, os setenta anos e o edito de Ciro (2 Cr 36,21-23; Jr 25,11; Esd 1): Crisóstomo e Teodoreto In Ier.; Orígenes, Hom. in Ier.: não varridos (indicação de memória, a conferir).')
C.gravar_extras(GR)
C.finalizar()
G.registrar('2cr-gregos-padres', 'Padres gregos por palavra-chave e LXX (Basílio, Nissa, Atanásio, Ps.-Atanásio, Nazianzo, Crisóstomo) + Synopsis', sorted(set(c for (_a, c) in ARQ) | set(SYN_CAP)), ARQUIVOS,
            'janelas aproximadas; muito de 2 Cr é paralelo de 2 Sm/1 Rs e os trechos podem ser de lá')
