"""Padres gregos que tocam em I Crônicas de passagem: trechos achados por palavra-chave e por citação da LXX (Davi e a arca: Oza e Obed-Edom; Micol e a dança; o recenseamento e Ornã; o templo que Davi
prepara e Salomão constrói; a oração de Davi 29,10-19 e «peregrinos»; Jabes 4,9-10; Asaf/Hemã/Jedutun), por capítulo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 1cr-gregos-padres.py

Obras (PDFs da «Ψηφιακή Πατρολογία», khazarzar fora do ar em 12/2026; cópias do Wayback Machine de 2024): as mesmas de 2rs-gregos-padres.py, já extraídas em pesquisa/cache/2samuel/g-*.pdf.txt (Basílio, Nissa, Atanásio,
Pseudo-Atanásio, Nazianzo) e, para Crisóstomo, as 29 obras pequenas de cache/1reis/cris1-*.pdf.txt. Motor em _1cronicas_gregos.py (REGRAS_1CR). MÉTODO: (1) janelas de ~1400 caracteres em volta de cada
ocorrência de palavra-chave (texto sem acentos, minúsculo), fundidas se próximas, atribuídas ao capítulo pelo contexto (sem contexto que decida, descartada); (2) citações da LXX de 1 Paralipômenos: grupos de >=6
quatro-gramas distintos (C.pontuar) numa região de <=40 palavras, sempre do mesmo capítulo (muito de 1 Cr é igual a 2 Sm e 3 Rs: o trecho pode ser de lá; ver _pistas-gregos-paralelos.md); (3) Pseudo-Atanásio,
Synopsis scripturae sacrae: o resumo do «Βιβλίον ια'» (Παραλιπόμεναι α' καὶ β'). Aproximado: a janela é do trecho encontrado; ler o contexto no PDF antes de citar.
"""
import os, re, sys, unicodedata, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1cronicas_gregos as G, _1cronicas_comum as C

B = 'http://web.archive.org/web/2024id_/http://khazarzar.skeptik.net/pgm/PG_Migne/'
NOTA = ('Trechos de máquina: a janela em volta de cada ocorrência (entre «[…]» quando o corte é no meio da frase). Texto da «Ψηφιακή Πατρολογία» (Univ. do Egeu) da PG, domínio público; as marcas '
        'numéricas («5.118», «29.395») são páginas/colunas da edição; hifens e espaços no meio de palavras são da digitação. O contexto completo está no PDF citado em Fonte. Nos caps. 16 e 25 os achados de Basílio, Nissa e Atanásio são exegese de Salmos (o cântico de 1 Cr 16,8-36 repete Sl 104/95/105; Asaf, Hemã e Jedutun são títulos de salmos): ler como paralelo, não como comentário de Crônicas.')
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
    p = os.path.join(C.CACHES_OUTROS[2], f'g-{arq}.pdf.txt')
    if os.path.exists(p):
        fontes.append((C.ler(p), aut, tit, C.KHAZARZAR + up.quote(PASTAS.get(aut, PASTAS.get('Atanásio'))) + '/ (obra «' + tit + '»)', ''))
for n in CRIS:
    nome = 'cris1-' + re.sub(r'\W+', '-', n) + '.pdf.txt'
    p = os.path.join(C.CACHES_OUTROS[1], nome)
    if os.path.exists(p):
        fontes.append((C.ler(p), 'Crisóstomo', n, C.khazarzar_url(PASTAS['Crisóstomo'], n + '.pdf'), B + up.quote(PASTAS['Crisóstomo']) + '/' + up.quote(n + '.pdf')))
print(len(fontes), 'obras')
ARQ = {}  # (autor, cap) -> [(titulo, url, wb, blocos)]
for t, aut, tit, url, wb in fontes:
    por = G.extrair(t, G.REGRAS_1CR)
    tot = 0
    for cap in sorted(por):
        if cap not in C.CAPS:
            continue
        blocos = G.blocos_de(t, tit, por, cap)
        ARQ.setdefault((aut, cap), []).append((tit, url, wb, blocos))
        tot += len(blocos)
    print(f'{aut:10s} {tit[:55]:55s} {tot} trechos', {c: len(v) for c, v in sorted(por.items())})

# ---- Pseudo-Atanásio, Synopsis scripturae sacrae: o «Βιβλίον ια'», Παραλιπόμεναι α' καὶ β'
SYN = os.path.join(C.CACHES_OUTROS[2], 'g-synopsis-scripturae-sacrae.pdf.txt')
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
SIN = [([1], 'o título do livro e o conteúdo do 1.º livro (genealogia de todas as tribos de Adão até os reis; I Par.)', sec[:msrc.start()]),
       ([29], 'as fontes proféticas do reinado de Davi (Samuel, Natã e Gad; 1 Cr 29,29) e dos reis seguintes', sec[msrc.start():])]
SYN_CAP = {}
for caps, rot, tx in SIN:
    for cap in caps:
        SYN_CAP.setdefault(cap, []).append((rot, tx))
