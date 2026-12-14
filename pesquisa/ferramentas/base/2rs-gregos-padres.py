"""Padres gregos que tocam em II Reis de passagem: trechos achados por palavra-chave e por citação da LXX (Elias e a subida, Eliseu, Naamã, Giezi, a sunamita, Jehu, Atalia, Joás, Ezequias e Senaquerib,
Manassés, Josias, Nabucodonosor, Sedecias), por capítulo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 2rs-gregos-padres.py

Obras (PDFs da «Ψηφιακή Πατρολογία», khazarzar fora do ar em 12/2026; cópias do Wayback Machine de 2024): as mesmas de 1rs-gregos-padres.py, já extraídas em pesquisa/cache/2samuel/g-*.pdf.txt (Basílio, Nissa, Atanásio,
Pseudo-Atanásio, Nazianzo; lidas de lá) e, para Crisóstomo, as 29 obras pequenas de cache/1reis/cris1-*.pdf.txt (as homilias sobre Elias e a Ascensão estão em 2rs-gregos-crisostomo.py). Varredura: o motor está em _2reis_gregos.py
(REGRAS_2RS). MÉTODO: (1) janelas de ~1400 caracteres em volta de cada ocorrência de palavra-chave (texto sem acentos, minúsculo, com limite de palavra), fundidas se próximas e atribuídas ao capítulo pelo contexto (sem contexto
que decida, a ocorrência é descartada: «Elias» sozinho não basta; «Ezequias», «Josias», «Ozias» e «Manassés» exigem palavra do episódio); (2) citações da LXX de 4 Reinos: grupos de ≥6 quatro-gramas distintos (C.pontuar)
na mesma região de ≤40 palavras, sempre do mesmo capítulo; (3) Pseudo-Atanásio, Synopsis scripturae sacrae: a lista dos reis de Judá e de Israel (Βασιλεῖαι τρίτη καὶ τετάρτη), em frases por capítulo.
Aproximado: a janela é do trecho encontrado, não do trecho inteiro que comenta o capítulo; ler o contexto no PDF antes de citar.
"""
import os, re, sys, unicodedata, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_gregos as G, _2reis_comum as C

B = 'http://web.archive.org/web/2024id_/http://khazarzar.skeptik.net/pgm/PG_Migne/'
NOTA = ('Trechos de máquina: a janela em volta de cada ocorrência (entre «[…]» quando o corte é no meio da frase). Texto da «Ψηφιακή Πατρολογία» (Univ. do Egeu) da PG, domínio público; as marcas '
        'numéricas («5.118», «29.395») são páginas/colunas da edição; hifens e espaços no meio de palavras são da digitação. O contexto completo está no PDF citado em Fonte.')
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
    p = os.path.join(C.CACHES_OUTROS[1], f'g-{arq}.pdf.txt')
    if os.path.exists(p):
        fontes.append((C.ler(p), aut, tit, C.KHAZARZAR + up.quote(PASTAS.get(aut, PASTAS.get('Atanásio'))) + '/ (obra «' + tit + '»)', ''))
for n in CRIS:
    nome = 'cris1-' + re.sub(r'\W+', '-', n) + '.pdf.txt'
    p = os.path.join(C.CACHES_OUTROS[0], nome)
    if os.path.exists(p):
        fontes.append((C.ler(p), 'Crisóstomo', n, C.khazarzar_url(PASTAS['Crisóstomo'], n + '.pdf'), B + up.quote(PASTAS['Crisóstomo']) + '/' + up.quote(n + '.pdf')))
print(len(fontes), 'obras')
ARQ = {}  # (autor, cap) -> [(titulo, url, wb, blocos)]
for t, aut, tit, url, wb in fontes:
    por = G.extrair(t)
    tot = 0
    for cap in sorted(por):
        if cap not in C.CAPS:
            continue
        blocos = G.blocos_de(t, tit, por, cap)
        ARQ.setdefault((aut, cap), []).append((tit, url, wb, blocos))
        tot += len(blocos)
    print(f'{aut:10s} {tit[:55]:55s} {tot} trechos', {c: len(v) for c, v in sorted(por.items())})

# ---- Pseudo-Atanásio, Synopsis scripturae sacrae: a lista dos reis de Judá e de Israel (3 e 4 Reinos)
SYN = os.path.join(C.CACHES_OUTROS[1], 'g-synopsis-scripturae-sacrae.pdf.txt')
SYN_URL = C.khazarzar_url(PASTAS['Atanásio'], 'Synopsis scripturae sacrae.pdf')
t = unicodedata.normalize('NFC', re.sub(r'\s+', ' ', G.FOOT.sub('', C.ler(SYN))))
i0 = t.index(unicodedata.normalize('NFC', 'Ἐν μὲν οὖν τῇ τρίτῃ πάλιν'))


