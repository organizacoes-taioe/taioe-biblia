"""Passagens latinas (Padres, medievais, poetas) que citam a Sabedoria: UMA varredura de todo o cache do Corpus Corporum.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/sb-mod-latinos.py

Sinais: (1) citação «Sap./Sapient. N, v» (nunca Eccli.), conferida pelo texto citado (palavras em comum com a Nova Vulgata do
capítulo ou Vulgata antiga); (2) frase célebre da Sabedoria; (3) 6+ palavras seguidas da Vulgata antiga/NV em parágrafo que fala de
Salomão/Sabedoria. Ficam fora os comentários ao livro (grupo lat). Inteiros: De civitate Dei XVII, 20; De praedestinatione sanctorum 14.
Cortes APROXIMADOS.
"""
import glob, importlib.util, os, re, sys, collections
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _sabedoria_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'sb-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)

FORA = {8106}
BIBLIA = re.compile(r'^(Liber |Biblia)')

# ---------- arquivos sem repetição
ARQ = {}
for f in sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '**', 'cc_*.txt'), recursive=True)):
    m = re.search(r'cc_(\d+)\.txt$', f)
    if m:
        ARQ.setdefault(int(m.group(1)), f)


def nrm(s):
    return ' '.join(C.norm(s))


# ---------- índices da Vulgata antiga e da Nova Vulgata
NV = C.vulgata()
VG = {c: C.norm(t) for c, t in C.vulgata_antiga().items()}
assert len(NV) == 19 and len(VG) == 19, (len(NV), len(VG))
G4 = collections.defaultdict(set)
for c, w in VG.items():
    for i in range(len(w) - 3):
        G4[tuple(w[i:i + 4])].add(c)
for c, vs in NV.items():
    for t in vs.values():
        w = C.norm(t)
        for i in range(len(w) - 3):
            G4[tuple(w[i:i + 4])].add(c)

STOP = set('quia quod quae quam sicut enim autem etiam omnia omnis omnibus ergo igitur dicit dixit homo hominis hominem homini hominum nihil neque esse erit sunt fuit ille illa illud ipse ipsa eius eorum quoque atque super inter'.split())


def radicais(w):
    return {x[:5] for x in w if len(x) >= 4 and x not in STOP}


VERS = {(c, v): radicais(C.norm(t)) for c, vs in NV.items() for v, t in vs.items()}
DF = collections.Counter(x for s in VERS.values() for x in s)


def conferir(cap, v, rad):
    """Melhor versículo do capítulo (e das bordas) pelas palavras em comum: (pontos, n, cap, v)."""
    cand = [(c, x) for (c, x) in VERS if c == cap]
    if cap > 1:
        u = max(NV[cap - 1]); cand += [(cap - 1, u), (cap - 1, u - 1)]
    if cap < 19:
        cand += [(cap + 1, 1), (cap + 1, 2)]
    melhor = (0.0, 0, cap, v)
    for c, x in cand:
        com = VERS[(c, x)] & rad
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


RFIX = M.FRASES
# porta barata: sem uma destas, o texto/parágrafo não é examinado
GATILHO = re.compile(r'Sap\.|Sapient\.|[Ss]a(?:l|ll)omon|[Ss]olomon|Sapientia (?:dicit|ait|clamat)')
LITE = re.compile(r'qui iudicatis|mal[eiuvo]+lam animam|quod mentitur|mortem non fecit|iustum|turpissima|inexterminab|diabol|in manu [Dd]ei|in fornace|non diuturna|ne malitia|in brevi|in breui|veritatis|superbia|conceditur misericordia|tormenta|datus est mihi|lucis aeternae|sine macula|malitia|a fine|hanc amav|hanc amau|prudentiam|continens|timidae|corrumpitur|per haec|pondere|odisti|suavis|suauis|tranquillitate|non subest|creaturae|lignum|consummata|malagma|delectamentum|silentium')
CIT = M.CIT

# ---------- autores
HEREGES = ('Lucifer', 'Novatianus', 'Vigilius Tapsensis')
PADRES = ('Tertullianus', 'Cyprianus', 'Hilarius', 'Rufinus', 'Origenes', 'Ambrosiaster', 'Joannes Cassianus', 'Maximus Taurinensis', 'Chromatius', 'Gaudentius', 'Petrus Chrysologus', 'Salvianus', 'Leo I', 'Fulgentius', 'Caesarius',
          'Isidorus', 'Cassiodorus', 'Beda', 'Lactantius', 'Zeno', 'Eucherius', 'Sulpicius', 'Vincentius', 'Victorinus', 'Pacianus', 'Hildefonsus', 'Prosper', 'Primasius', 'Optatus', 'Paulinus Mediolanensis', 'Benedictus', 'Gregorius Turonensis', 'Quodvultdeus', 'Paterius')
