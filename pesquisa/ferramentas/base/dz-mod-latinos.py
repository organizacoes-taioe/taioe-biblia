#!/usr/bin/env python3
"""Passagens latinas (Padres, medievais, poetas) sobre Jeremias, fora dos comentários corridos (grupo lat): varredura do
Corpus Corporum em cache por sigla («Jer. XXXI, 31»), frase célebre ou 5 palavras da Vulgata antiga com o nome do profeta.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/dz-mod-latinos.py varrer K N
    systemd-run ... dz-mod-latinos.py gravar

Inteiros: De spiritu et littera 19–25 (31,31-34); De civ. Dei XVII, 3 e XVIII, 33. Cortes APROXIMADOS.
"""
import collections, glob, importlib.util, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'dz-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
C = M.C

FORA = {8106, 10873, 8202, 8206, 8209, 8215}
BIBLIA = re.compile(r'^(Liber |Biblia|Epistola (Pauli|Petri|Joannis|Judae|Jacobi))')
COMENT = re.compile(r'(?i)(in|super) (duodecim prophetas|prophetas minores|osee|ioel|joel|amos|abdiam|ionam|jonam|michaeam|naum|abacuc|habacuc|sophoniam|aggaeum|zachariam|malachiam)')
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
GAT = re.compile(r'(Ose[ae]?|Joel|Ioel|Amos|Am|Abd\w*|Jon|Ion|Jonae|Mich\w*|Nah|Nahum|Hab\w*|Abac\w*|Soph\w*|Agg\w*|Zach\w*|Mal\w*)\.?\s*[,;]?\s*(c(ap)?\.\s*)?([IVXL]+|[ivxl]+|\d)')
NOTA = re.compile(r'^\s*(_{5,}|\d+: \()')
PROF = re.compile(M.PROFETAS + r'|[Pp]rophet')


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
          'medievais': 'Autores latinos medievais (vários)',
          'maximo': 'São Máximo de Turim', 'poetas': 'Poetas latinos cristãos (vários)', 'hereges': 'Autores fora da comunhão (só pista)'}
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
    g3 = G3.get(c, set()) | set()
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
                if len(ks) >= 3 and re.search(M.PROFETAS.lower(), trecho5):
                    add(c, None, 2, 'texto do livro: «' + ' '.join(w[ks[0]:ks[0] + 5]) + '»', trecho5, None)
        for c, (pri, v, via, janela, anc) in cand.items():
            pts, maxp, todos = M.pontos(c, janela)
            frase = any(cc == c and r.search(janela.lower()) for cc, _, r in M.FRASES)
            explica = bool(M.EXPLICA.search(janela))
            nomeado = bool(PROF.search(janela))
            domina = (pts >= 3 and pts == maxp) or (frase and pts >= max(1, maxp - 2))
            trata = domina and (explica or pts >= 8 or (frase and nomeado))
            trata = trata and comenta(c, txt[max(0, txt.find(janela[:60])):][:3000] if janela[:60] in txt else txt)
            trata = trata or (len(janela) >= 500 and ((frase and (explica or nomeado or pts >= 3)) or (pri == 0 and explica)))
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
                if not (sm[0] >= 2 or pri == 0 or any(cc == c and r.search(seg.lower()) for cc, _, r in M.FRASES)):
                    trata = False
            score = min(pts, 20) + 4 * explica + 3 * frase + 2 * nomeado + 3 * (pri == 0)
            achados.append(dict(g=g, c=c, v=v2, via=via, autor=autor, obra=obra, col=C.ultima_col(L, x), idno=idno, txt=seg if trata else '', pl=pl,
                                trata=trata, score=score, chave=re.sub(r'\W+', '', janela)[100:300]))


def obra_linhas(idno):
    return C.cc_limpo(C.ler(ARQ[idno])).split('\n')


SERMOES = [7334, 7335, 7333, 7342, 7504, 7513, 7505, 21440, 7336, 7337, 7338, 7339, 7340, 7508, 7019, 7653, 7648, 7597, 7852, 7816, 7815, 7088, 7631]
# De civ. Dei XVIII: (capítulo romano, [(pasta, nome)] na ordem em que aparecem)
CIV = (('XXVII', []), ('XXVIII', [('oseias', r'Osee'), ('amos', r'Amos')]), ('XXX', [('miqueias', r'Michaeas'), ('jonas', r'Jonas'), ('joel', r'Jo[eë]l')]),
       ('XXXI', [('abdias', r'Abdias'), ('naum', r'Nah?um vero'), ('habacuc', r'(Ambacum|Habacuc) de ')]), ('XXXII', [('habacuc', r'Habacuc|Abacuc')]), ('XXXIII', [('sofonias', r'Sophonias')]),
       ('XXXV', [('ageu', r'Aggaeus|Aggaeum'), ('zacarias', r'Zacharias|Zachariam'), ('malaquias', r'Malachias|Malachiam')]))


