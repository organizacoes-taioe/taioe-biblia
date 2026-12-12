"""Padres gregos que tocam em II Samuel de passagem: trechos achados por palavra-chave (Natã, Urias, Betsabeia, Mical, Oza, Aquitofel, Absalão, Semei, Amnon, Tamar, recenseamento), por capítulo (NV).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-gregos-padres.py

Obras (PDFs da «Ψηφιακή Πατρολογία», khazarzar fora do ar em 12/2026; cópias do Wayback Machine de 2024; cache g-*.pdf.txt; o PDF se apaga depois de extraído o texto):
- Gregório de Nissa, In inscriptiones Psalmorum (PG 44, 432–608; texto de GNO V): os títulos dos Salmos 3 (Absalão, 2 Sm 15–18), 7 (Cusai), 50 (Natã e Betsabeia, 2 Sm 11–12), 58 (Mical, 2 Sm 3–6);
- Basílio de Cesareia, Homiliae super Psalmos (PG 29, 209–494) e Homilia in Psalmum XXXVII (Pseudo-Basílio? PG 30?; Amnon, Absalão, Urias, Natã);
- Atanásio, Expositiones in Psalmos (PG 27, 60–545) e Epistula ad Marcellinum (PG 27, 11–46: Aquitofel);
- Gregório de Nazianzo, Or. 2 (Apologetica: Oza e Eli);
- Pseudo-Atanásio, Synopsis scripturae sacrae (PG 28, 283–438): o resumo do livro II dos Reis.
MÉTODO: em cada obra, janelas de ~1400 caracteres em volta de cada ocorrência (a palavra casada pelo texto sem acentos, com limite de palavra), fundidas se próximas, e atribuídas ao capítulo pela palavra
(REGRAS: Natã → 12; Betsabeia, Urias → 11 e 12; Mical → 6 (a arca, a dança) ou 3 (devolvida a Davi), só com palavras do contexto; o Mical de 1 Sm 19 é descartado; Oza → 6; Aquitofel → 17; Absalão → 15 (a fuga) ou 18 (a morte: cabelos, carvalho); Semei → 16; Amnon, Tamar → 13; recenseamento → 24).
Aproximado: a janela é do trecho encontrado, não do trecho inteiro que comenta o capítulo; ler o contexto no PDF antes de citar.
"""
import os, re, sys, unicodedata, urllib.parse as up
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_comum as C

B = 'http://web.archive.org/web/2024id_/http://khazarzar.skeptik.net/pgm/PG_Migne/'
NOTA = ('Trechos de máquina: a janela em volta de cada ocorrência (entre «[…]» quando o corte é no meio da frase). Texto da «Ψηφιακή Πατρολογία» (Univ. do Egeu) da PG, domínio público; as marcas '
        'numéricas («5.118», «29.395») são páginas/colunas da edição; hifens e espaços no meio de palavras são da digitação. O contexto completo está no PDF citado em Fonte.')