POETAS = ('Prudentius', 'Dracontius', 'Coelius Sedulius', 'Venantius', 'Paulinus Nolanus', 'Aldhelmus', 'Ennodius', 'Arator', 'Avitus', 'Petrus de Riga')
GRUPOS = {
    'agostinho': ('Santo Agostinho (354–430)', 6, 22), 'ambrosio': ('Santo Ambrósio (c. 340–397)', 8, 14), 'jeronimo': ('São Jerônimo (c. 347–420), fora do comentário', 8, 14),
    'gregorio-magno': ('São Gregório Magno (c. 540–604)', 8, 16), 'cipriano': ('São Cipriano de Cartago (m. 258)', 6, 14), 'cassiano-isidoro': ('Cassiano e Santo Isidoro', 6, 14), 'bernardo': ('São Bernardo de Claraval (1090–1153)', 6, 14),
    'padres': ('Padres latinos e escritores antigos (vários)', 5, 24), 'medievais': ('Autores latinos medievais (vários)', 2, 24), 'poetas': ('Poetas latinos cristãos (vários)', 3, 10),
    'hereges': ('Autores fora da comunhão (só pista)', 0, 0),
}


def grupo(autor):
    if autor.startswith('Auctor incertus'):
        return 'medievais'
    if 'Prudentius Trecensis' in autor:
        return 'medievais'
    for pref, g in (('Augustinus', 'agostinho'), ('Ambrosius Mediolanensis', 'ambrosio'), ('Hieronymus', 'jeronimo'), ('Gregorius I ', 'gregorio-magno'), ('Gregorius I\x00', 'gregorio-magno'), ('Cyprianus', 'cipriano'), ('Joannes Cassianus', 'cassiano-isidoro'), ('Isidorus Hisp', 'cassiano-isidoro'), ('Bernardus Claraev', 'bernardo')):
        if autor.startswith(pref) or (pref.startswith('Gregorius') and re.match(r'Gregorius I(\s+(Magnus|PP)|$)', autor)):
            return g
    if autor.startswith(HEREGES):
        return 'hereges'
    if autor.startswith(POETAS):
        return 'poetas'
    if autor.startswith(PADRES):
        return 'padres'
    return 'medievais'


def recorte(L, a, b, i, limite=2600):
    if sum(len(x) + 1 for x in L[a:b + 1]) <= limite:
        return a, b
    x, y, soma = i, i, len(L[i])
    while soma < limite and (x > a or y < b):
        if x > a:
            x -= 1; soma += len(L[x]) + 1
        if y < b and soma < limite:
            y += 1; soma += len(L[y]) + 1
    return x, y


NOTA = re.compile(r'^\s*(_{5,}|\d+: \()')
achados = collections.defaultdict(list)   # (grupo, cap) -> [dict]
descartes = collections.Counter()