def inteiros():
    feitos = []
    def um(g, arq, tit, autor, obra, pas, idno, corpo, nota=None, ed='PL (Corpus Corporum)'):
        C.gravar(g, arq, tit, {'Autor': autor, 'Obra': obra, 'Passagem': pas, 'Edição': ed, 'Fonte': f'https://mlat.uzh.ch/browser?text={idno}', 'Cobre': 'o trecho ou sermão inteiro', 'Oriental': 'não', 'Língua': 'la'}, corpo, nota=nota)
        feitos.append((arq, C.rot(g), len(corpo)))

    def cap_de(pasta, corpo):
        p = C.cap_vg(corpo, palavras=None)
        meus = {g: n for g, n in p.items() if C.pasta(g) == pasta}
        return max(meus, key=meus.get) if meus else M.G(pasta, 1)

    L = C.cc_limpo(C.ler(ARQ[21364])).split('\n')
    # livro XVIII: achado pelo capítulo que abre os profetas menores
    z28 = next((z for z, l in enumerate(L) if re.search(r'\bCAPUT XXVIII\b', l) and re.search(r'Osee', '\n'.join(L[z:z + 8]))), None)
    for num, partes in CIV:
        if not partes or z28 is None:
            continue
        z = next((z for z in range(z28, min(z28 + 900, len(L))) if re.search(rf'\bCAPUT {num}\b', L[z])), None)
        if z is None:
            print('  civ', num, 'não achado'); continue
        b = next((y for y in range(z + 2, len(L)) if re.search(r'\bCAPUT [IVXL]+\b|\bLIBER [IVXL]+\b', L[y])), min(z + 250, len(L)))
        ini = next((y for y in range(z, b) if re.match(r'\s*1\.', L[y])), z + 3)
        marcas = []
        pos = ini
        for pasta, nome in partes:
            y = next((y for y in range(pos, b) if re.search(nome, L[y])), None)
            if y is not None:
                marcas.append((y if marcas else z, pasta)); pos = y
        for k, (y, pasta) in enumerate(marcas):
            fim = marcas[k + 1][0] + 1 if k + 1 < len(marcas) else b
            corpo = C.cortar(L, y, fim)
            if len(corpo) > 300:
                um(cap_de(pasta, corpo), f'agostinho-civ-xviii-{num.lower()}-sobre-doze', f'Santo Agostinho, De civitate Dei XVIII, {C.romano(num)} ({M.NOMES[pasta]})', 'Santo Agostinho (354–430)', 'De civitate Dei', f'XVIII, {C.romano(num)}', 21364, corpo,
                   nota='Capítulo repartido por profeta na primeira menção do nome: as bordas podem trazer linhas do vizinho.')
    n = collections.Counter()
    for idno in SERMOES:
        if idno not in ARQ:
            continue
        t = C.ler(ARQ[idno])
        cab5 = t[:900].split('\n')
        autor = cab5[3].strip()
        L = C.cc_limpo(t).split('\n')
        ini = [z for z, l in enumerate(L) if re.match(r'\s*SERMO\b', l)]
        for k, z in enumerate(ini):
            fim = ini[k + 1] if k + 1 < len(ini) else min(z + 600, len(L))
            cab = ' '.join(' '.join(L[z:z + 6]).split())[:220]
            if re.search(r'(?i)\bde (jona|iona)\b|[ij]onae? (et )?(prophet|ninivit)|ninivit|de jona|prophet[ae]e? [ij]ona', cab):
                corpo = C.cortar(L, z, fim)
                if 900 < len(corpo) < 40000:
                    n['j'] += 1
                    um(cap_de('jonas', corpo), f'sermao-{idno}-{n["j"]}', f'{autor}: sermão inteiro — {cab[:110]}', autor, cab5[4].strip(), cab[:90], idno, corpo,
                       nota='Achado pelo título do sermão; obras «incertus» guardam a atribuição da PL. Conferir as fronteiras.')
    # Jerônimo, carta 53 (8): a frase sobre cada um dos Doze
    L = C.cc_limpo(C.ler(ARQ[7132])).split('\n')
    z = next((z for z, l in enumerate(L) if 'crebro nominat' in l), None)
    if z is not None:
        s = ' '.join(' '.join(L[z:z + 60]).split())
        nomes = [('oseias', r'Osee'), ('joel', r'Joel'), ('amos', r'Amos'), ('abdias', r'Abdias'), ('jonas', r'Jonas'), ('miqueias', r'Mich(ae|æ|a)?eas'), ('naum', r'Nahum|Naum'), ('habacuc', r'Habacuc|Abacuc|Ambacum'),
                 ('sofonias', r'Sophonias'), ('ageu', r'Aggaeus|Aggæus|Aggeus'), ('zacarias', r'Zacharias'), ('malaquias', r'Malachias'), ('fim', r'Isaiam, Jeremiam|Isaias, Jeremias|Isaiam,')]
        pos, marcas = 0, []
        for pasta, rx_ in nomes:
            m = re.search(rx_, s[pos:])
            if m:
                marcas.append((pos + m.start(), pasta)); pos += m.end()
        for k, (i, pasta) in enumerate(marcas):
            if pasta == 'fim':
                continue
            corpo = s[i:marcas[k + 1][0] if k + 1 < len(marcas) else i + 500]
            um(M.G(pasta, 1), 'jeronimo-epistola-53-sobre-doze', f'São Jerônimo, carta 53 a Paulino, 8: {M.NOMES[pasta]}', 'São Jerônimo (c. 347–420)', 'Epistola 53 ad Paulinum', '53, 8', 7132, '[col. 0546] ' + corpo if False else corpo)
    else:
        print('  carta 53 não achada')
    # Agostinho, carta 102, questão 6 (Jonas)
    for idno, f in sorted(ARQ.items()):
        cab5 = C.ler(f)[:900].split('\n')
        if not (len(cab5) > 4 and cab5[3].startswith('Augustinus') and re.match(r'Epist', cab5[4])):
            continue
        L = C.cc_limpo(C.ler(f)).split('\n')
        a = next((z for z, l in enumerate(L) if re.search(r'QUAESTIO (SEXTA|VI)\b', l) and re.search(r'Jon', ' '.join(L[z:z + 10]))), None)
        if a is not None:
            b = next((y for y in range(a + 5, len(L)) if re.search(r'\bEPISTOLA [CIVXL]+\b', L[y])), a + 150)
            um(M.G('jonas', 2), 'agostinho-epistola-102-q6', 'Santo Agostinho, carta 102, questão 6 (Jonas no ventre do peixe)', 'Santo Agostinho (354–430)', 'Epistola 102', 'q. 6', idno, C.cortar(L, a, b))
            break
    else:
        print('  ep. 102 não achada')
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
                C.pista(c, 'mod-latinos', f'{autor}: mais {len(resto) - 6} lugar(es) que citam ou tratam {C.rot(c)}, fora do teto.')
            if not sel:
                if g != 'hereges':
                    C.ausente(c, 'mod-latinos', f'{autor}: nenhum trecho que explique {C.rot(c)} no cache do Corpus Corporum (varredura por sigla, frase e 5 palavras).')
                continue
            caps.append(c)
            sel.sort(key=lambda x: (x['v'] or 99, x['autor'], x['obra']))
            partes = [f'**[{x["autor"]}, {x["obra"]}, {"PL " if x["pl"] else ""}col. {x["col"]} (cc {x["idno"]}); {C.rot(c)}' + (f',{x["v"]}' if x['v'] else '') + f'; achado por {x["via"]}]**\n\n' + x['txt'] for x in sel]
            C.gravar(c, f'{g}-passagens-sobre-doze', f'{autor}: passagens sobre {C.nome(c)}',
                     {'Autor': autor, 'Obra': 'passagens em: ' + '; '.join(sorted({x['obra'] for x in sel}))[:600], 'Passagem': f'{C.rot(c)}; {len(sel)} trecho(s)', 'Edição': 'Patrologia Latina e outras (texto do Corpus Corporum; colunas no rótulo)',
                      'Fonte': 'https://mlat.uzh.ch/ : idno ' + ', '.join(map(str, sorted({x['idno'] for x in sel}))), 'Cobre': f'só os parágrafos que tratam de {C.rot(c)} (corte APROXIMADO)', 'Oriental': 'não', 'Língua': 'la'},
                     '\n\n'.join(partes), nota='Escolha por máquina: o capítulo foi medido pelo texto citado (Vulgata antiga); o versículo do rótulo é o mais provável. Conferir. Obras espúrias aparecem com o nome que têm na PL.')
            contagem[g][c] = len(sel)
        if g != 'hereges':
            M.registrar(f'dz-mod-latinos:{g}', autor, caps, f'{sum(contagem[g].values())} trechos; escolha e corte por máquina (medida pela Vulgata antiga)')
    C.gravar_extras('mod-latinos')
    C.finalizar()
    print({g: (len(v), sum(v.values())) for g, v in contagem.items()})
    print('inteiros', feitos, len(ARQ), len(ach))
