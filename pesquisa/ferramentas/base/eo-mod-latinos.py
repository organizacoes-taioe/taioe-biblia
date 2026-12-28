"""Passagens latinas (Padres, medievais, poetas) que citam o Eclesiástico: varredura de todo o cache do Corpus Corporum,
por SIGLA e por FRASE (frase própria ou 5 palavras seguidas da Vulgata antiga/NV), na mesma passagem.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/eo-mod-latinos.py varrer K N   (K de 0 a N-1)
    systemd-run ... eo-mod-latinos.py gravar        # depois eo-mod-miolo.py

Ficam fora os comentários corridos ao livro (grupo lat). Inteiros: De gratia et libero arbitrio 2 (cap. 15), De civitate Dei XIV, 13 (cap. 10).
Cortes APROXIMADOS.
"""
import collections, glob, importlib.util, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _eclesiastico_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'eo-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)

FORA = {8106}
BIBLIA = re.compile(r'^(Liber |Biblia)')
COMENT = re.compile(r'(?i)(in|super) (librum )?(iesu filii sirach|ecclesiasticum(?! theologi))')
TMP = os.path.join(C.CACHE, 'modernos')
ARQ = {}
for f in sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '**', 'cc_*.txt'), recursive=True)):
    m = re.search(r'cc_(\d+)\.txt$', f)
    if m:
        ARQ.setdefault(int(m.group(1)), f)

VV = M.vg_versos()
STOP = set('quia quod quae quam sicut enim autem etiam omnia omnis omnibus ergo igitur dicit dixit homo hominis hominem homini hominum nihil neque esse erit sunt fuit ille illa illud ipse ipsa eius eorum quoque atque super inter'.split())


def radicais(w):
    return {x[:5] for x in w if len(x) >= 4 and x not in STOP}


VERS = {cv: radicais(C.norm(t)) for cv, t in VV.items()}
DF = collections.Counter(x for s in VERS.values() for x in s)
PORCAP = collections.defaultdict(list)
for c, v in VERS:
    PORCAP[c].append(v)


def conferir(cap, v, rad):
    """Melhor versículo do capítulo (e das bordas) pelas palavras em comum: (pontos, n, cap, v)."""
    cand = [(cap, x) for x in PORCAP[cap]]
    if cap > 1:
        u = max(PORCAP[cap - 1]); cand += [(cap - 1, u), (cap - 1, u - 1)]
    if cap < 51:
        cand += [(cap + 1, 1), (cap + 1, 2)]
    melhor = (0.0, 0, cap, v)
    for c, x in cand:
        com = VERS.get((c, x), set()) & rad
        if not com:
            continue
        p = sum(1.0 / DF[r] ** .5 for r in com)
        if v and c == cap and abs(x - v) <= 1:
            p *= 2
        if c != cap:
            p *= .6
        if p > melhor[0]:
            melhor = (p, len(com), c, x)
    return melhor


def grupo(autor):
    for pref, g in (('Augustinus', 'agostinho'), ('Ambrosius Mediolanensis', 'ambrosio'), ('Hieronymus', 'jeronimo'), ('Cyprianus', 'cipriano'), ('Joannes Cassianus', 'cassiano-isidoro'), ('Isidorus Hisp', 'cassiano-isidoro'), ('Benedictus Nursi', 'bento'), ('Bernardus Claraev', 'bernardo')):
        if autor.startswith(pref):
            return g
    if re.match(r'Gregorius I(\s+(Magnus|PP)|$)', autor):
        return 'gregorio-magno'
    if autor.startswith(('Lucifer', 'Novatianus', 'Vigilius Tapsensis', 'Julianus Aecl', 'Pelagius')):
        return 'hereges'
    if autor.startswith('Auctor incertus') or 'Prudentius Trecensis' in autor:
        return 'medievais'
    if autor.startswith(('Prudentius', 'Dracontius', 'Coelius Sedulius', 'Venantius', 'Paulinus Nolanus', 'Aldhelmus', 'Ennodius', 'Arator', 'Avitus', 'Petrus de Riga')):
        return 'poetas'
    if autor.startswith(('Tertullianus', 'Hilarius', 'Rufinus', 'Origenes', 'Ambrosiaster', 'Maximus Taurinensis', 'Chromatius', 'Gaudentius', 'Petrus Chrysologus', 'Salvianus', 'Leo I', 'Fulgentius', 'Caesarius', 'Cassiodorus', 'Beda', 'Lactantius', 'Zeno', 'Eucherius', 'Sulpicius', 'Vincentius', 'Victorinus', 'Pacianus', 'Hildefonsus', 'Prosper', 'Primasius', 'Optatus', 'Paulinus Mediolanensis', 'Gregorius Turonensis', 'Quodvultdeus', 'Paterius', 'Benedictus Anianensis')):
        return 'padres'
    return 'medievais'


