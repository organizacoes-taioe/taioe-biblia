#!/usr/bin/env python3
"""Passagens latinas (Padres, medievais, poetas) sobre Ezequiel, fora dos comentários corridos (grupo lat): varredura do
Corpus Corporum em cache por sigla («Ezech. XXXIII, 11»), frase célebre da Vulgata ou 5 palavras da Vulgata antiga com o nome do profeta.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ez-mod-latinos.py varrer K N
    systemd-run ... ez-mod-latinos.py gravar

Inteiros: Agostinho, Sermões 46 e 47 (Ez 34) e De gratia et libero arbitrio 14 (Ez 36); Tertuliano, De resurrectione 29–32 (Ez 37);
Ambrósio, De institutione virginis 8–9 (Ez 44,2). Cortes APROXIMADOS.
"""
import collections, glob, importlib.util, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _ezequiel_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'ez-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)

FORA = {21347, 21412, 11553, 10873, 8106, 8206, 8215, 8202, 8209, 7182, 7202}
BIBLIA = re.compile(r'^(Liber |Biblia|Epistola (Pauli|Petri|Joannis|Judae|Jacobi))')
COMENT = re.compile(r'(?i)(in|super) (h?[ij]?ezechiel)|in [uv]isionem ezechielis')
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
GAT = re.compile(r'(Hiezechiel|Ezechiel|Hiezech|Iezech|Ezech|Ezec|Eze|Hiez|Iez|Ez)\.?\s*[,;]?\s*(c(ap)?\.\s*)?([IVXL]+|[ivxl]+|\d)')
NOTA = re.compile(r'^\s*(_{5,}|\d+: \()')
PROF = re.compile(r'[Ee]zechiel|[Pp]rophet')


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
    g3 = G3.get(c, set()) | (G3.get(20, set()) if c == 21 else set())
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
    pula = [(x, y) for x, y in faixas(idno, L).values()]
    while i < n:
        if not L[i].strip():
            i += 1; continue
        j = i
        while j + 1 < n and L[j + 1].strip():
            j += 1
        a, b, i = i, j, j + 1
        if any(x <= a < y for x, y in pula):
            continue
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
                if len(ks) >= 3 and re.search(r'ezechiel', trecho5):
                    add(c, None, 2, 'texto do livro: «' + ' '.join(w[ks[0]:ks[0] + 5]) + '»', trecho5, None)
        for c, (pri, v, via, janela, anc) in cand.items():
            pts, maxp, todos = M.pontos(c, janela)
            frase = any(cc == c and r.search(janela.lower()) for cc, _, r in M.FRASES)
            explica = bool(M.EXPLICA.search(janela))
            nomeado = bool(PROF.search(janela))
            domina = (pts >= 3 and pts == maxp) or (frase and pts >= max(1, maxp - 2))
            com = domina and comenta(c, txt[max(0, txt.find(janela[:60])):][:3000] if janela[:60] in txt else txt)
            trata = com and (explica or pts >= 8 or (frase and nomeado))
            # citação ou frase célebre seguida de explicação (mais folgado que em Jeremias)
            pos = -1
            for cc, _, r in M.FRASES:
                mm = r.search(janela.lower()) if cc == c else None
                if mm:
                    pos = mm.start()
                    break
            if pos < 0 and pri == 0:
                mm = M.CIT.search(janela)
                pos = max(0, mm.start() - 150) if mm else -1
            if pos >= 0:
                dep = janela[pos:pos + 700].lower()
                if len(MARCA.findall(dep)) >= 2 or M.EXPLICA.search(dep):
                    trata = True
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
                if not (sm[0] >= 2 or any(cc == c and r.search(seg.lower()) for cc, _, r in M.FRASES) or any(c == n for c0, v0, *_ in M.citacoes(seg) for n, _v in M.nossos(c0, v0))):
                    trata = False
            score = min(pts, 20) + 8 * com + 4 * explica + 3 * frase + 2 * nomeado + 3 * (pri == 0)
            achados.append(dict(g=g, c=c, v=v2, via=via, autor=autor, obra=obra, col=C.ultima_col(L, x), idno=idno, txt=seg if trata else '', pl=pl,
                                trata=trata, score=score, chave=re.sub(r'\W+', '', janela)[100:300]))


def obra_linhas(idno):
    return C.cc_limpo(C.ler(ARQ[idno])).split('\n')


def achar(L, rx, de=0):
    return next((z for z in range(de, len(L)) if re.search(rx, L[z])), None)


FAIXAS = {7334: {'agostinho-sermo-46': (r'^\s*SERMO XLVI \.', r'^\s*SERMO XLVII \.'), 'agostinho-sermo-47': (r'^\s*SERMO XLVII \.', r'^\s*SERMO XLVIII \.')},
          75: {'tertuliano-resurrectione-29-32': (r'CAPUT XXIX\b', r'CAPUT XXXIII\b')},
          21372: {'ambrosio-institutione-8-9': (r'CAPUT VIII\b', r'CAPUT X\b')},
          7476: {'agostinho-gratia-14': (r'CAPUT XIV\b', r'CAPUT XV\b')}}


