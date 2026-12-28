"""Passagens de Jeremias nos textos gregos (PG e afins) já no cache: varredura por citação da LXX (>= 3 quatro-gramas exclusivos de
Jeremias em 30 palavras). Os comentários corridos ficam fora (scripts próprios).
Uso, da raiz do repositório:  python3 -I -X utf8 pesquisa/ferramentas/base/jr-gregos-citacoes.py 0 4   (fatias 0..3; um JSON por fatia)
                              python3 -I -X utf8 pesquisa/ferramentas/base/jr-gregos-citacoes.py gravar"""
import glob, hashlib, importlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jeremias_comum as C
G = importlib.import_module('jr-gregos-comum')

FORA = re.compile(r'(?i)synopsis|Jeremiam|Domine-non-est|Lamentationes|Baruch')
AUTORES = {
    'antioco': ('Antíoco de São Sabas, monge (séc. VII)', 'antioco-pandectes'), 'doroteu': ('São Doroteu de Gaza (séc. VI)', 'doroteu'),
    'maximo': ('São Máximo Confessor (c. 580–662)', 'maximo'), 'cris': ('São João Crisóstomo (c. 349–407; há obras atribuídas)', 'crisostomo'),
    'bas': ('São Basílio Magno (c. 330–379)', 'basilio'), 'ath': ('Santo Atanásio de Alexandria (c. 296–373; há obras atribuídas)', 'atanasio'),
    'aten': ('Atenágoras de Atenas', 'atenagoras'), 'nissa': ('São Gregório de Nissa (c. 335–395)', 'nisseno'),
    'nazianzo': ('São Gregório de Nazianzo (329–390)', 'nazianzeno'), 'cir': ('São Cirilo de Alexandria (c. 376–444)', 'cirilo-alex'),
    'cirj': ('São Cirilo de Jerusalém (c. 313–386)', 'cirilo-jer'), 'teodoreto': ('Teodoreto de Cirro (c. 393–458)', 'teodoreto'),
    'dam': ('São João Damasceno (c. 675–749)', 'damasceno'), 'orig': ('Orígenes (c. 185–253)', 'origenes'),
    'euseb': ('Eusébio de Cesareia (c. 260–339)', 'eusebio'), 'clem': ('Clemente de Alexandria / de Roma (conferir pela obra)', 'clemente'),
    'just': ('São Justino (e pseudo-Justino)', 'justino'), 'epif': ('Santo Epifânio de Salamina (c. 315–403)', 'epifanio'),
    'dion': ('Pseudo-Dionísio Areopagita', 'ps-dionisio'), 'anf': ('Santo Anfilóquio de Icônio', 'anfiloquio'),
    'evag': ('Evágrio Pôntico (condenado em 553: só pista)', 'evagrio'), 'hes': ('São Hesíquio de Jerusalém', 'hesiquio'),
    'mac': ('Pseudo-Macário (Homilias espirituais)', 'ps-macario'), 'ast': ('Santo Astério de Amaseia', 'asterio'),
    'iren': ('Santo Ireneu de Lião', 'ireneu'), 'taum': ('São Gregório Taumaturgo', 'taumaturgo'), 'sev': ('Severiano de Gábala', 'severiano'),
    'didimo': ('Dídimo, o Cego', 'didimo'), 'nem': ('Nemésio de Emesa', 'nemesio'), 'const': ('Constituições Apostólicas', 'const-apost'),
    'hermas': ('Pastor de Hermas', 'hermas'), 'olimp': ('Olimpiodoro de Alexandria', 'olimpiodoro'), 'barn': ('Epístola de Barnabé', 'barnabe'),
    'polic': ('São Policarpo', 'policarpo'), 'ped': ('Pedro de Alexandria', 'pedro-alex'), 'tac': ('Taciano', 'taciano'),
    'eustatio': ('Santo Eustácio de Antioquia', 'eustacio'), 'mal': ('João Malalas', 'malalas'), 'cp': ('Crônica Pascal', 'cronica-pascal'),
    'sinc': ('Jorge Sincelo', 'sincelo'), 'met': ('São Metódio de Olimpo', 'metodio'), 'hip': ('Santo Hipólito', 'hipolito'),
}
ALIAS = {'crisx': 'cris', 'crisy': 'cris', 'cris1': 'cris', 'nazianzeno': 'nazianzo', 'cirilo': 'cir', 'origenes': 'orig', 'olimpiodoro': 'olimp', 'crys': 'cris', 'cyr': 'cir', 'theod': 'teodoreto'}
GMAP = {'ath': ('apologia-de-fuga', 'apologia-ad-constantium', 'contra-arianos', 'epistula-festalis', 'marcellinum', 'ad-antiochum', 'argumentum-in-psalmos', 'apologetica'),
        'bas': ('ad-julianum-tributorum', 'castigationes', 'irascuntur', 'gratiarum-actione', 'de-invidia', 'misericordia-et-judicio', 'de-paenitentia', 'famis-et-siccitatis',
                'homiliae-super-psalmos', 'attende-tibi', 'in-psalmum-', 'in-psalmum-xxviii', 'sextum-psalmum', 'fornicarios', 'moderatione'),
        'nissa': ('in-sanctum-pascha', 'sancta-lumina', 'vita-mosis', 'inscriptiones', 'perfectione-christiana', 'pythonissa', 'nissa'),
        'nazianzo': ('caesarii', 'laudem-basilii', 'heronis', 'pauperum-amore', 'de-pace', 'julianum-imperatorem'), 'cris': ('expositiones-in-psalmos', 'crisostomo'),
        'didimo': ('didimo',), 'olimp': ('olimpiodoro',), 'orig': ('origenes',)}


