"""Eclesiastes, grupo gregos: passagens do Eclesiastes nos Padres gregos (varredura por citação da LXX), sobre os textos da PG já extraídos nos caches da pesquisa
(Crisóstomo, Basílio, Atanásio, Nazianzeno, Nisseno, Cirilo, Teodoreto, Damasceno, Orígenes, Eusébio, Clemente, Justino, Epifânio etc., ~500 obras).
Uma região = >= 3 quatro-gramas distintos da LXX do Eclesiastes (cada um em <= 2 capítulos) num intervalo de 30 palavras, do mesmo capítulo, ou a fórmula
«ματαιότης ματαιοτήτων» (Ecl 1,2); ~700 caracteres de contexto. Os comentários ao Eclesiastes (feitos à parte) ficam de fora. Aproximado.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ec-gregos-citacoes.py

Grava eclesiastes/<ccc>/base/<autor>-passagens.md (um por autor e capítulo)."""
import os, sys, re, glob, hashlib, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastes_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ec-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

AUTORES = [  # (prefixo do arquivo, autor, slug)
    ('cris', 'São João Crisóstomo (c. 349–407; obras atribuídas: conferir)', 'crisostomo'), ('crisx', None, None), ('crisy', None, None),
    ('bas', 'São Basílio Magno (c. 330–379)', 'basilio'), ('ath', 'Santo Atanásio de Alexandria (c. 296–373; obras atribuídas: conferir)', 'atanasio'), ('aten', 'Atenágoras de Atenas', 'atenagoras'),
    ('nissa', 'São Gregório de Nissa (c. 335–395)', 'nisseno'), ('nazianzo', 'São Gregório de Nazianzo (329–390)', 'nazianzeno'), ('nazianzeno', None, None),
    ('cir', 'São Cirilo de Alexandria (c. 376–444)', 'cirilo-alex'), ('cirilo', None, None), ('cirj', 'São Cirilo de Jerusalém (c. 313–386)', 'cirilo-jer'),
    ('teodoreto', 'Teodoreto de Ciro (c. 393–458)', 'teodoreto'), ('dam', 'São João Damasceno (c. 675–749)', 'damasceno'),
    ('orig', 'Orígenes de Alexandria (c. 185–253)', 'origenes'), ('origenes', None, None), ('euseb', 'Eusébio de Cesareia (c. 260–339)', 'eusebio'),
    ('clem', 'Clemente de Alexandria / Clemente de Roma (conferir pela obra)', 'clemente'), ('just', 'São Justino (e pseudo-Justino; conferir pela obra)', 'justino'),
    ('epif', 'Santo Epifânio de Salamina (c. 315–403)', 'epifanio'), ('dion', 'Pseudo-Dionísio Areopagita', 'ps-dionisio'), ('anf', 'Santo Anfilóquio de Icônio', 'anfiloquio'),
    ('evag', 'Evágrio Pôntico (†399; fora da comunhão? condenado em 553: só pista)', 'evagrio'), ('hes', 'São Hesíquio de Jerusalém', 'hesiquio'), ('mac', 'Pseudo-Macário (Homilias espirituais)', 'ps-macario'),
    ('ast', 'Santo Astério de Amaseia', 'asterio'), ('afr', 'Júlio Africano', 'africano'), ('iren', 'Santo Ireneu de Lião', 'ireneu'), ('taum', 'São Gregório Taumaturgo', 'taumaturgo'),
    ('sev', 'Severiano de Gábala', 'severiano'), ('didimo', 'Dídimo, o Cego', 'didimo'), ('nem', 'Nemésio de Emesa', 'nemesio'), ('const', 'Constituições Apostólicas', 'const-apost'),
    ('hermas', 'Pastor de Hermas', 'hermas'), ('olimp', 'Olimpiodoro de Alexandria', 'olimpiodoro'), ('barn', 'Epístola de Barnabé', 'barnabe'), ('polic', 'São Policarpo', 'policarpo'), ('ped', 'Pedro de Alexandria', 'pedro-alex'),
    ('tac', 'Taciano', 'taciano'), ('mal', 'João Malalas', 'malalas'), ('cp', 'Crônica Pascal', 'cronica-pascal'), ('sinc', 'Jorge Sincelo', 'sincelo'), ('eustatio', 'Eustácio de Antioquia', 'eustacio'),
]
PREF = {p: (a, s) for p, a, s in AUTORES if a}
for p, a, s in AUTORES:
    if not a:
        PREF[p] = PREF['cris'] if p.startswith('cris') else PREF['nazianzo'] if p.startswith('naz') else PREF['cir'] if p == 'cirilo' else PREF['orig']
