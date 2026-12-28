"""Passagens latinas (Padres, medievais, poetas) sobre Isaías, fora dos comentários corridos (grupo lat): varredura do
Corpus Corporum em cache por sigla («Isai. XI, 2»), frase célebre ou 5 palavras da Vulgata antiga com o nome do profeta.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/is-mod-latinos.py varrer K N
    systemd-run ... is-mod-latinos.py gravar

Cada trecho é MEDIDO (Vulgata antiga por capítulo): fica quando o capítulo do arquivo é o que domina o texto citado (ou há
frase célebre dele) e o parágrafo o explica ou cita longamente; o resto vira pista. Inteiros: Agostinho civ. XVIII, 29;
XX, 21 e 30; Jerônimo, cartas 18 A e B (Is 6). Cortes APROXIMADOS.
"""
import collections, glob, importlib.util, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _isaias_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'is-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)

FORA = {7170, 9072, 11181, 10873, 8956, 11479, 11481, 11529, 8106}
BIBLIA = re.compile(r'^(Liber |Biblia|Epistola (Pauli|Petri|Joannis|Judae|Jacobi))')
COMENT = re.compile(r'(?i)(in|super) (librum )?(isaia|isaiam|canticum isaiae)|visiones Isaiae|de fide catholica')
TMP = os.path.join(C.CACHE, 'modernos')
ARQ = {}
for f in sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '**', 'cc_*.txt'), recursive=True)):
    m = re.search(r'cc_(\d+)\.txt$', f)
    if m:
        ARQ.setdefault(int(m.group(1)), f)

G5 = collections.defaultdict(set)
for c, t in list(C.vulgata_antiga().items()) + [(c, ' '.join(vs.values())) for c, vs in C.vulgata().items()]:
    w = C.norm(t)
    for i in range(len(w) - 4):
        G5[tuple(w[i:i + 5])].add(c)
G5 = {k: next(iter(v)) for k, v in G5.items() if len(v) == 1 and sum(len(x) >= 5 for x in k) >= 2}
PRIM = {k[0] for k in G5}
GAT = re.compile(r'(Isa|Isai|Isaiae|Isaiæ|Is|Esai|Esa|Esaiae|Ies)\.?\s*[,;]?\s*(c(ap)?\.\s*)?([IVXL]+|[ivxl]+|\d)')
NOTA = re.compile(r'^\s*(_{5,}|\d+: \()')
PROF = re.compile(r'Isa[iy]|Esai|[Pp]rophet')


def grupo(autor):
    for pref, g in (('Augustinus', 'agostinho'), ('Ambrosius Mediolanensis', 'ambrosio'), ('Hieronymus', 'jeronimo'), ('Cyprianus', 'cipriano'), ('Tertullianus', 'tertuliano'), ('Bernardus Claraev', 'bernardo'), ('Bonaventura', 'boaventura')):
        if autor.startswith(pref):
            return g
    if re.match(r'Gregorius I(\s+(Magnus|PP)|$)', autor):
        return 'gregorio-magno'
    if autor.startswith(('Lucifer', 'Novatianus', 'Vigilius Tapsensis', 'Julianus Aecl', 'Pelagius', 'Faustus Manich', 'Arius', 'Maximinus')):
        return 'hereges'
    if autor.startswith('Auctor incertus'):
        return 'medievais'
    if autor.startswith(('Prudentius Aurel', 'Dracontius', 'Coelius Sedulius', 'Venantius', 'Paulinus Nolanus', 'Ennodius', 'Arator', 'Petrus de Riga', 'Juvencus', 'Commodianus')):
        return 'poetas'
    if autor.startswith(('Hilarius', 'Rufinus', 'Origenes', 'Ambrosiaster', 'Maximus Taurinensis', 'Chromatius', 'Gaudentius', 'Petrus Chrysologus', 'Salvianus', 'Leo I', 'Fulgentius', 'Caesarius', 'Cassiodorus', 'Beda', 'Lactantius', 'Zeno', 'Eucherius', 'Vincentius', 'Victorinus', 'Pacianus', 'Hildefonsus', 'Prosper', 'Primasius', 'Optatus', 'Gregorius Turonensis', 'Quodvultdeus', 'Joannes Cassianus', 'Isidorus Hisp', 'Benedictus Nursi', 'Phoebadius', 'Gregorius Illiberitanus', 'Arnobius')):
        return 'padres'
    return 'medievais'