def varrer(idno, f):
    t = C.ler(f)
    cab = t[:600].split('\n')
    if len(cab) < 5 or cab[3].startswith('Stack'):
        return
    autor, obra = cab[3].strip(), cab[4].strip()
    if BIBLIA.match(obra) and autor.startswith('Hieronymus'):
        return
    low = t.lower()
    if not (GATILHO.search(t) or LITE.search(low)):
        return
    g = grupo(autor)
    vm = re.search(r'Patrologia Latina', t[:300])
    L = C.cc_limpo(t).split('\n')
    n, i = len(L), 0
    while i < n:
        if not L[i].strip():
            i += 1; continue
        j = i
        while j + 1 < n and L[j + 1].strip():
            j += 1
        blk = L[i:j + 1]
        a, b, i = i, j, j + 1
        cru = '\n'.join(blk)
        lc = cru.lower()
        gat = GATILHO.search(cru)
        fix = [(c, v, m) for c, v, r in RFIX for m in [r.search(lc)] if m] if LITE.search(lc) else []
        if not (gat or fix):
            continue
        k2 = b + 1
        while k2 < n and not L[k2].strip():
            k2 += 1
        notas = []
        if k2 < n and NOTA.match(L[k2]):
            k3 = k2
            while k3 + 1 < n and L[k3 + 1].strip():
                k3 += 1
            notas = L[k2:k3 + 1]
        if NOTA.match(blk[0]):
            continue
        txt = re.sub(r'\s+', ' ', re.sub(r'\[col\. \w+\]', ' ', cru))
        hits = {}   # cap -> (pri, v, via, pos_linha)

        def add(c, v, pri, via, chave):
            if c not in hits or pri < hits[c][0]:
                k = next((z for z, x in enumerate(blk) if chave and chave in x), 0)
                hits[c] = (pri, v, via, a + k)

        def cit(m, janela, via_extra, chave):
            if M.ECCLI.search(m.string[max(0, m.start() - 20):m.start()]):
                return
            ab = m.group(0)
            try:
                c = int(m.group(1)) if m.group(1).isdigit() else C.romano(m.group(1))
            except (KeyError, ValueError):
                return
            if not 1 <= c <= 19:
                descartes['capítulo > 19 (é Eclesiástico)'] += 1
                return
            v = int(m.group(2)) if m.group(2) else None
            p, ncom, c2, v2 = conferir(c, v, radicais(C.norm(janela)))
            if ncom >= 2 or (v and ncom >= 1 and abs(v2 - v) <= 1 and c2 == c):
                if v and c2 == c and abs(v2 - v) > 1:
                    v2 = v
                add(c2, v2, 0, f'citação «{m.group(0).strip()}»{via_extra}, confirmada pelo texto', chave)
            elif v:
                add(c, v, 2, f'citação «{m.group(0).strip()}»{via_extra}, SÓ pela abreviatura (texto não confere)', chave)
            else:
                descartes['«Sap. N» sem versículo nem texto'] += 1

        for m in CIT.finditer(txt):
            cit(m, txt[max(0, m.start() - 500):m.end() + 250], '', m.group(0))
        for nl in notas:
            mn = re.match(r'^\s*(\d+): \(', nl)
            m = CIT.search(nl)
            if mn and m:
                marca = f'[{mn.group(1)}]'
                q = txt.find(marca)
                if q >= 0:
                    cit(m, txt[max(0, q - 450):q + 120], ' (nota de Migne)', marca)
        for c, v, m in fix:
            k = lc[:m.start()].count('\n')
            if c not in hits or hits[c][0] > 1:
                hits[c] = (1, v, f'frase «{" ".join(m.group(0).split())}»', a + k)
        if gat:
            w = C.norm(txt)
            seq, ant = 0, set()
            for z in range(len(w) - 3):
                cs = G4.get(tuple(w[z:z + 4]), set())
                comum = cs & ant if seq else cs
                if comum and len(cs) <= 2:
                    seq, ant = seq + 1, comum
                    if seq == 3 and len(ant) == 1:
                        c = next(iter(ant))
                        _, _, c2, v2 = conferir(c, None, radicais(w[max(0, z - 6):z + 8]))
                        if c not in hits:
                            add(c, v2 if c2 == c else None, 1.5, 'texto da Sabedoria citado (6+ palavras)', w[z])
                else:
                    seq, ant = 0, set()
        for c, (pri, v, via, anc) in hits.items():
            x, y = recorte(L, a, b, min(anc, b))
            col = C.ultima_col(L, x)
            seg = C.cortar(L, x, y + 1)
            if notas and 'nota de Migne' in via:
                seg += '\n\n' + '\n'.join(z for z in notas if CIT.search(z))[:600]
            achados[(g, c)].append(dict(pri=pri, v=v, via=via, autor=autor, obra=obra, col=col, idno=idno, txt=seg, pl=bool(vm)))


# ---------- capítulos inteiros
def capitulo_inteiro(idno, ini, fim, nome):
    L = C.cc_limpo(C.ler(ARQ[idno])).split('\n')
    a = next((i for i, l in enumerate(L) if ini(i, L)), None)
    if a is None:
        print('  NÃO achado:', nome); return None
    b = next((i for i in range(a + 3, len(L)) if fim(L[i])), min(a + 120, len(L)))
    return C.cortar(L, a, b)


for idno, f in sorted(ARQ.items()):
    if idno not in FORA:
        varrer(idno, f)