OBRAS = [
    dict(slug='nissa-in-inscriptiones-psalmorum', txt='g-in-inscriptiones-psalmorum', pasta='Gregory of Nyssa_PG 44-46', arq='In inscriptiones Psalmorum.pdf',
         autor='São Gregório de Nissa (c. 335–c. 395)', obra='In inscriptiones Psalmorum (Εἰς τὰς ἐπιγραφὰς τῶν Ψαλμῶν)', ed='PG 44, 432–608 (o PDF segue GNO V, ed. McDonough–Alexander; marcas «5.118» = página de GNO V)'),
    dict(slug='basilio-homiliae-super-psalmos', txt='g-homiliae-super-psalmos', pasta='Basilius Caesariensis_PG 29-32', arq='Homiliae super Psalmos.pdf',
         autor='São Basílio de Cesareia (c. 330–379)', obra='Homiliae super Psalmos (Hom. in Ps. 1, 7, 14, 28, 29, 32, 33, 44, 45, 48, 59, 61, 114)', ed='PG 29, 209–494 (marcas «29.xxx» = coluna)'),
    dict(slug='basilio-homilia-in-ps-37', txt='g-homilia-in-psalmum-xxxvii-1', pasta='Basilius Caesariensis_PG 29-32', arq='Homilia in Psalmum XXXVII 1.pdf',
         autor='São Basílio de Cesareia (atribuído; talvez espúrio)', obra='Homilia in Psalmum XXXVII (Hom. 1)', ed='PG 30 (ou 29; a conferir)'),
    dict(slug='atanasio-expositiones-in-psalmos', txt='g-expositiones-in-psalmos', pasta='Athanasius the Great of Alexandria_ PG 25-28', arq='Expositiones in Psalmos.pdf',
         autor='Santo Atanásio de Alexandria (c. 296–373; a atribuição é discutida)', obra='Expositiones in Psalmos (Ἑρμηνεία εἰς τοὺς Ψαλμούς)', ed='PG 27, 60–545 (marcas «27.xxx» = coluna)'),
    dict(slug='atanasio-epistula-ad-marcellinum', txt='g-epistula-ad-marcellinum-de-interpretatione-psalmorum', pasta='Athanasius the Great of Alexandria_ PG 25-28', arq='Epistula ad Marcellinum de interpretatione Psalmorum.pdf',
         autor='Santo Atanásio de Alexandria (c. 296–373)', obra='Epistula ad Marcellinum de interpretatione Psalmorum', ed='PG 27, 11–46'),
    dict(slug='nazianzeno-or2-apologetica', txt='g-apologetica', pasta='Gregory of Nazianzus_PG 35-38', arq='Apologetica.pdf',
         autor='São Gregório de Nazianzo (329–390)', obra='Oratio 2 (Apologetica de fuga sua)', ed='PG 35, 408–513'),
]
# (padrão sobre o texto sem acentos, minúsculo; fronteira de palavra) -> capítulos ou função do contexto
SEP = r'(?<![α-ω])'
REGRAS = [(SEP + r'ναθαν(?!αηλ)', lambda ctx: [12]), (SEP + r'(?:βηρσαβ|βερσαβ|βαθσαβ)', lambda ctx: [11, 12]), (SEP + r'ουρι(?:ου|αν|ας|α)(?![α-ω])', lambda ctx: [11, 12]),
          (SEP + r'(?:μελχολ|μιχαλ|μελχαλ)', lambda ctx: ([6] if re.search(r'κιβωτ|ορχ|χορε|παιζ|εξουδεν|κατεγελ|ονειδ', ctx) else []) + ([3] if re.search(r'φαλτι|ακροβυστ|εκατον|αποδοσ', ctx) else [])), (SEP + r'οζαν(?![α-ω])', lambda ctx: [6]), (SEP + r'αχιτοφελ', lambda ctx: [17]),
          (SEP + r'αβεσ{1,2}αλωμ', lambda ctx: [18] if re.search(r'κομ|τριχ|δρυ|ξυλ|ανῃρ|ανειλ|ανηρ|θανατ', ctx) else [15]), (SEP + r'σεμει(?![α-ω])', lambda ctx: [16]),
          (SEP + r'(?:αμνων|θαμαρ)', lambda ctx: [13]), (r'αριθμησ[α-ω]{0,6}.{0,80}δαβιδ|δαβιδ.{0,80}(?:ηριθμησ|αριθμησ)', lambda ctx: [24])]


def sa(t):
    idx, buf = [], []
    for k, ch in enumerate(t):
        for d in unicodedata.normalize('NFD', ch):
            if not unicodedata.combining(d):
                buf.append(d.lower().replace('∆', 'δ').replace('ς', 'σ'))
                idx.append(k)
    return ''.join(buf), idx


FOOT = re.compile(r'^(Ερευνητικό έργο|Εργαστήριο|Χρηματοδότηση|Χρηµατοδότηση|Πανεπιστήµιο|Πανεπιστήμιο|Επιτρέπεται|Εργαστήριο ∆ιαχείρισης).*$', re.M)


def janela(t, a, b, w=700):
    """Janela [a-w, b+w] ajustada a limites de frase (. · ;)."""
    i, j = max(0, a - w), min(len(t), b + w)
    k = max(t.rfind('. ', i - 250, a), t.rfind('· ', i - 250, a))
    ini = k + 2 if k >= i - 250 and k != -1 else i
    cortado_i = ini == i
    m = [x for x in (t.find('. ', b + w - 100, b + w + 350), t.find('· ', b + w - 100, b + w + 350)) if x != -1]
    fim = (min(m) + 1) if m else j
    return max(0, ini), min(len(t), fim), cortado_i, not m


