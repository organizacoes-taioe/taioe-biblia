"""Passagens de Daniel nos textos gregos (PG e afins) já no cache: varredura por citação da LXX (>= 3 quatro-gramas exclusivos de
Daniel em 30 palavras). Os comentários corridos ficam fora (scripts próprios).
Uso, da raiz do repositório:  python3 -I -X utf8 pesquisa/ferramentas/base/dz-gregos-citacoes.py 0 4   (fatias 0..3; um JSON por fatia)
                              python3 -I -X utf8 pesquisa/ferramentas/base/dz-gregos-citacoes.py gravar"""
import glob, hashlib, importlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
G = importlib.import_module('dz-gregos-comum')
C = G.C

FORA = re.compile(r'(?i)synopsis|xii-prophetas|xii_prophetas|xii prophetas')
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


def todos_cods():
    pv = C.ler(C.baixar('', 'lxx_E-verse.csv', minimo=1000))
    return {m for m in re.findall(r'「(\S+) \d+:\d+', pv)}


def indice():
    dos = {'Hos', 'Joel', 'Amos', 'Obad', 'Jonah', 'Mic', 'Nah', 'Hab', 'Zeph', 'Hag', 'Zech', 'Mal'}
    idx = {}
    for p, M in G.LIVROS.items():
        M.pontuar('α β γ δ')
        for g, caps in M._IDXG.items():
            for c in caps:
                idx.setdefault(g, set()).add((G.ORDEM.index(p), c))
    fundo = set()
    C._LXX.clear()
    for pal in C.lxx(tuple(todos_cods() - dos), 1, 200).values():
        for k in range(len(pal) - 3):
            fundo.add(tuple(pal[k:k + 4]))
    C._LXX.clear()
    return {g: c for g, c in idx.items() if g not in fundo and len(c) <= 2}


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
    os.makedirs(os.path.join(G.CACHE, 'gregos'), exist_ok=True)
    json.dump(res, open(os.path.join(G.CACHE, 'gregos', f'citacoes-{k}.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print('fatia', k, sum(1 for x in grupo.values() if x == k), 'obras;', len(res), 'trechos; tamanho', tam[k])


SEMPRE = ('justino', 'clemente-romano', 'barnabe', 'ireneu')  # testemunhos deles ficam mesmo sem explicação
MARCAS = re.compile(r'τουτεστι|τουτ εστι|δηλοι|δηλον|σημαινει|αινιττ|αντι του|καλει |ονομαζει|νοησ|νοητεον|ερμην|δια τουτο|διδασκει|τουτ αν ειη|ειτα |ορας|πως |τι δε εστι|τι εστι')
_ESC = set()


def escritura():
    """4-gramas de toda a LXX."""
    if not _ESC:
        C._LXX.clear()
        for pal in C.lxx(tuple(todos_cods()), 1, 200).values():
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


def gravar():
    res = []
    for p in sorted(glob.glob(os.path.join(G.CACHE, 'gregos', 'citacoes-*.json'))):
        res += json.load(open(p, encoding='utf-8'))
    POR, AUT, VISTO, FORA_CAP, CADEIAS = {}, {}, set(), [0], {}
    for nome, titulo, chave, tr, col, v in res:
        liv, cap = G.ORDEM[chave[0]], chave[1]
        aut, slug = autor_de(nome)
        if nome.startswith('bas-Enarratio-in-prophetam'):
            titulo = titulo + ' (Pseudo-Basílio: autoria contestada)'
        AUT[slug] = 'Autor grego não identificado' if slug == 'a-conferir' else aut
        h = hashlib.md5(''.join(G.norm(tr))[100:400].encode()).hexdigest()
        if (slug, liv, cap, h) in VISTO or len(G.norm(tr)) < 6:
            continue
        VISTO.add((slug, liv, cap, h))
        pt = G.medir(tr)
        if pt and pt.get((liv, cap), 0) < max(pt.values()):
            FORA_CAP[0] += 1
            continue
        if slug not in SEMPRE and slug not in ('a-conferir', 'evagrio') and cadeia_de_citacoes(tr):
            CADEIAS.setdefault((liv, cap, aut), []).append(f'{titulo}, ~col. {col or "?"} ({nome})')
            continue
        POR.setdefault((slug, liv, cap), []).append((titulo, nome, v, f'**[{titulo}, ~col. {col or "?"} da PG; arquivo {nome}]**\n\n{tr}'))
    SITE = 'https://khazarzar.skeptik.net/pgm/PG_Migne/ (PDFs da «Ψηφιακή Πατρολογία»; cada bloco traz o arquivo de origem)'
    feitos = []
    for (slug, liv, cap), bl in sorted(list(POR.items())):
        M, aut, ref = G.LIVROS[liv], AUT[slug], f'{G.SIGLA[liv]} {cap}'
        if slug in ('evagrio', 'a-conferir', 'malalas', 'cronica-pascal', 'sincelo'):
            M.pista(cap, 'gregos-citacoes', f'{aut}: cita {ref} em {"; ".join(sorted({b[0] for b in bl})[:6])} (não cortado).')
            del POR[(slug, liv, cap)]
            continue
        if len(bl) > 8:
            ficam = set(sorted(range(len(bl)), key=lambda i: (-bl[i][2], i))[:8])
            sobra = [b for i, b in enumerate(bl) if i not in ficam]
            bl = [b for i, b in enumerate(bl) if i in ficam]
            M.pista(cap, 'gregos-citacoes', f'{aut}: mais {len(sobra)} passagem(ns) que citam {ref}, fora do teto de 8: ' +
                    '; '.join(sorted({b[3].split("]**")[0].strip("*[") for b in sobra})[:20]) + (' …' if len(sobra) > 20 else ''))
            POR[(slug, liv, cap)] = bl
        obras = sorted({b[0] for b in bl})
        campos = G.campos(aut, 'passagens de várias obras (ver cada bloco)', f'{ref}, citação reconhecida na LXX',
                          'PG e afins (alguns textos em edição moderna: citação curta); colunas aproximadas, a conferir', SITE,
                          'só os trechos que citam o capítulo, com contexto (~500 caracteres de cada lado)')
        nota = (('Só trechos em que este capítulo domina' + ('' if slug in SEMPRE else ' e que não são mera cadeia de citações (filtro por script)') + '. ') +
                f'Varredura da LXX dos doze em {len(obras)} obra(s): {"; ".join(obras[:12])}{"…" if len(obras) > 12 else ""}. '
                'Capítulo reconhecido por sequências de palavras da LXX (a citação pode vir por meio do NT); conferir versículo e contexto.')
        if slug in ('crisostomo', 'atanasio', 'basilio', 'justino', 'origenes'):
            nota += ' O corpus do autor traz obras espúrias ou duvidosas: conferir a atribuição.'
        G.gravar(liv, cap, f'{slug}-passagens', f'{aut}: passagens que citam {ref}', campos, '\n\n'.join(b[3] for b in bl), nota=nota)
        feitos.append((slug, liv, cap))
    for (liv, cap, aut), l in sorted(CADEIAS.items()):
        G.LIVROS[liv].pista(cap, 'gregos-citacoes', f'{aut}: {len(l)} trecho(s) que só encadeiam citações de {G.SIGLA[liv]} {cap}, sem explicar: ' + '; '.join(sorted(set(l))[:10]) + (' …' if len(set(l)) > 10 else ''))
    G.gravar_extras('gregos-citacoes')
    marca = 'por pesquisa/ferramentas/base/dz-gregos-citacoes.py'
    for q in glob.glob(os.path.join(C.RAIZ, '*', '*', 'base', '*-passagens.md')):
        partes = q.split(os.sep)
        liv = partes[-4]
        if liv in G.LIVROS and (os.path.basename(q)[:-13], liv, int(partes[-3])) not in POR and marca in C.ler(q):
            os.remove(q)
    G.registrar('dz-gregos-citacoes.py', 'Passagens nos textos gregos do cache (PG e afins)', [(l, c) for _, l, c in feitos], len(feitos),
                f'{len({x[0] for x in feitos})} autores; fora por capítulo {FORA_CAP[0]}')
    print(len(feitos), 'arquivos')
    print('sem passagem', [f'{G.SIGLA[p]} {c}' for p in G.ORDEM for c in G.LIVROS[p].CAPS if not any(x[1:] == (p, c) for x in feitos)])
    import collections
    print(collections.Counter(x[0] for x in feitos).most_common())


if __name__ != '__main__':
    pass
elif sys.argv[1] == 'gravar':
    gravar()
else:
    fatia(int(sys.argv[1]), int(sys.argv[2]))