for cap, itens in sorted(SYN_CAP.items()):
    campos = {'Autor': AUT['PsAtanásio'], 'Obra': "Synopsis scripturae sacrae (Σύνοψις τῆς θείας Γραφῆς), Βιβλίον ιαʹ: Παραλιπόμεναι αʹ καὶ βʹ", 'Passagem': f'1 Cr {cap}: ' + '; '.join(r for r, _ in itens),
              'Edição': 'PG 28, ~328–329 (marcas «28.329» no texto)', 'Fonte': SYN_URL + ' (fora do ar em 12/2026; cópia do Wayback Machine: ' + B + up.quote(PASTAS['Atanásio']) + '/' + up.quote('Synopsis scripturae sacrae.pdf') + ')',
              'Cobre': 'o resumo do livro (síntese de poucas linhas, não comentário)', 'Oriental': 'sim', 'Língua': 'grc'}
    C.gravar(cap, 'pseudo-atanasio-synopsis-paralipomena', 'Pseudo-Atanásio, Synopsis scripturae sacrae: os Paralipômenos (resumo)', campos,
             '\n\n'.join(f'**[{r}]**\n\n{tx}' for r, tx in itens), NOTA)
    print(f'1 Cr {cap}: Synopsis ({len(itens)})')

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
    campos = {'Autor': AUT[aut], 'Obra': '; '.join(titulos), 'Passagem': f'1 Cr {cap} (trechos que citam ou recordam o episódio; achados por palavra-chave ou citação da LXX)',
              'Edição': f'PG {VOL[aut]} (marcas «NN.xxx» no texto = coluna)', 'Fonte': ' | '.join(urls) + ' (domínio fora do ar em 12/2026; ver as cópias do Wayback Machine na pasta ' + B + up.quote(PASTAS.get(aut, PASTAS['Atanásio'])) + '/)',
              'Cobre': f'só {nb} trecho(s) em que as obras citam ou recordam este capítulo (janelas em volta da palavra-chave ou da citação da LXX; não é comentário contínuo)', 'Oriental': 'sim', 'Língua': 'grc'}
    C.gravar(cap, f'padres-{G.slug(aut)}-passagens', f'{AUT[aut].split(" (")[0]}: passagens sobre I Crônicas', campos, '\n\n'.join(corpo), NOTA)
    tem.setdefault(cap, set()).add(aut)
    ARQUIVOS.append(f'{cap:03d}/base/padres-{G.slug(aut)}-passagens.md')
    n += 1
print(n, 'arquivos de passagens')
for cap in C.CAPS:
    falt = [a for a in ('Basílio', 'Nissa', 'Atanásio', 'Nazianzo', 'Crisóstomo') if a not in tem.get(cap, set())]
    if falt:
        C.ausente(cap, GR, 'Varridos por palavra-chave e por citação da LXX, sem trecho que trate deste capítulo: ' + ', '.join(falt) + ' (as obras varridas são as das homilias sobre Salmos, esmola, paciência, os discursos, as Orationes contra Arianos etc.; não é comentário contínuo).')
C.pista(4, GR, 'Orígenes, De principiis e Hom. in Num.; Basílio/Nissa: Jabes («Ele me dará largura…», 1 Cr 4,9-10) como figura do pedido de bênção; não achei passagem nas obras varridas. Crisóstomo e Cirilo (De adoratione): não varridos.')
C.pista(13, GR, 'Cirilo de Alexandria, De adoratione in spiritu et veritate (PG 68) e Teodoreto, In II Reg. 6 (Oza e a arca; paralelo 2 Sm 6): ver base de 2 Samuel, cap. 6; Crisóstomo e Basílio, trechos soltos: não varridos além das obras listadas.')
C.pista(15, GR, 'Davi dançando diante da arca (1 Cr 15,25-29; paralelo 2 Sm 6): ver base de 2 Samuel 6 (Atanásio, Nissa, Nazianzo); Crisóstomo, In Psalmos (PG 55): não varrido.')
C.pista(21, GR, 'O recenseamento de Davi e o anjo (1 Cr 21; paralelo 2 Sm 24): ver base de 2 Samuel 24; Crisóstomo, Hom. in Ps. 50 (PG 55), Basílio, Hom. in Ps. 28 e Nissa: não varridos além das obras listadas.')
C.pista(22, GR, 'Davi prepara o templo e Salomão «varão pacífico» (22; 28; paralelo 2 Sm 7 e 1 Rs 5–8): ver bases de 2 Sm 7 e 1 Rs 5–8; Cirilo, Glaphyra in Exodum; Nazianzo, Or. 43: não varridos.')
C.pista(29, GR, 'A oração de Davi (1 Cr 29,10-19: «somos peregrinos»; Atanásio/Nissa/Nazianzo a citam sobre a vaidade da vida e a esmola): varrida por palavra-chave; ver também Basílio, Hom. in Ps. 61; Crisóstomo, Hom. de eleemosyna (não varridos além das obras listadas).')
C.gravar_extras(GR)
C.finalizar()
G.registrar('1cr-gregos-padres', 'Padres gregos por palavra-chave e LXX (Basílio, Nissa, Atanásio, Ps.-Atanásio, Nazianzo, Crisóstomo) + Synopsis', sorted(set(c for (_a, c) in ARQ) | set(SYN_CAP)), ARQUIVOS,
            'janelas aproximadas; muito de 1 Cr é paralelo de 2 Sm/1 Rs e os trechos podem ser de lá')