NOMES = {'Commentarii_in_Joannem': 'cir', 'De_adoratione_et_cultu_in_spiritu_et_veritate': 'cir', 'Commentarii_in_Lucam': 'cir',
         'In_Matthaeum': 'cris', 'In_Joannem': 'cris', 'In_Acta_apostolorum': 'cris', 'Adversus_Judaeos': 'cris', 'De_incomprehensibili_dei_natura': 'cris',
         'De_Oratione': 'orig', 'De_principiis': 'orig', 'In_Canticum_canticorum': 'nissa', 'In_Ecclesiasten': 'nissa'}


def autor_de(nome):
    if nome in NOMES:
        return AUTORES[NOMES[nome]]
    if nome.startswith('teofa-Ad-Autolycum'):
        return ('São Teófilo de Antioquia (séc. II)', 'teofilo')
    if nome.startswith('g-'):
        for k, l in GMAP.items():
            if any(x in nome for x in l):
                return AUTORES[k]
    pre = nome.split('-')[0]
    pre = ALIAS.get(pre, pre)
    if nome.startswith('g-cirilo'):
        pre = 'cir'
    if nome.startswith('dam-Sacra'):
        return ('São João Damasceno (atribuído): Sacra parallela (florilégio)', 'damasceno-sacra-parallela')
    if nome == 'maximo-PG91-10':
        return ('Pseudo-Máximo, Loci communes (florilégio, PG 91, 721–1018)', 'ps-maximo-loci-communes')
    if nome.startswith('clem-Epistula'):
        return ('São Clemente de Roma (a 2.ª carta é de autor desconhecido)', 'clemente-romano')
    if nome.startswith('clem'):
        return ('Clemente de Alexandria (c. 150–c. 215)', 'clemente-alexandrino')
    return AUTORES.get(pre, ('Autor grego a conferir (obra: ' + nome + ')', 'a-conferir'))


def arquivos():
    a = {}
    for d in sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '*'))):
        for q in sorted(glob.glob(os.path.join(d, '*.pdf.txt'))) + sorted(glob.glob(os.path.join(d, 'gregos', '*.pdf.txt'))):
            a.setdefault(os.path.basename(q)[:-8], q)
    return {k: v for k, v in a.items() if not FORA.search(k) and not k.startswith(('proc-', 'procopio'))}


def indice():
    C.pontuar('α β γ δ')
    pv = C.ler(C.baixar('', 'lxx_E-verse.csv', minimo=1000))
    cods = tuple({m for m in re.findall(r'「(\S+) \d+:\d+', pv) if m != 'Jer'})
    fundo = set()
    C._LXX.clear()
    for pal in C.lxx(cods, 1, 200).values():
        for k in range(len(pal) - 3):
            fundo.add(tuple(pal[k:k + 4]))
    C._LXX.clear()
    return {g: c for g, c in C._IDXG.items() if g not in fundo and len(c) <= 2}