def corte(ini, fim, de=i0):
    """trecho de t entre as âncoras (tolera espaços soltos no meio das palavras, da digitação)."""
    rx = lambda s: r'\s*'.join(re.escape(c) for c in unicodedata.normalize('NFC', s) if not c.isspace())
    m = re.compile(rx(ini)).search(t, de)
    assert m, ini
    n = re.compile(rx(fim)).search(t, m.end() - len(fim) // 2)
    assert n, fim
    return t[m.start():n.end()]


SIN = [([1], 'Ocozias de Israel: Elias fere os cinquentenas com fogo, por ordem do Senhor (2 Rs 1)', corte('Ὀχοζίας υἱὸς αὐτοῦ ἔτη βʹ', 'ἐν ῥήματι Κυρίου.')),
       ([2, 3], 'Jorão de Israel: Elias é arrebatado em seu tempo, Eliseu continua até Jeroboão II; os filhos dos profetas (2 Rs 2–3)', corte('Ἰωαρὰμ, υἱὸς ἕτερος Ἀχαὰβ', 'υἱοὶ τῶν προφητῶν.')),
       ([8], 'Jorão de Judá, casado com a filha de Acab; Ocozias de Judá; Atalia (2 Rs 8)', corte('Ἰωρὰμ υἱὸς αὐτοῦ ἔτη ηʹ', 'ἔτη ἑπτά.')),
       ([9, 10], 'Jehu: extermina a casa de Acab e os profetas de Baal; os quatro filhos no trono (2 Rs 9–10)', corte('Ἰοῦ ἑτέρου γένους', 'διὰ τὰς δαμάλεις.')),
       ([11, 12], 'Joás de Judá: Joiada o instrui; os servos o matam (2 Rs 11–12)', corte('Ἰωᾶς υἱὸς Ὀχοζίου ἔτη μʹ', 'Μαελώθ.')),
       ([13], 'Joacaz e Joás de Israel (2 Rs 13)', corte('Ἰοάχαζ υἱὸς αὐτοῦ ἔτη ιζʹ', 'τὰ σκεύη.')),
       ([14], 'Amasias de Judá (2 Rs 14)', corte('Ἀμεσίας υἱὸς αὐτοῦ ἔτη κθʹ', 'παραδοθεὶς τοῖς ἐχθροῖς.')),
       ([14, 15], 'Jeroboão II e os últimos reis de Israel (2 Rs 14–15)', corte('Ἱεροβοὰμ υἱὸς αὐτοῦ ἔτη μαʹ', 'ἔσφαξε τὸν Φακεὲ')),
       ([15], 'Azarias (Ozias) de Judá: a lepra por querer incensar; Joatão (2 Rs 15)', corte('Ἀζαρίας, αὐτός ἐστιν Ὀζίας', 'ἦν Ἡσαΐας.')),
       ([16], 'Acaz de Judá (2 Rs 16)', corte('Ἀχὰζ, υἱὸς αὐτοῦ', 'προφῆται.')),
       ([17], 'Oseias: fim do reino de Samaria; os assírios e os samaritanos (2 Rs 17)', corte('Ὠσηὲ ἑτέρου γένους', 'Χουθαῖοι].')),
       ([18, 19, 20], 'Ezequias: tira a serpente de bronze; Senaquerib e Rabsaces; o anjo; a doença e os quinze anos (2 Rs 18–20)', corte('Ἐζεκίας υἱὸς αὐτοῦ ἔτη κθʹ', 'προσθήκην ἔτη ιεʹ.')),
       ([21], 'Manassés e Amon (2 Rs 21)', corte('Μανασσῆς υἱὸς αὐτοῦ ἔτη νεʹ', 'ἔνθα καὶ ὁ πατὴρ αὐτοῦ.')),
       ([22, 23], 'Josias: o livro da Lei, a Páscoa, a morte por Faraó Necao; Jeremias, Sofonias e Holda (2 Rs 22–23)', corte('Ἰωσίας υἱὸς αὐτοῦ ἔτη λαʹ', 'γυνὴ Σελλῆ.')),
       ([23, 24, 25], 'Joacaz, Joaquim, Jeconias e Sedecias; Nabucodonosor; o fim do reino de Judá e a cidade tomada (2 Rs 23–25)', corte('Ἰωάχαζ υἱὸς αὐτοῦ μῆνας τρεῖς', 'μετὰ τῶν σκευῶν.'))]
SYN_CAP = {}
for caps, rot, tx in SIN:
    for cap in caps:
        SYN_CAP.setdefault(cap, []).append((rot, tx))
for cap, itens in sorted(SYN_CAP.items()):
    campos = {'Autor': AUT['PsAtanásio'], 'Obra': 'Synopsis scripturae sacrae (Σύνοψις τῆς θείας Γραφῆς), Βιβλίον ιʹ: Βασιλεῖαι τρίτη καὶ τετάρτη (a lista dos reis, 4 Reinos)', 'Passagem': f'2 Rs {cap}: ' + '; '.join(r for r, _ in itens),
              'Edição': 'PG 28, ~320–325 (marcas «28.324» no texto)', 'Fonte': SYN_URL + ' (fora do ar em 12/2026; cópia do Wayback Machine: ' + B + up.quote(PASTAS['Atanásio']) + '/' + up.quote('Synopsis scripturae sacrae.pdf') + ')',
              'Cobre': 'só a frase da lista de reis de Judá e de Israel que trata deste capítulo (síntese de poucas linhas, não comentário)', 'Oriental': 'sim', 'Língua': 'grc'}
    C.gravar(cap, 'pseudo-atanasio-synopsis-reis-iv', 'Pseudo-Atanásio, Synopsis scripturae sacrae: o livro IV dos Reis (lista dos reis)', campos,
             '\n\n'.join(f'**[{r}]**\n\n{tx}' for r, tx in itens), NOTA)
    print(f'2 Rs {cap}: Synopsis ({len(itens)})')

# ---- gravação dos trechos
GR = 'gregos-padres'
n = 0
tem = {}
for (aut, cap), obras in sorted(ARQ.items(), key=lambda x: (x[0][1], x[0][0])):
    corpo, titulos, urls = [], [], []
    for tit, url, wb, blocos in obras:
        titulos.append(tit)
        urls.append(url + (f' (cópia do Wayback: {wb})' if wb else ''))
        corpo += blocos
    nb = len(corpo)
    campos = {'Autor': AUT[aut], 'Obra': '; '.join(titulos), 'Passagem': f'2 Rs {cap} (trechos que citam ou recordam o episódio; achados por palavra-chave ou citação da LXX)',
              'Edição': f'PG {VOL[aut]} (marcas «NN.xxx» no texto = coluna)', 'Fonte': ' | '.join(urls) + ' (domínio fora do ar em 12/2026; ver as cópias do Wayback Machine na pasta ' + B + up.quote(PASTAS.get(aut, PASTAS['Atanásio'])) + '/)',
              'Cobre': f'só {nb} trecho(s) em que as obras citam ou recordam este capítulo (janelas em volta da palavra-chave ou da citação da LXX; não é comentário contínuo)', 'Oriental': 'sim', 'Língua': 'grc'}
    C.gravar(cap, f'padres-{G.slug(aut)}-passagens', f'{AUT[aut].split(" (")[0]}: passagens sobre II Reis', campos, '\n\n'.join(corpo), NOTA)
    tem.setdefault(cap, set()).add(aut)
    n += 1
print(n, 'arquivos de passagens')
for cap in C.CAPS:
    falt = [a for a in ('Basílio', 'Nissa', 'Atanásio', 'Nazianzo', 'Crisóstomo') if a not in tem.get(cap, set())]
    if falt:
        C.ausente(cap, GR, 'Varridos por palavra-chave e por citação da LXX, sem trecho que trate deste capítulo: ' + ', '.join(falt) + ' (as obras varridas são as das homilias sobre Salmos, esmola, paciência, os discursos, as Orationes contra Arianos etc.; não é comentário contínuo).')
C.pista(2, GR, 'Basílio, De Spiritu Sancto 5 e 30 (PG 32), Nazianzo, Or. 28, 29 e 43 e Nissa, Vita Mosis II: Elias arrebatado em carro de fogo, a porção dobrada do espírito de Eliseu; não varridos além das obras listadas.')
C.pista(5, GR, 'Nazianzo, Or. 38–40 (batismo: Naamã no Jordão), Nissa, In Baptismum, Basílio, De Spiritu Sancto 14 e Atanásio: a cura de Naamã como tipo do batismo; não varridos (PG 36, 46, 32).')
C.pista(4, GR, 'Basílio, Hom. in Ps. 14 e In divites; Nissa, De pauperum amore: a viúva e o azeite, o filho da sunamita; Nazianzo, Or. 14: não varridos além das obras listadas.')
C.pista(19, GR, 'Atanásio, Ep. festalis e Ep. ad Marcellinum; Crisóstomo, Hom. in Is. (comentário a Is 36–37; PG 56) e In Ps. 45–46: Ezequias e Senaquerib; não varridos.')
C.pista(20, GR, 'Crisóstomo e Teodoreto, Comm. in Is. 38 (a doença de Ezequias e o relógio de Acaz): ver teodoreto-quaestiones-in-regnorum.md e o Comm. in Isaiam (PG 81); não varridos.')
C.pista(22, GR, 'Basílio, Comm. in Isaiam; Nissa, In Ps.: a descoberta do livro da Lei no tempo de Josias; não achei passagem nas obras varridas.')
C.pista(24, GR, 'Crisóstomo, Hom. in Ier. e In Dan. (PG 56); Teodoreto, Comm. in Ier. (PG 81): o cativeiro de Joaquim e de Sedecias; não varridos.')
C.gravar_extras(GR)
C.finalizar()