SKIP = re.compile(r'-eccl$|In-Ecclesiasten|^In_Ecclesiasten|in-Ecclesiasten', re.I)
FORA = ('cache/eclesiastes/',)

arqs = {}
for d in sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '*'))):
    for q in glob.glob(os.path.join(d, '*.pdf.txt')):
        n = os.path.basename(q)[:-8]
        arqs.setdefault(n, q)
print(len(arqs), 'obras')


GMAP = {'g-apologia-de-fuga-sua': 'ath', 'g-apologia-ad-constantium-imperatorem': 'ath', 'g-orationes-contra-arianos': 'ath', 'g-epistula-festalis-xxxix': 'ath',
        'g-epistula-ad-marcellinum-de-interpretatione-psalmorum': 'ath', 'g-synopsis-scripturae-sacrae': 'ath', 'g-doctrina-ad-antiochum-ducem': 'ath', 'g-ad-julianum-tributorum-exaequatorem': 'bas',
        'g-adversus-eos-qui-castigationes-aegre-ferunt': 'bas', 'g-homilia-adversus-eos-qui-irascuntur': 'bas', 'g-homilia-de-gratiarum-actione': 'bas', 'g-homilia-de-invidia': 'bas',
        'g-homilia-de-misericordia-et-judicio': 'bas', 'g-homilia-de-paenitentia': 'bas', 'g-homilia-dicta-tempore-famis-et-siccitatis': 'bas', 'g-homiliae-super-psalmos': 'bas',
        'g-homilia-in-illud-attende-tibi-ipsi': 'bas', 'g-homilia-in-psalmum-cxv': 'bas', 'g-homilia-in-psalmum-cxxii': 'bas', 'g-homilia-in-psalmum-xxxvii-1': 'bas', 'g-in-psalmum-xxviii': 'bas',
        'g-in-sextum-psalmum': 'bas', 'g-contra-fornicarios': 'bas', 'g-de-moderatione-in-disputando': 'bas', 'g-in-sanctum-pascha': 'nissa', 'g-in-sancta-lumina': 'nissa', 'g-de-vita-mosis': 'nissa',
        'g-in-inscriptiones-psalmorum': 'nissa', 'g-de-perfectione-christiana-ad-olympium-monachum': 'nissa', 'g-de-pythonissa-ad-theodosium-episcopum': 'nissa', 'g-funebris-in-laudem-caesarii-fratris-oratio': 'nazianzo',
        'g-funebris-oratio-in-laudem-basilii-magni-caesareae-in-cappado': 'nazianzo', 'g-in-laudem-heronis-philosophi-1': 'nazianzo', 'g-de-pauperum-amore': 'nazianzo', 'g-de-pace-i': 'nazianzo',
        'g-de-pace-iii': 'nazianzo', 'g-expositiones-in-psalmos': 'cris', 'g-argumentum-in-psalmos': 'ath', 'g-apologetica': 'ath', 'g-contra-julianum-imperatorem-i': 'nazianzo'}


def autor_de(nome):
    for k, p in (('g-crisostomo', 'cris'), ('g-didimo', 'didimo'), ('g-olimpiodoro', 'olimp'), ('g-origenes', 'orig'), ('g-nissa', 'nissa')):
        if nome.startswith(k):
            return PREF[p]
    if nome in GMAP:
        return PREF[GMAP[nome]]
    pre = nome.split('-')[0]
    if nome.startswith('clem-alex'):
        pre = 'clem'
    if pre in PREF:
        return PREF[pre]
    return ('Padre grego a conferir (obra: ' + nome + ')', 'a-conferir')


def regioes(t, minimo=3, janela=30):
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
        if caps and len(caps) <= 2:
            hits.append((i, caps))
    # «vaidade das vaidades»: fórmula curta, vale sozinha (conta como Ecl 1)
    soltos = [(P[i][1], P[i + 1][2], 1, 9) for i in range(len(w) - 1) if w[i].startswith('ματαιοτ') and w[i + 1].startswith('ματαιοτητων')]
    out, cur = [], []
    for h in hits + [(10 ** 9, ())]:
        if cur and h[0] - cur[-1][0] > janela:
            cnt = {}
            for i, caps in cur:
                for k in caps:
                    cnt[k] = cnt.get(k, 0) + 1
            k, v = max(cnt.items(), key=lambda x: x[1])
            if v >= minimo:
                out.append((P[cur[0][0]][1], P[min(len(P) - 1, cur[-1][0] + 3)][2], k, v))
            cur = []
        cur.append(h)
    return out + [x for x in soltos if not any(a - 300 <= x[0] <= b + 300 for a, b, k, v in out)]