_N = {}


def normw(w):
    r = _N.get(w)
    if r is None:
        r = _N[w] = G.norm(w)
    return r


def jan(t, a, b, w):
    i, j = max(0, a - w), min(len(t), b + w)
    k = max(t.rfind('. ', max(0, i - 250), a), t.rfind('· ', max(0, i - 250), a))
    ci = True
    if k >= i - 250 and k != -1:
        i, ci = k + 2, False
    m = [x for x in (t.find('. ', b + w - 100, b + w + 350), t.find('· ', b + w - 100, b + w + 350)) if x != -1]
    cf = True
    if m:
        j, cf = min(m) + 1, False
    return [i, j, i > 0 and ci, j < len(t) and cf]


def extrair(t, idx, w, funde):
    P = []
    for m in re.finditer(r'\S+', t):
        for p in normw(m.group(0)):
            P.append((p, m.start(), m.end()))
    ws = [p[0] for p in P]
    hits = [(i, idx[g]) for i in range(len(ws) - 3) for g in (tuple(ws[i:i + 4]),) if g in idx]
    regs, cur = [], []
    for h in hits + [(10 ** 9, ())]:
        if cur and h[0] - cur[-1][0] > 30:
            cnt = {}
            for i, caps in cur:
                for k in caps:
                    cnt[k] = cnt.get(k, 0) + 1
            for k, v in cnt.items():
                if v >= 3:
                    ii = [i for i, caps in cur if k in caps]
                    regs.append((P[ii[0]][1], P[min(len(P) - 1, ii[-1] + 3)][2], k, v))
            cur = []
        cur.append(h)
    por = {}
    for a, b, cap, v in sorted(regs):
        por.setdefault(cap, []).append(jan(t, a, b, w) + [a, v])
    out = []
    for cap, js in por.items():
        fund = []
        for x in sorted(js):
            if fund and x[0] <= fund[-1][1] + funde and x[1] - fund[-1][0] < 5000:
                if x[1] > fund[-1][1]:
                    fund[-1][1], fund[-1][3] = x[1], x[3]
                fund[-1][5] += x[5]
            else:
                fund.append(list(x))
        for i, j, ci, cf, a, v in fund:
            col = [m.group(0) for m in re.finditer(r'(?<![\d.])(\d{2,3})\.(\d{2,4})(?![\d.])', t[max(0, a - 20000):a]) if 1 <= int(m.group(1)) <= 161]
            out.append([cap, ('[…] ' if ci else '') + t[i:j].strip() + (' […]' if cf else ''), col[-1] if col else None, v])
    return out