# ---------- capítulos inteiros
FIX_FILES, falhas = [], []
for idno, ini, fim, arq, tit, obra, pas, ed, caps in (
        (21364, r'CAPUT XX\b', r'CAPUT XXI\b', 'agostinho-civ-xvii-20', 'Santo Agostinho, De civitate Dei XVII, 20 (os livros de Salomão; a paixão profetizada em Sb 2)', 'De civitate Dei', 'XVII, 20', 'PL 41', (2,)),
        (7481, r'(?:CAPUT|[0-9]+\.) ?.*', None, 'agostinho-praedestinatione-14', 'Santo Agostinho, De praedestinatione sanctorum 14 (26–29: Sb 4,11, «raptus est ne malitia mutaret intellectum»)', 'De praedestinatione sanctorum', 'XIV, 26–29', 'PL 44', (4,))):
    L = C.cc_limpo(C.ler(ARQ[idno])).split('\n')
    if idno == 7481:
        a = next((i for i, l in enumerate(L) if re.search(r'CAPUT XIV\b|^\s*XIV\b', l)), None)
        if a is None:
            k = next((i for i, l in enumerate(L) if re.search(r'[Rr]aptus est', l)), None)
            a = None if k is None else max(0, k - 12)
        b = None if a is None else next((i for i in range(a + 3, len(L)) if re.search(r'CAPUT XV\b|^\s*XV\b', L[i])), min(a + 90, len(L)))
    else:
        cands = [i for i, l in enumerate(L) if re.search(ini, l)]
        a = next((i for i in cands if any(re.search(r'Sapienti|Salomon', x) and 'Ecclesiastic' in ' '.join(L[i:i + 30]) for x in L[i:i + 12])), None)
        b = None if a is None else next((i for i in range(a + 3, len(L)) if re.search(fim, L[i])), min(a + 100, len(L)))
    if a is None:
        falhas.append(arq); continue
    corpo = C.cortar(L, a, b)
    for c in caps:
        C.gravar(c, arq, tit, {'Autor': 'Santo Agostinho (354–430)', 'Obra': obra, 'Passagem': pas, 'Edição': ed + ' (Corpus Corporum)', 'Fonte': f'https://mlat.uzh.ch/browser?text={idno}', 'Cobre': 'o capítulo da obra inteiro', 'Oriental': 'não', 'Língua': 'la'}, corpo)
    FIX_FILES.append((arq, len(corpo), corpo[:200]))

# ---------- gravação por grupo
contagem = collections.defaultdict(dict)
for g, (autor, por_obra, teto) in GRUPOS.items():
    caps = []
    for c in C.CAPS:
        itens = achados.get((g, c), [])
        if g == 'hereges':
            for x in itens[:6]:
                C.pista(c, 'mod-latinos', f'{x["autor"]}, {x["obra"]} (cc {x["idno"]}, col. {x["col"]}): {x["via"]} — só pista (fora da comunhão; não vai ao site)')
            continue
        itens.sort(key=lambda x: (x['pri'], x['v'] or 99, x['idno']))
        usados, sel, resto = collections.Counter(), [], []
        autores = collections.Counter()
        for x in itens:
            if usados[x['idno']] < por_obra and autores[x['autor']] < (teto if g not in ('padres', 'medievais') else 4) and len(sel) < teto:
                sel.append(x); usados[x['idno']] += 1; autores[x['autor']] += 1
            else:
                resto.append(x)
        if not sel:
            C.ausente(c, 'mod-latinos', f'{autor}: nenhuma passagem localizada sobre Sb {c} no cache do Corpus Corporum (citação ou frase).')
            continue
        caps.append(c)
        sel.sort(key=lambda x: (x['autor'], x['obra'], x['col'] or ''))
        partes = [f'**[{x["autor"]}, {x["obra"]}, {"PL " if x["pl"] else ""}col. {x["col"]} (cc {x["idno"]}); Sb {c}' + (f',{x["v"]}' if x['v'] else '') + f'; achado por {x["via"]}]**\n\n' + x['txt'] for x in sel]
        C.gravar(c, f'{g}-passagens-sobre-sabedoria', f'{autor}: passagens sobre Sabedoria {c}',
                 {'Autor': autor, 'Obra': 'passagens em: ' + '; '.join(sorted({x['obra'] for x in sel})), 'Passagem': f'Sb {c}; {len(sel)} trecho(s)', 'Edição': 'Patrologia Latina e outras (texto do Corpus Corporum; colunas no rótulo)',
                  'Fonte': 'https://mlat.uzh.ch/ : idno ' + ', '.join(map(str, sorted({x['idno'] for x in sel}))), 'Cobre': f'só os parágrafos que citam Sb {c} (corte APROXIMADO)', 'Oriental': 'não', 'Língua': 'la'},
                 '\n\n'.join(partes), nota='Corte APROXIMADO: parágrafo em que o autor cita a Sabedoria; o número do versículo é o mais provável pela Nova Vulgata (conferir). Obras atribuídas ou espúrias aparecem com o nome que têm na PL: conferir a autoria.')
        for x in resto[:12]:
            C.pista(c, 'mod-latinos', f'{x["autor"]}, {x["obra"]}, col. {x["col"]} (cc {x["idno"]}): {x["via"]}' + (f' (+{len(resto) - 12} não listadas)' if x is resto[:12][-1] and len(resto) > 12 else ''))
        contagem[g][c] = (len(sel), len(itens))
    if g != 'hereges':
        M.registrar(f'sb-mod-latinos:{g}', autor, caps, f'{sum(v[0] for v in contagem[g].values())} trechos gravados de {sum(v[1] for v in contagem[g].values())}; corte aproximado')
C.gravar_extras('mod-latinos')
C.finalizar()
for g in contagem:
    print(g, contagem[g])
print('inteiros', FIX_FILES, 'falhas', falhas, 'descartes', dict(descartes), 'arquivos varridos', len(ARQ))