GRUPOS = {'agostinho': ('Santo Agostinho (354–430)', 4), 'ambrosio': ('Santo Ambrósio (c. 340–397)', 5), 'jeronimo': ('São Jerônimo (c. 347–420)', 5),
          'gregorio-magno': ('São Gregório Magno (c. 540–604)', 6), 'cipriano': ('São Cipriano de Cartago (m. 258)', 6), 'cassiano-isidoro': ('Cassiano e Santo Isidoro', 5),
          'bento': ('São Bento (c. 480–547), Regra', 8), 'bernardo': ('São Bernardo de Claraval (1090–1153)', 4), 'padres': ('Padres latinos e escritores antigos (vários)', 3),
          'medievais': ('Autores latinos medievais (vários)', 2), 'poetas': ('Poetas latinos cristãos (vários)', 3), 'hereges': ('Autores fora da comunhão (só pista)', 0)}
TETO = 12

# 5-gramas: Vulgata antiga + NV, só os de um capítulo e com 2+ palavras de 5+ letras
G = collections.defaultdict(set)
for (c, v), t in list(VV.items()) + [((c, v), t) for c, vs in C.vulgata().items() for v, t in vs.items()]:
    pass
for c, t in C.vulgata_antiga().items():
    w = C.norm(t)
    for i in range(len(w) - 4):
        G[tuple(w[i:i + 5])].add(c)
for c, vs in C.vulgata().items():
    w = C.norm(' '.join(vs.values()))
    for i in range(len(w) - 4):
        G[tuple(w[i:i + 5])].add(c)
G = {k: next(iter(v)) for k, v in G.items() if len(v) == 1 and sum(len(x) >= 5 for x in k) >= 2}
PRIM = {k[0] for k in G}
GAT = re.compile(r'Eccli|Ecclus|Ecclesiastic[ioum]|Sirac|Sir\.|Eccle?\.')
NOTA = re.compile(r'^\s*(_{5,}|\d+: \()')
LITE_W = re.compile(r'sapientia a domino|servitutem|seruitutem|receptibiles|duplici corde|altiora te|amat periculum|ardentem|tardes|amicus fidelis|novissima|nouissima|superbit|superbiae hominis|omnis peccati|ante mortem|picem|speciosa laus|consilii|uita et mors|vita et mors|aquam et ignem|omnia simul|concupiscentias tuas|paulatim|peccasti|in luctu|iurationi|altissimi prod|ante saecula|pulchrae dilectionis|esurient|elucidant|initium factum|figuli|nocenti|animae tuae|sine macula|transgredi|sine consilio|otiositas|nubes|nostri, deus|medicum|medicinam|medicamenta|quid est hoc|iugum grave|iugum graue|o mors|iniquitas viri|iniquitas uiri|viros gloriosos|uiros gloriosos|sacerdos magnus|dilectus deo|quasi ignis|stella matutina', re.I)


def recorte(L, a, b, i, limite=2200):
    if sum(len(x) + 1 for x in L[a:b + 1]) <= limite:
        return a, b
    x, y, soma = i, i, len(L[i])
    while soma < limite and (x > a or y < b):
        if x > a:
            x -= 1; soma += len(L[x]) + 1
        if y < b and soma < limite:
            y += 1; soma += len(L[y]) + 1
    return x, y