GRUPOS = {'agostinho': 'Santo Agostinho (354–430)', 'ambrosio': 'Santo Ambrósio (c. 340–397)', 'jeronimo': 'São Jerônimo (c. 347–420), fora do comentário',
          'gregorio-magno': 'São Gregório Magno (c. 540–604)', 'cipriano': 'São Cipriano de Cartago (m. 258)', 'tertuliano': 'Tertuliano (c. 160–c. 225)',
          'padres': 'Padres latinos e escritores antigos (vários)', 'bernardo': 'São Bernardo de Claraval (1090–1153)', 'boaventura': 'São Boaventura (1221–1274)',
          'medievais': 'Autores latinos medievais (vários)', 'poetas': 'Poetas latinos cristãos (vários)', 'hereges': 'Autores fora da comunhão (só pista)'}
TETO = 8
FAMOSOS = re.compile(r'(?i)marcion|civitate|testimonia|adventu|missus|iudaeos|judaeos')


# leva 2: «comenta» = depois das palavras do profeta o autor as retoma ou as explica
MARCA = re.compile(r'\b(quid|id est|hoc est|scilicet|uidelicet|intellig\w*|significa\w*|designa\w*|appella\w*|uocat|ostendi\w*|insinua\w*|nisi|quia|quasi)\b')
COMUM = set('domin dicit eius eorum meum meam tuum tuam suum suam quia quam quod enim autem sicut omnis omnes super erunt fuit est sunt populu israe terra dicen facie'.split())
G3 = {}
for c_, t_ in C.vulgata_antiga().items():
    w_ = C.norm(t_)
    G3[c_] = {tuple(w_[i:i + 3]) for i in range(len(w_) - 2)}


def comenta(c, txt):
    w = C.norm(txt)
    g3 = G3.get(c, set()) | (G3.get(9, set()) if c == 8 else set())
    pos = [i for i in range(len(w) - 2) if tuple(w[i:i + 3]) in g3]
    if not pos:
        return False
    grupos = [[pos[0]]]
    for i in pos[1:]:
        if i - grupos[-1][-1] <= 6:
            grupos[-1].append(i)
        else:
            grupos.append([i])
    for gr in grupos:
        if len(gr) < 2:
            continue
        cit = {x[:5] for x in w[gr[0]:gr[-1] + 3] if len(x) >= 4} - COMUM
        dep = w[gr[-1] + 3:gr[-1] + 123]
        # o que vem depois não pode ser só a continuação da citação
        livres = [x for k, x in enumerate(dep) if gr[-1] + 3 + k not in set(pos)]
        if len(livres) < 25:
            continue
        retoma = len(cit & {x[:5] for x in livres})
        marcas = len(MARCA.findall(' '.join(livres[:70])))
        if retoma >= 3 or (retoma >= 2 and marcas >= 1) or (retoma >= 1 and marcas >= 3):
            return True
    return False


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