def coluna(t, pos, vol):
    cs = [(m.start(), int(m.group(1))) for m in re.finditer(r'(?<![\d.])%s\.(\d{2,4})(?![\d.])' % vol, t)]
    ant = [c for p, c in cs if p <= pos]
    return ant[-1] if ant else None


def extrair(txt, vol=None):
    t = open(C.caminho(txt) + '.pdf.txt', encoding='utf-8').read()
    s, idx = sa(t)
    por = {}  # cap -> [(a, b)]
    for pat, f in REGRAS:
        for m in re.finditer(pat, s):
            a, b = idx[m.start()], idx[min(m.end(), len(idx)) - 1] + 1
            ctx = s[max(0, m.start() - 600):m.end() + 600]
            for cap in f(ctx):
                por.setdefault(cap, []).append((a, b))
    out = {}
    for cap, lst in por.items():
        js = sorted(janela(t, a, b) + (a,) for a, b in lst)
        fund = []
        for ini, fim, ci, cf, a in js:
            if fund and ini <= fund[-1][1] + 250:
                fund[-1][1] = max(fund[-1][1], fim)
                fund[-1][3] = cf
            else:
                fund.append([ini, fim, ci, cf, a])
        out[cap] = [(ini, fim, ci, cf, a) for ini, fim, ci, cf, a in fund]
    return t, out


def baixar_txt(o):
    p = C.caminho(o['txt']) + '.pdf.txt'
    if not os.path.exists(p):
        nome = o['txt'] + '.pdf'
        C.baixar(B + up.quote(o['pasta']) + '/' + up.quote(o['arq']), nome, minimo=500)
        C.pdf_texto(nome)
        C.apagar(nome)


resumo = {}
for o in OBRAS:
    baixar_txt(o)
    vol = re.search(r'PG (\d+)', o['ed']).group(1) if re.search(r'PG (\d+)', o['ed']) else None
    t, por = extrair(o['txt'])
    for cap in sorted(por):
        if cap not in C.CAPS:
            continue
        blocos, cols = [], []
        for ini, fim, ci, cf, a in por[cap]:
            trecho = FOOT.sub('', t[ini:fim]).strip()
            trecho = re.sub(r'\n{2,}', '\n', trecho).replace('\n', ' ')
            trecho = ('[…] ' if ci else '') + trecho + (' […]' if cf else '')
            c = coluna(t, a, vol) if vol else None
            if c:
                cols.append(c)
            blocos.append(f'**[{o["obra"].split(" (")[0]}, ~pág./col. {c if c else "?"}]**\n\n{trecho}')
        campos = {'Autor': o['autor'], 'Obra': o['obra'], 'Passagem': f'2 Sm {cap} (trechos que citam ou recordam o episódio; achados por palavra-chave)',
                  'Edição': o['ed'], 'Fonte': C.khazarzar_url(o['pasta'], o['arq']) + ' (domínio fora do ar em 12/2026; cópia do Wayback Machine: ' + B + up.quote(o['pasta']) + '/' + up.quote(o['arq']) + ')',
                  'Cobre': f'só {len(blocos)} trecho(s) em que a obra cita ou recorda este capítulo (janelas em volta da palavra-chave; não é comentário contínuo)', 'Oriental': 'sim', 'Língua': 'grc'}
        C.gravar(cap, o['slug'], f'{o["autor"].split(" (")[0]}, {o["obra"].split(" (")[0]}: passagens sobre II Samuel', campos, '\n\n'.join(blocos), NOTA)
        resumo.setdefault(o['slug'], {})[cap] = len(blocos)
        print(f'2 Sm {cap:2d}: {o["slug"]}  {len(blocos)} trechos')
    for cap in C.CAPS:
        pass