def varrer(idno, f, achados, desc):
    t = C.ler(f)
    cab = t[:900].split('\n')
    if len(cab) < 5 or cab[3].startswith('Stack'):
        return
    autor, obra = cab[3].strip(), cab[4].strip()
    if (BIBLIA.match(obra) and autor.startswith('Hieronymus')) or COMENT.search(obra):
        desc['obra fora (Bíblia ou comentário ao livro): ' + autor[:30] + ' ' + obra[:40]] += 1
        return
    g = grupo(autor)
    pl = 'Patrologia Latina' in t[:300]
    L = C.cc_limpo(t).split('\n')
    n, i, col = len(L), 0, None
    while i < n:
        if not L[i].strip():
            i += 1; continue
        j = i
        while j + 1 < n and L[j + 1].strip():
            j += 1
        a, b, i = i, j, j + 1
        blk = L[a:b + 1]
        cru = '\n'.join(blk)
        if len(cru) < 40 or NOTA.match(blk[0]):
            continue
        txt = re.sub(r'\s+', ' ', re.sub(r'\[col\. \w+\]', ' ', cru)).strip()
        low = txt.lower()
        gat = GAT.search(cru)
        w = C.norm(txt)
        cinco = [k for k in range(len(w) - 4) if w[k] in PRIM and tuple(w[k:k + 5]) in G]
        fix = [(c, v, m) for c, v, r in M.FRASES for m in [r.search(low)] if m] if LITE_W.search(low) else []
        if not (gat or cinco or fix):
            continue
        notas = []
        k2 = b + 1
        while k2 < n and not L[k2].strip():
            k2 += 1
        if k2 < n and NOTA.match(L[k2]):
            k3 = k2
            while k3 + 1 < n and L[k3 + 1].strip():
                k3 += 1
            notas = L[k2:k3 + 1]
        hits = {}

        def add(c, v, pri, via, chave):
            if c not in hits or pri < hits[c][0]:
                k = next((z for z, x in enumerate(blk) if chave and chave in x), 0)
                hits[c] = (pri, v, via, a + k)

        def cit(m, janela, extra, chave):
            c = M.numero(m.group('c'))
            if not c:
                return
            amb = m.group('sig') in ('Eccl', 'Eccle')
            v = int(m.group('v')) if m.group('v') else None
            _, ncom, c2, v2 = conferir(c, v, radicais(C.norm(janela)))
            nome = ' '.join(m.group(0).split())
            if amb:
                if ncom >= 3 and c2 == c:
                    add(c, v2, 0, f'citação «{nome}»{extra}, confirmada pelo texto', chave)
                return
            if ncom >= 2 or (v and ncom >= 1 and abs(v2 - v) <= 1 and c2 == c):
                if v and c2 == c and abs(v2 - v) > 2:
                    v2 = v
                add(c2, v2, 0, f'citação «{nome}»{extra}, confirmada pelo texto', chave)
            elif v:
                add(c, v, 2, f'citação «{nome}»{extra}, SÓ pela sigla (texto não confere)', chave)

        for m in M.CIT.finditer(txt):
            cit(m, txt[max(0, m.start() - 450):m.end() + 250], '', m.group(0))
        for nl in notas:
            mn = re.match(r'^\s*(\d+): \(', nl)
            m = M.CIT.search(nl)
            if mn and m:
                marca = f'[{mn.group(1)}]'
                q = txt.find(marca)
                if q >= 0:
                    cit(m, txt[max(0, q - 450):q + 120], ' (nota de Migne)', marca)
        for c, v, m in fix:
            if c not in hits or hits[c][0] > 1:
                hits[c] = (1, v, f'frase «{" ".join(m.group(0).split())}»', a)
        if cinco:
            n5 = collections.defaultdict(list)
            for k in cinco:
                n5[G[tuple(w[k:k + 5])]].append(k)
            for c, ks in n5.items():
                # 6+ palavras seguidas sem sigla; com o nome do livro no parágrafo bastam 5
                seguidas = any(k + 1 in ks for k in ks)
                if c not in hits and (seguidas or len(ks) >= 2 or gat):
                    _, _, c2, v2 = conferir(c, None, radicais(w[max(0, ks[0] - 6):ks[0] + 12]))
                    add(c, v2 if c2 == c else None, 1.5 if seguidas else 1.8, 'texto do livro citado: «' + ' '.join(w[ks[0]:ks[0] + 5]) + '»', None)
        cols = re.findall(r'\[col\. (\w+)\]', cru)
        for c, (pri, v, via, anc) in hits.items():
            x, y = recorte(L, a, b, min(anc, b))
            seg = C.cortar(L, x, y + 1)
            if len(seg) > 2600:   # linha única gigante
                pos = max(0, next((m.start() for m in M.CIT.finditer(seg)), 0) - 1200)
                seg = ('[…] ' if pos else '') + seg[pos:pos + 2400] + ' […]'
            if notas and 'nota de Migne' in via:
                seg += '\n\n' + '\n'.join(z for z in notas if M.CIT.search(z))[:500]
            achados.append(dict(g=g, c=c, pri=pri, v=v, via=via, autor=autor, obra=obra, col=C.ultima_col(L, x), idno=idno, txt=seg, pl=pl, amarra=bool(gat)))