def varrer(idno, f, achados):
    t = C.ler(f)
    cab = t[:900].split('\n')
    if len(cab) < 5 or cab[3].startswith('Stack'):
        return
    autor, obra = cab[3].strip(), cab[4].strip()
    if BIBLIA.match(obra) or COMENT.search(obra):
        return
    g = grupo(autor)
    pl = 'Patrologia Latina' in t[:300]
    L = C.cc_limpo(t).split('\n')
    n, i = len(L), 0
    while i < n:
        if not L[i].strip():
            i += 1; continue
        j = i
        while j + 1 < n and L[j + 1].strip():
            j += 1
        a, b, i = i, j, j + 1
        blk = L[a:b + 1]
        cru = '\n'.join(blk)
        if len(cru) < 60 or NOTA.match(blk[0]):
            continue
        txt = re.sub(r'\s+', ' ', re.sub(r'\[col\. \w+\]', ' ', cru)).strip()
        low = txt.lower()
        gat = GAT.search(txt)
        prof = PROF.search(txt)
        fix = [(c, v, m) for c, v, r in M.FRASES for m in [r.search(low)] if m] if M.LITE.search(low) else []
        if not (gat or prof or fix):
            continue
        w = C.norm(txt)
        cinco = [k for k in range(len(w) - 4) if w[k] in PRIM and tuple(w[k:k + 5]) in G5] if (prof or gat) else []
        notas = []
        k2 = b + 1
        while k2 < n and not L[k2].strip():
            k2 += 1
        if k2 < n and NOTA.match(L[k2]):
            k3 = k2
            while k3 + 1 < n and L[k3 + 1].strip():
                k3 += 1
            notas = L[k2:k3 + 1]
        cand = {}   # cap nosso -> (pri, v, via, janela)

        def add(c, v, pri, via, janela, chave):
            if c not in cand or pri < cand[c][0]:
                k = next((z for z, x in enumerate(blk) if chave and chave in x), 0)
                cand[c] = (pri, v, via, janela, a + k)

        for c0, v0, p, q, nome in M.citacoes(txt):
            for c, v in M.nossos(c0, v0):
                add(c, v, 0, f'citação «{nome}»', txt[max(0, p - 500):q + 400], nome)
        for nl in notas:
            mn = re.match(r'^\s*(\d+): \(', nl)
            if not mn:
                continue
            q = txt.find(f'[{mn.group(1)}]')
            if q < 0:
                continue
            for c0, v0, _, _, nome in M.citacoes(nl):
                for c, v in M.nossos(c0, v0):
                    add(c, v, 0, f'citação «{nome}» (nota de Migne)', txt[max(0, q - 600):q + 300], f'[{mn.group(1)}]')
        for c, v, m in fix:
            add(c, v, 1, f'frase «{" ".join(m.group(0).split())}»', txt[max(0, m.start() - 500):m.end() + 500], None)
        if cinco:
            n5 = collections.defaultdict(list)
            for k in cinco:
                n5[G5[tuple(w[k:k + 5])]].append(k)
            for c, ks in n5.items():
                trecho5 = ' '.join(w[max(0, ks[0] - 80):ks[0] + 80])
                # 7+ palavras do profeta (3 sequências), com o nome dele perto: fórmulas («et factum est uerbum domini») não bastam
                if len(ks) >= 3 and re.search(r'isai|esai', trecho5):
                    add(c, None, 2, 'texto do livro: «' + ' '.join(w[ks[0]:ks[0] + 5]) + '»', trecho5, None)
        for c, (pri, v, via, janela, anc) in cand.items():
            pts, maxp, todos = M.pontos(c, janela)
            frase = any(cc == c and r.search(janela.lower()) for cc, _, r in M.FRASES)
            explica = bool(M.EXPLICA.search(janela))
            nomeado = bool(PROF.search(janela))
            domina = (pts >= 3 and pts == maxp) or (frase and pts >= max(1, maxp - 2))
            trata = domina and (explica or pts >= 8 or (frase and nomeado))
            trata = trata and comenta(c, txt[max(0, txt.find(janela[:60])):][:3000] if janela[:60] in txt else txt)
            v2 = v or M.versiculo(c, janela)
            x, y = recorte(L, a, b, min(anc, b))
            seg = C.cortar(L, x, y + 1)
            if len(seg) > 2600:
                alvo = next((m.start() for m in M.CIT.finditer(seg)), 0)
                for cc, _, r in M.FRASES:
                    m = r.search(seg) if cc == c else None
                    if m:
                        alvo = m.start()
                        break
                ini = max(0, alvo - 900)
                seg = ('[…] ' if ini else '') + seg[ini:ini + 2400] + ' […]'
            if trata:
                sm = M.pontos(c, seg)
                if not (sm[0] >= 2 or any(cc == c and r.search(seg.lower()) for cc, _, r in M.FRASES)):
                    trata = False
            score = min(pts, 20) + 4 * explica + 3 * frase + 2 * nomeado + 3 * (pri == 0)
            achados.append(dict(g=g, c=c, v=v2, via=via, autor=autor, obra=obra, col=C.ultima_col(L, x), idno=idno, txt=seg if trata else '', pl=pl,
                                trata=trata, score=score, chave=re.sub(r'\W+', '', janela)[100:300]))