# ---- Pseudo-Atanásio, Synopsis scripturae sacrae (resumo do livro II dos Reis)
SYN = dict(txt='g-synopsis-scripturae-sacrae', pasta='Athanasius the Great of Alexandria_ PG 25-28', arq='Synopsis scripturae sacrae.pdf')
baixar_txt(SYN)
t = open(C.caminho(SYN['txt']) + '.pdf.txt', encoding='utf-8').read()
t = unicodedata.normalize('NFC', re.sub(r'\s+', ' ', FOOT.sub('', t)))
N = lambda x: unicodedata.normalize('NFC', x)
i = t.index(N('Ἐν δὲ τῇ δευτέρᾳ πάλιν'))
j = t.index(N('Ἰωνάθαν υἱὸς'), i)
resumo_txt = t[i:j].strip()
k2 = t.index(N('Τρεῖς δὲ δυνατοὶ'), i)
heroi = t[t.index(N('∆υνατοὺς δὲ ὑφ'), i):t.index(N('Ἀβισᾶ ἀδελφὸς'), k2)].strip()
agua = t[k2:t.index(N('Βανέας'), k2)].strip()
u0 = resumo_txt.index(N('Τὴν μὲν τοῦ Οὐρίου'))
a0 = resumo_txt.index(N('ὁ δὲ υἱὸς αὐτοῦ Ἀβε'))
c0 = resumo_txt.index(N('Εἶτα τὸν λαὸν ἀρι'))
PARTES = {2: ('o começo do reinado (Mefiboset disputa o trono; todos se unem a Davi)', resumo_txt[:u0].replace(N('Ἐν δὲ τῇ δευτέρᾳ πάλιν'), N('Ἐν δὲ τῇ δευτέρᾳ πάλιν'), 1)),
          11: ('Davi e Betsabeia, mulher de Urias', resumo_txt[u0:a0].strip()),
          15: ('Absalão persegue Davi', resumo_txt[a0:c0].strip()),
          23: ('os heróis de Davi (2 Sm 23,8-39), com a água de Belém (23,15-17)', heroi + ' [… trecho dos três valentes e da água de Belém:] ' + agua),
          24: ('o recenseamento e o fim da ira', resumo_txt[c0:].strip())}
for cap, (rot, tx) in PARTES.items():
    campos = {'Autor': 'Pseudo-Atanásio (Synopsis scripturae sacrae; obra atribuída a Santo Atanásio, de autoria incerta)', 'Obra': 'Synopsis scripturae sacrae (Σύνοψις τῆς θείας Γραφῆς), Βιβλίον θʹ: Βασιλεῖαι πρώτη καὶ δευτέρα',
              'Passagem': f'2 Sm {cap}: {rot}', 'Edição': 'PG 28, 316–317 (marcas «28.316» no texto)', 'Fonte': C.khazarzar_url(SYN['pasta'], SYN['arq']) + ' (domínio fora do ar em 12/2026; cópia do Wayback Machine: ' + B + up.quote(SYN['pasta']) + '/' + up.quote(SYN['arq']) + ')',
              'Cobre': 'só a frase do resumo do livro II dos Reis que trata deste capítulo (síntese de uma linha, não comentário)', 'Oriental': 'sim', 'Língua': 'grc'}
    C.gravar(cap, 'pseudo-atanasio-synopsis-reis-ii', 'Pseudo-Atanásio, Synopsis scripturae sacrae: o livro II dos Reis (resumo)', campos, tx, NOTA)
    print(f'2 Sm {cap}: Synopsis')

G = 'gregos-padres'
for cap in (1, 2, 3, 4, 5, 7, 8, 9, 10, 14, 19, 20, 21, 22):
    C.ausente(cap, G, 'Gregos varridos por palavra-chave (Nissa, Basílio, Atanásio, Nazianzo): nenhum trecho com os nomes deste capítulo (a palavra-chave só pega Natã, Urias, Betsabeia, Mical, Oza, Aquitofel, Absalão, Semei, Amnon, Tamar, recenseamento).')
C.pista(7, G, 'Cirilo de Alexandria (De adoratione, PG 68; Comm. in Hebr.), Teodoreto (Interpretatio in Psalmos, Sl 88/89: a aliança com Davi; PG 80, ~1700) e Eusébio (Dem. ev. VII) citam 2 Sm 7,12-16: não varridos aqui; ver as pesquisas dos Salmos 88 (Vulgata) e do Evangelho.')
C.pista(24, G, 'Teodoreto, Interpretatio in Psalmos (PG 80), Sl 31/37 (o castigo de Davi): citam o recenseamento e Natã; não varrido (PDF grande).')
C.pista(12, G, 'Basílio, Homilia in Psalmum 32 (Sl 32) e Homilia de paenitentia (PG 31; Davi penitente) e Dídimo, Comm. in Ps. (Papiros de Tura): recordam 2 Sm 12; não varridos além da busca por palavra-chave.')
C.gravar_extras(G)
C.finalizar()