def fatia(k, n):
    idx = indice()
    nomes = sorted(arquivos().items(), key=lambda x: x[0])
    # fatias de tamanho parecido
    tam = [0] * n
    grupo = {}
    for nome, q in sorted(nomes, key=lambda x: -os.path.getsize(x[1])):
        g = tam.index(min(tam))
        tam[g] += os.path.getsize(q)
        grupo[nome] = g
    res = []
    for nome, q in nomes:
        if grupo[nome] != k:
            continue
        rel = os.path.relpath(q, os.path.join(C.RAIZ, 'cache'))
        t = ' '.join(G.do_cache(rel)[0:])
        titulo = t[:0]
        with open(q, encoding='utf-8', errors='replace') as f:
            titulo = f.readline().strip() or nome
        curto = nome.startswith('dam-Sacra') or nome == 'maximo-PG91-10'
        for cap, tr, col, v in extrair(t, idx, 60 if curto else 500, 0 if curto else 200):
            res.append([nome, titulo, cap, tr, col, v])
    os.makedirs(os.path.join(C.CACHE, 'gregos'), exist_ok=True)
    json.dump(res, open(os.path.join(C.CACHE, 'gregos', f'citacoes-{k}.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print('fatia', k, sum(1 for x in grupo.values() if x == k), 'obras;', len(res), 'trechos; tamanho', tam[k])


SEMPRE = ('justino', 'clemente-romano', 'barnabe', 'ireneu')  # testemunhos deles ficam mesmo sem explicação
MARCAS = re.compile(r'τουτεστι|τουτ εστι|δηλοι|δηλον|σημαινει|αινιττ|αντι του|καλει |ονομαζει|νοησ|νοητεον|ερμην|δια τουτο|διδασκει|τουτ αν ειη|ειτα |ορας|πως |τι δε εστι|τι εστι')
_ESC = set()


def escritura():
    """4-gramas de toda a LXX."""
    if not _ESC:
        pv = C.ler(C.baixar('', 'lxx_E-verse.csv', minimo=1000))
        cods = tuple({m for m in re.findall(r'「(\S+) \d+:\d+', pv)})
        C._LXX.clear()
        for pal in C.lxx(cods, 1, 200).values():
            for k in range(len(pal) - 3):
                _ESC.add(tuple(pal[k:k + 4]))
        C._LXX.clear()
    return _ESC


def cadeia_de_citacoes(tr):
    """Trecho que só encadeia citações: quase tudo é Escritura e não há frase de explicação."""
    w = G.norm(tr)
    cob = [False] * len(w)
    for i in range(len(w) - 3):
        if tuple(w[i:i + 4]) in escritura():
            cob[i:i + 4] = [True] * 4
    f = sum(cob) / max(1, len(w))
    marcas = len(MARCAS.findall(' '.join(w)))
    return f >= 0.65 or (f >= 0.4 and marcas == 0)


# conferidos por amostra: citam de passagem, sem explicar (capítulo, arquivo, palavras do trecho sem acento)
SO_DE_PASSAGEM = [(1, 'bas-Enarratio-in-prophetam', 'βορρα'), (1, 'orig-Commentarii-in-evangelium-Joannis', 'εξαποστειλω'),
                  (1, 'Commentarii_in_Joannem', 'εξαποστειλω'), (17, 'cris', 'καμψακη')]


def gravar():
    res = []
    for p in sorted(glob.glob(os.path.join(C.CACHE, 'gregos', 'citacoes-*.json'))):
        res += json.load(open(p, encoding='utf-8'))
    POR, AUT, VISTO, FORA_CAP, CADEIAS = {}, {}, set(), [0], {}
    for nome, titulo, cap, tr, col, v in res:
        aut, slug = autor_de(nome)
        w = ' '.join(G.norm(tr))
        movido = False
        if cap == 31 and 'θυσι' in w and 'καιν' not in w:
            cap, movido = 7, True  # «não dei ordem a vossos pais sobre sacrifícios» é Jr 7,21-23, não 31,32 (conferido por amostra)
        if any(cap == c and nome.startswith(n) and x in w for c, n, x in SO_DE_PASSAGEM):
            continue
        if nome.startswith('bas-Enarratio-in-prophetam'):
            titulo = titulo + ' (Pseudo-Basílio: autoria contestada)'
        AUT[slug] = 'Autor grego não identificado' if slug == 'a-conferir' else aut
        h = hashlib.md5(''.join(G.norm(tr))[100:400].encode()).hexdigest()
        if (slug, cap, h) in VISTO or len(G.norm(tr)) < 6:
            continue
        VISTO.add((slug, cap, h))
        corpo = tr
        pt = C.pontuar(corpo)
        if not movido and pt and pt.get(cap, 0) < max(pt.values()):
            FORA_CAP[0] += 1
            continue
        if slug not in SEMPRE and slug not in ('a-conferir', 'evagrio') and cadeia_de_citacoes(corpo):
            CADEIAS.setdefault((cap, aut), []).append(f'{titulo}, ~col. {col or "?"} ({nome})')
            continue
        POR.setdefault((slug, cap), []).append((titulo, nome, v, f'**[{titulo}, ~col. {col or "?"} da PG; arquivo {nome}]**\n\n{tr}'))
    SITE = 'https://khazarzar.skeptik.net/pgm/PG_Migne/ (PDFs da «Ψηφιακή Πατρολογία»; cada bloco traz o arquivo de origem)'
    n_arq, caps_tot, ruins = 0, set(), []
    for (slug, cap), bl in sorted(list(POR.items())):
        aut = AUT[slug]
        if slug in ('evagrio', 'a-conferir', 'malalas', 'cronica-pascal', 'sincelo'):
            C.pista(cap, 'gregos-citacoes', f'{aut}: cita Jr {cap} em {"; ".join(sorted({b[0] for b in bl})[:6])} (não cortado).')
            del POR[(slug, cap)]
            continue
        if len(bl) > 8:
            ordem = sorted(range(len(bl)), key=lambda i: (-bl[i][2], i))
            ficam = set(ordem[:8])
            sobra = [b for i, b in enumerate(bl) if i not in ficam]
            bl = [b for i, b in enumerate(bl) if i in ficam]
            C.pista(cap, 'gregos-citacoes', f'{aut}: mais {len(sobra)} passagem(ns) que citam Jr {cap}, fora do teto de 8: ' +
                    '; '.join(sorted({b[3].split("]**")[0].strip("*[") for b in sobra})[:30]) + (' …' if len(sobra) > 30 else ''))
        POR[(slug, cap)] = bl
        obras = sorted({b[0] for b in bl})
        campos = G.campos(aut, 'passagens de várias obras (ver cada bloco)', f'{G.passagem(cap)}, citação reconhecida na LXX',
                          'PG e afins (alguns textos em edição moderna: citação curta); colunas aproximadas, a conferir', SITE,
                          'só os trechos que citam o capítulo, com contexto (~500 caracteres de cada lado)')
        nota = (('Só trechos em que este capítulo domina' + ('' if slug in SEMPRE else ' e que não são mera cadeia de citações (filtro por script)') + '. ') +
                f'Varredura da LXX de Jeremias em {len(obras)} obra(s): {"; ".join(obras[:12])}{"…" if len(obras) > 12 else ""}. '
                'Capítulo reconhecido por sequências de palavras da LXX (a citação pode vir por meio do NT); conferir versículo e contexto.')
        if slug in ('crisostomo', 'atanasio', 'basilio', 'justino', 'origenes'):
            nota += ' O corpus do autor traz obras espúrias ou duvidosas: conferir a atribuição.'
        C.gravar(cap, f'{slug}-passagens', f'{aut}: passagens que citam Jr {cap}', campos, '\n\n'.join(b[3] for b in bl), nota=nota)
        n_arq += 1
        caps_tot.add(cap)
        p = C.pontuar('\n'.join(b[3].split(']**', 1)[1] for b in bl))
        if not p or p.get(cap, 0) < max(p.values()):
            ruins.append((slug, cap))
    for (cap, aut), l in sorted(CADEIAS.items()):
        C.pista(cap, 'gregos-citacoes', f'{aut}: {len(l)} trecho(s) que só encadeiam citações de Jr {cap}, sem explicar: ' + '; '.join(sorted(set(l))[:12]) + (' …' if len(set(l)) > 12 else ''))
    print('fora por capítulo', FORA_CAP[0], 'cadeias', sum(map(len, CADEIAS.values())))
    C.gravar_extras('gregos-citacoes')
    for q in glob.glob(os.path.join(C.JOS, '*', 'base', '*-passagens.md')):
        slug, cap = os.path.basename(q)[:-13], int(q.split(os.sep)[-3])
        if (slug in AUT or slug in {v[1] for v in AUTORES.values()} | {'damasceno-sacra-parallela', 'ps-maximo-loci-communes', 'clemente-romano', 'clemente-alexandrino', 'teofilo'}) and (slug, cap) not in POR or slug == 'a-conferir':
            os.remove(q)
    C.finalizar()
    G.registrar('jr-gregos-citacoes.py', 'Passagens nos textos gregos do cache (PG e afins)', caps_tot, n_arq,
                f'{len({s for s, c in POR})} autores; não dominantes na medida: {len(ruins)}')
    print(n_arq, 'arquivos; caps', len(caps_tot), 'faltam', [c for c in range(1, 53) if c not in caps_tot])
    print('não dominantes', len(ruins), ruins[:30])
    import collections
    tot = collections.Counter()
    for (slug, cap), bl in POR.items():
        tot[slug] += len(bl)
    print(tot.most_common())


if sys.argv[1] == 'gravar':
    gravar()
else:
    fatia(int(sys.argv[1]), int(sys.argv[2]))