def inteiros():
    feitos = []
    for autor_rx, obra_rx, ini, fim, arq, tit, obra, pas, ed, cap, autor in (
            ('Augustinus', r'^De civitate Dei', r'CAPUT XXIX\b', r'CAPUT XXX\b', 'agostinho-civ-xviii-29', 'Santo Agostinho, De civitate Dei XVIII, 29 (as profecias de Isaías sobre Cristo e a Igreja)', 'De civitate Dei', 'XVIII, 29', 'PL 41', 53, 'Santo Agostinho (354–430)'),
            ('Augustinus', r'^De civitate Dei', r'CAPUT XXI\b', r'CAPUT XXII\b', 'agostinho-civ-xx-21', 'Santo Agostinho, De civitate Dei XX, 21 (Is 26; 48; 65–66 e o juízo)', 'De civitate Dei', 'XX, 21', 'PL 41', 66, 'Santo Agostinho (354–430)'),
            ('Augustinus', r'^De civitate Dei', r'CAPUT XXX\b', None, 'agostinho-civ-xx-30', 'Santo Agostinho, De civitate Dei XX, 30 (que Cristo virá julgar: Is 42 e 48)', 'De civitate Dei', 'XX, 30', 'PL 41', 42, 'Santo Agostinho (354–430)')):
        for idno, f in sorted(ARQ.items()):
            cab = C.ler(f)[:900].split('\n')
            if not (len(cab) > 4 and cab[3].startswith(autor_rx) and re.search(obra_rx, cab[4])):
                continue
            L = C.cc_limpo(C.ler(f)).split('\n')
            # marcas dos livros: o CAPUT do livro certo é o que tem perto a palavra esperada
            esperado = {'agostinho-civ-xviii-29': r'Isai', 'agostinho-civ-xx-21': r'Isai', 'agostinho-civ-xx-30': r'Testamenti Veteris|veteris Testamenti|Veteri'}[arq]
            a = next((z for z, l in enumerate(L) if re.search(ini, l) and re.search(esperado, '\n'.join(L[z:z + 8]))
                      and ('xx-' not in arq or re.search(r'judici|Judici|iudici', '\n'.join(L[max(0, z - 150):z + 30])))), None)
            if a is None:
                continue
            b = next((z for z in range(a + 3, len(L)) if re.search(r'CAPUT [IVXL]+\b|LIBER [IVXL]+\b', L[z])), min(a + 200, len(L)))
            corpo = C.cortar(L, a, b)
            if not (600 < len(corpo) < 40000):
                continue
            C.gravar(cap, arq, tit, {'Autor': autor, 'Obra': obra, 'Passagem': pas, 'Edição': ed + ' (Corpus Corporum)', 'Fonte': f'https://mlat.uzh.ch/browser?text={idno}', 'Cobre': 'o capítulo da obra inteiro', 'Oriental': 'não', 'Língua': 'la'}, corpo)
            feitos.append((arq, cap, idno, len(corpo)))
            break
        else:
            print('  inteiro NÃO achado:', arq)
    # Jerônimo, cartas 18 A e B
    for idno, f in sorted(ARQ.items()):
        cab = C.ler(f)[:900].split('\n')
        if not (len(cab) > 4 and cab[3].startswith('Hieronymus') and re.match(r'Epistolae|Epistulae 1-70', cab[4])):
            continue
        L = C.cc_limpo(C.ler(f)).split('\n')
        a = next((z for z, l in enumerate(L) if re.search(r'(?i)^\W*(epistola|ad damasum)?\W*XVIII\b', l.strip()) and re.search(r'(?i)seraph|Isai|Ozias', ' '.join(L[z:z + 40]))), None)
        b = next((z for z in range((a or 0) + 5, len(L)) if re.search(r'(?i)^\W*(epistola )?XIX\b', L[z].strip())), None) if a is not None else None
        if a is None or b is None:
            continue
        corpo = C.cortar(L, a, b)
        if len(corpo) > 5000:
            C.gravar(6, 'jeronimo-cartas-18a-18b', 'São Jerônimo, Cartas 18 A e B a Dâmaso (os serafins de Is 6)', {'Autor': 'São Jerônimo (c. 347–420)', 'Obra': 'Epistolae', 'Passagem': '18 A e 18 B', 'Edição': 'Corpus Corporum (PL 22 ou CSEL 54)', 'Fonte': f'https://mlat.uzh.ch/browser?text={idno}', 'Cobre': 'as duas cartas inteiras', 'Oriental': 'não', 'Língua': 'la'}, corpo)
            feitos.append(('jeronimo-18', 6, idno, len(corpo)))
            break
    else:
        print('  cartas 18 NÃO achadas')
    return feitos