def jan(t, a, b, w=700):
    i, j = max(0, a - w), min(len(t), b + w)
    k = max(t.rfind('. ', i - 250, a), t.rfind('· ', i - 250, a))
    ini = k + 2 if k >= i - 250 and k != -1 else i
    m = [x for x in (t.find('. ', b + w - 100, b + w + 350), t.find('· ', b + w - 100, b + w + 350)) if x != -1]
    fim = (min(m) + 1) if m else j
    return max(0, ini), min(len(t), fim), ini == i, not m


def coluna(t, pos):
    ms = [(m.start(), m.group(1) + '.' + m.group(2)) for m in re.finditer(r'(?<![\d.])(\d{2})\.(\d{2,4})(?![\d.])', t) if 25 <= int(m.group(1)) <= 161]
    ant = [c for p, c in ms if p <= pos]
    return ant[-1] if ant else None


POR = {}  # (slug, cap) -> [(titulo_obra, bloco)]
VISTO = set()
AUTNOME = {}
for nome in sorted(arqs):
    if SKIP.search(nome) or SKIP.search(arqs[nome]) or any(x in arqs[nome] for x in FORA):
        continue
    t = C.ler(arqs[nome])
    titulo = t.split('\n', 1)[0].strip() or nome
    aut, slug = autor_de(nome)
    AUTNOME[slug] = aut
    por = {}
    if not re.search(r'[Μμ]α[τ]|[Κκ]αιρ|ἥλιον|ηλιον|πνε|Ἐκκλ', t):
        del t
        continue
    for a, b, cap, n in regioes(t):
        por.setdefault(cap, []).append(jan(t, a, b) + (a,))
    for cap, js in por.items():
        js.sort()
        fund = []
        for ini, fim, ci, cf, a in js:
            if fund and ini <= fund[-1][1] + 250:
                fund[-1][1] = max(fund[-1][1], fim); fund[-1][3] = cf
            else:
                fund.append([ini, fim, ci, cf, a])
        for ini, fim, ci, cf, a in fund:
            tr = '\n'.join(G.limpo(t[ini:fim])).replace('\n', ' ')
            h = hashlib.md5(re.sub(r'\W', '', tr)[:300].encode()).hexdigest()
            if (slug, h) in VISTO:
                continue
            VISTO.add((slug, h))
            tr = ('[…] ' if ci else '') + tr + (' […]' if cf else '')
            col = coluna(t, a)
            POR.setdefault((slug, cap), []).append((titulo, f'**[{titulo}, ~col. {col or "?"} da PG; arquivo {nome}]**\n\n{tr}'))
    del t
print('regiões:', sum(len(v) for v in POR.values()))
n_arq, caps_tot, autores_ = 0, set(), set()
for (slug, cap), bl in sorted(POR.items()):
    aut = AUTNOME[slug]
    obras = sorted({b[0] for b in bl})
    campos = G.campos(aut, 'passagens de várias obras (ver cada bloco)', f'Ecl {cap} (LXX; citação reconhecida por 4-gramas)', 'PG (colunas aproximadas, a conferir)',
                      'https://khazarzar.skeptik.net/pgm/PG_Migne/ (PDFs da «Ψηφιακή Πατρολογία»; cada bloco traz o arquivo de origem)', 'só os trechos que citam o Eclesiastes neste capítulo, com contexto (~700 caracteres)')
    uso = 'só pista (condenado em 553; não vai ao site)' if slug == 'evagrio' else None
    nota = (f'Passagens achadas por varredura da LXX do Eclesiastes em {len(obras)} obra(s) deste autor: {"; ".join(obras[:12])}{"…" if len(obras) > 12 else ""}. '
            'Aproximado: capítulo por 4-gramas da LXX (pode haver paralelos e falsos positivos); conferir na PG antes de citar. Texto do «Ψηφιακή Πατρολογία», com os acentos às vezes perdidos.')
    C.gravar(cap, f'{slug}-passagens', f'{aut}: passagens que citam o Eclesiastes {cap}', campos, '\n\n'.join(b[1] for b in bl), nota=nota, uso=uso)
    n_arq += 1; caps_tot.add(cap); autores_.add(slug)
for q in glob.glob(os.path.join(C.RAIZ, 'eclesiastes', '*', 'base', '*-passagens.md')):
    slug, cap = os.path.basename(q)[:-13], int(q.split(os.sep)[-3])
    if (slug, cap) not in POR:
        os.remove(q)
print(n_arq, 'arquivos;', len(autores_), 'autores; caps', sorted(caps_tot))
G.registrar('ec-gregos-citacoes', 'Passagens que citam a LXX do Eclesiastes em ~500 obras dos Padres gregos (cache PG)', caps_tot, n_arq, f'{len(autores_)} autores; aproximado (4-gramas)')