def inteiros():
    feitos = []
    for rot_autor, rx_obra, ini, fim, arq, tit, obra, pas, ed, cap in (
            ('Augustinus', r'De gratia et libero arbitrio', r'CAPUT II\b', r'CAPUT IV\b', 'agostinho-gratia-libero-arbitrio-2-3', 'Santo Agostinho, De gratia et libero arbitrio II–III (Eclo 15,11-18 e o livre-arbítrio)', 'De gratia et libero arbitrio', 'II–III', 'PL 44', 15),
            ('Augustinus', r'De civitate Dei', r'CAPUT XIII\b', r'CAPUT XIV\b', 'agostinho-civ-xiv-13', 'Santo Agostinho, De civitate Dei XIV, 13 (a soberba, princípio de todo pecado: Eclo 10,15)', 'De civitate Dei', 'XIV, 13', 'PL 41', 10)):
        for idno, f in sorted(ARQ.items()):
            cab = C.ler(f)[:900].split('\n')
            if not (cab[3].startswith(rot_autor) and re.search(rx_obra, cab[4])):
                continue
            L = C.cc_limpo(C.ler(f)).split('\n')
            txt = '\n'.join(L)
            if 'civ' in arq:
                a = None
                for m in re.finditer(r'omnis\s+peccati\s+superbia', txt):
                    k = txt[:m.start()].count('\n')
                    z = next((z for z in range(k, max(0, k - 120), -1) if re.match(r'\s*CAPUT [XVIL]+\b', L[z])), None)
                    if z is not None and re.match(r'\s*CAPUT XIII\b', L[z]):
                        a = z
                        break
            else:
                a = next((z for z, l in enumerate(L) if re.search(ini, l)), None)
            if a is None:
                continue
            b = next((z for z in range(a + 3, len(L)) if re.search(fim, L[z])), min(a + 150, len(L)))
            corpo = C.cortar(L, a, b)
            if len(corpo) < 800 or len(corpo) > 25000:
                continue
            C.gravar(cap, arq, tit, {'Autor': 'Santo Agostinho (354–430)', 'Obra': obra, 'Passagem': pas, 'Edição': ed + ' (Corpus Corporum)', 'Fonte': f'https://mlat.uzh.ch/browser?text={idno}', 'Cobre': 'os capítulos da obra inteiros', 'Oriental': 'não', 'Língua': 'la'}, corpo)
            feitos.append((arq, idno, len(corpo)))
            break
        else:
            print('  inteiro NÃO achado:', arq)
    return feitos