def faixas(idno, L):
    out = {}
    for nome, (ri, rf) in FAIXAS.get(idno, {}).items():
        x = achar(L, ri)
        y = achar(L, rf, x + 1) if x is not None else None
        if y is not None:
            out[nome] = (x, y)
    return out


def inteiros():
    feitos = []
    INFO = {'agostinho-sermo-46': (34, 'Santo Agostinho (354–430)', 'Santo Agostinho, Sermão 46, De pastoribus (Ez 34,1-16)', 'Sermo 46', 'PL 38'),
            'agostinho-sermo-47': (34, 'Santo Agostinho (354–430)', 'Santo Agostinho, Sermão 47, De ovibus (Ez 34,17-31)', 'Sermo 47', 'PL 38'),
            'agostinho-gratia-14': (36, 'Santo Agostinho (354–430)', 'Santo Agostinho, De gratia et libero arbitrio 14 (o coração de pedra, Ez 11,19; 36,22-32)', 'De gratia et libero arbitrio, cap. 14', 'PL 44'),
            'tertuliano-resurrectione-29-32': (37, 'Tertuliano (c. 160–c. 225)', 'Tertuliano, De resurrectione carnis 29–32 (os ossos secos, Ez 37,1-14)', 'De resurrectione carnis, caps. 29–32', 'PL 2'),
            'ambrosio-institutione-8-9': (44, 'Santo Ambrósio (c. 340–397)', 'Santo Ambrósio, De institutione virginis 8–9 (a porta fechada, Ez 44,2)', 'De institutione virginis, caps. 8–9', 'PL 16')}
    for idno, fx in FAIXAS.items():
        L = obra_linhas(idno)
        achadas = faixas(idno, L)
        for arq in fx:
            if arq not in achadas:
                print('  inteiro NÃO achado:', arq); continue
            x, y = achadas[arq]
            corpo = C.cortar(L, x, y)
            cap, autor, tit, pas, ed = INFO[arq]
            C.gravar(cap, arq, tit, {'Autor': autor, 'Obra': pas.split(',')[0], 'Passagem': pas, 'Edição': ed + ' (Corpus Corporum)', 'Fonte': f'https://mlat.uzh.ch/browser?text={idno}', 'Cobre': 'o sermão ou os capítulos inteiros', 'Oriental': 'não', 'Língua': 'la'}, corpo,
                     nota='Conferir na fonte as fronteiras.')
            feitos.append((arq, cap, len(corpo)))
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
                C.pista(c, 'mod-latinos', f'{autor}: mais {len(resto) - 6} lugar(es) que citam ou tratam Ez {c}, fora do teto.')
            if not sel:
                if g != 'hereges':
                    C.ausente(c, 'mod-latinos', f'{autor}: nenhum trecho que explique Ez {c} no cache do Corpus Corporum (varredura por sigla, frase e 5 palavras).')
                continue
            caps.append(c)
            sel.sort(key=lambda x: (x['v'] or 99, x['autor'], x['obra']))
            partes = [f'**[{x["autor"]}, {x["obra"]}, {"PL " if x["pl"] else ""}col. {x["col"]} (cc {x["idno"]}); Ez {c}' + (f',{x["v"]}' if x['v'] else '') + f'; achado por {x["via"]}]**\n\n' + x['txt'] for x in sel]
            C.gravar(c, f'{g}-passagens-sobre-ezequiel', f'{autor}: passagens sobre Ezequiel {c}',
                     {'Autor': autor, 'Obra': 'passagens em: ' + '; '.join(sorted({x['obra'] for x in sel}))[:600], 'Passagem': f'Ez {c}; {len(sel)} trecho(s)', 'Edição': 'Patrologia Latina e outras (texto do Corpus Corporum; colunas no rótulo)',
                      'Fonte': 'https://mlat.uzh.ch/ : idno ' + ', '.join(map(str, sorted({x['idno'] for x in sel}))), 'Cobre': f'só os parágrafos que tratam de Ez {c} (corte APROXIMADO)', 'Oriental': 'não', 'Língua': 'la'},
                     '\n\n'.join(partes), nota='Escolha por máquina: o capítulo foi medido pelo texto citado (Vulgata antiga); o versículo do rótulo é o mais provável. Conferir. Obras espúrias aparecem com o nome que têm na PL.')
            contagem[g][c] = len(sel)
        if g != 'hereges':
            M.registrar(f'ez-mod-latinos:{g}', autor, caps, f'{sum(contagem[g].values())} trechos; escolha e corte por máquina (medida pela Vulgata antiga)')
    C.gravar_extras('mod-latinos')
    C.finalizar()
    print({g: (len(v), sum(v.values())) for g, v in contagem.items()})
    print('inteiros', feitos, len(ARQ), len(ach))