if sys.argv[1] == 'varrer':
    k, N = int(sys.argv[2]), int(sys.argv[3])
    ach = []
    for z, (idno, f) in enumerate(sorted(ARQ.items())):
        if z % N == k and idno not in FORA:
            varrer(idno, f, ach)
    os.makedirs(TMP, exist_ok=True)
    json.dump(ach, open(os.path.join(TMP, f'latinos-{k}.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print(len(ach), sum(x['trata'] for x in ach))
else:
    ach = []
    for f in sorted(glob.glob(os.path.join(TMP, 'latinos-[0-9].json'))):
        ach += json.load(open(f, encoding='utf-8'))
    por = collections.defaultdict(list)
    for x in ach:
        por[(x['g'], x['c'])].append(x)
    feitos = inteiros()
    contagem = collections.defaultdict(dict)
    vistos = set()
    for g, autor in GRUPOS.items():
        caps = []
        for c in C.CAPS:
            itens = sorted(por.get((g, c), []), key=lambda x: (not x['trata'], -x['score'], x['idno']))
            sel, resto, obras, autores = [], [], collections.Counter(), collections.Counter()
            for x in itens:
                varios = g in ('padres', 'medievais', 'poetas')
                ch = (c, x['chave'])
                if ch in vistos:
                    continue
                if g != 'hereges' and x['trata'] and len(sel) < TETO and obras[x['idno']] < (2 if varios else 3) and (not varios or autores[x['autor']] < 2):
                    sel.append(x); obras[x['idno']] += 1; autores[x['autor']] += 1; vistos.add(ch)
                else:
                    resto.append(x)
            resto.sort(key=lambda x: -x['score'])
            for x in resto[:6]:
                extra = ' — fora da comunhão; não vai ao site' if g == 'hereges' else ''
                C.pista(c, 'mod-latinos', f'{x["autor"]}, {x["obra"]}, col. {x["col"]} (cc {x["idno"]}): {x["via"]}' + (f' (v. {x["v"]})' if x['v'] else '') + extra)
            if len(resto) > 6:
                C.pista(c, 'mod-latinos', f'{autor}: mais {len(resto) - 6} lugar(es) que citam ou tratam Is {c}, fora do teto.')
            if not sel:
                if g != 'hereges':
                    C.ausente(c, 'mod-latinos', f'{autor}: nenhum trecho que explique Is {c} no cache do Corpus Corporum (varredura por sigla, frase e 5 palavras).')
                continue
            caps.append(c)
            sel.sort(key=lambda x: (x['v'] or 99, x['autor'], x['obra']))
            partes = [f'**[{x["autor"]}, {x["obra"]}, {"PL " if x["pl"] else ""}col. {x["col"]} (cc {x["idno"]}); Is {c}' + (f',{x["v"]}' if x['v'] else '') + f'; achado por {x["via"]}]**\n\n' + x['txt'] for x in sel]
            C.gravar(c, f'{g}-passagens-sobre-isaias', f'{autor}: passagens sobre Isaías {c}',
                     {'Autor': autor, 'Obra': 'passagens em: ' + '; '.join(sorted({x['obra'] for x in sel}))[:600], 'Passagem': f'Is {c}; {len(sel)} trecho(s)', 'Edição': 'Patrologia Latina e outras (texto do Corpus Corporum; colunas no rótulo)',
                      'Fonte': 'https://mlat.uzh.ch/ : idno ' + ', '.join(map(str, sorted({x['idno'] for x in sel}))), 'Cobre': f'só os parágrafos que tratam de Is {c} (corte APROXIMADO)', 'Oriental': 'não', 'Língua': 'la'},
                     '\n\n'.join(partes), nota='Escolha por máquina: o capítulo foi medido pelo texto citado (Vulgata antiga); o versículo do rótulo é o mais provável. Conferir. Obras espúrias aparecem com o nome que têm na PL.')
            contagem[g][c] = len(sel)
        if g != 'hereges':
            M.registrar(f'is-mod-latinos:{g}', autor, caps, f'{sum(contagem[g].values())} trechos; escolha e corte por máquina (medida pela Vulgata antiga)')
    C.gravar_extras('mod-latinos')
    C.finalizar()
    print({g: (len(v), sum(v.values())) for g, v in contagem.items()})
    print('inteiros', feitos, len(ARQ), len(ach))