if sys.argv[1] == 'varrer':
    k, N = int(sys.argv[2]), int(sys.argv[3])
    ach, desc = [], collections.Counter()
    for z, (idno, f) in enumerate(sorted(ARQ.items())):
        if z % N == k and idno not in FORA:
            varrer(idno, f, ach, desc)
    os.makedirs(TMP, exist_ok=True)
    json.dump(ach, open(os.path.join(TMP, f'latinos-{k}.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print(len(ach), list(desc)[:20])
else:
    ach = []
    for f in sorted(glob.glob(os.path.join(TMP, 'latinos-[0-9].json'))):
        ach += json.load(open(f, encoding='utf-8'))
    por = collections.defaultdict(list)
    for x in ach:
        por[(x['g'], x['c'])].append(x)
    feitos = inteiros()
    contagem = collections.defaultdict(dict)
    vistos_txt = set()
    for g, (autor, por_obra) in GRUPOS.items():
        caps = []
        for c in C.CAPS:
            itens = por.get((g, c), [])
            if g == 'hereges':
                for x in itens[:6]:
                    C.pista(c, 'mod-latinos', f'{x["autor"]}, {x["obra"]} (cc {x["idno"]}, col. {x["col"]}): {x["via"]} — só pista (fora da comunhão; não vai ao site)')
                continue
            itens.sort(key=lambda x: (x['pri'], not x['amarra'], x['v'] or 99, x['idno']))
            obras, autores, sel, resto = collections.Counter(), collections.Counter(), [], []
            for x in itens:
                ch = (c, re.sub(r'\[col\. \w+\]|\s+', '', x['txt'])[60:260])
                if ch in vistos_txt:
                    continue
                teto_a = 3 if g in ('padres', 'medievais', 'poetas') else TETO
                if len(sel) < TETO and obras[x['idno']] < por_obra and autores[x['autor']] < teto_a:
                    sel.append(x); obras[x['idno']] += 1; autores[x['autor']] += 1; vistos_txt.add(ch)
                else:
                    resto.append(x)
            if not sel:
                C.ausente(c, 'mod-latinos', f'{autor}: nenhuma passagem localizada sobre Eclo {c} no cache do Corpus Corporum (sigla ou frase).')
                continue
            caps.append(c)
            sel.sort(key=lambda x: (x['autor'], x['obra'], x['col'] or ''))
            partes = [f'**[{x["autor"]}, {x["obra"]}, {"PL " if x["pl"] else ""}col. {x["col"]} (cc {x["idno"]}); Eclo {c}' + (f',{x["v"]}' if x['v'] else '') + f'; achado por {x["via"]}]**\n\n' + x['txt'] for x in sel]
            C.gravar(c, f'{g}-passagens-sobre-eclesiastico', f'{autor}: passagens sobre Eclesiástico {c}',
                     {'Autor': autor, 'Obra': 'passagens em: ' + '; '.join(sorted({x['obra'] for x in sel})), 'Passagem': f'Eclo {c}; {len(sel)} trecho(s)', 'Edição': 'Patrologia Latina e outras (texto do Corpus Corporum; colunas no rótulo)',
                      'Fonte': 'https://mlat.uzh.ch/ : idno ' + ', '.join(map(str, sorted({x['idno'] for x in sel}))), 'Cobre': f'só os parágrafos que citam Eclo {c} (corte APROXIMADO)', 'Oriental': 'não', 'Língua': 'la'},
                     '\n\n'.join(partes), nota='Corte APROXIMADO: parágrafo em que o autor cita o livro; o versículo é o mais provável pela Vulgata antiga (texto de Stuttgart; a numeração da Sisto-Clementina e da NV difere): conferir. Obras espúrias aparecem com o nome que têm na PL.')
            for x in resto[:10]:
                C.pista(c, 'mod-latinos', f'{x["autor"]}, {x["obra"]}, col. {x["col"]} (cc {x["idno"]}): {x["via"]}')
            if len(resto) > 10:
                C.pista(c, 'mod-latinos', f'{autor}: mais {len(resto) - 10} passagem(ns) sobre Eclo {c} fora do teto (rodar o script sem teto).')
            contagem[g][c] = (len(sel), len(itens))
        if g != 'hereges':
            M.registrar(f'eo-mod-latinos:{g}', autor, caps, f'{sum(v[0] for v in contagem[g].values())} trechos gravados de {sum(v[1] for v in contagem[g].values())}; varredura por sigla e por frase/5 palavras; corte aproximado')
    C.gravar_extras('mod-latinos')
    C.finalizar()
    for g in contagem:
        print(g, len(contagem[g]), sum(v[0] for v in contagem[g].values()), sum(v[1] for v in contagem[g].values()))
    print('inteiros', feitos, len(ARQ))
