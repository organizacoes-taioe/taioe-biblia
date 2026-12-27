"""Passagens latinas (Padres, medievais, poetas) que citam o Eclesiastes: UMA varredura de todo o cache do Corpus Corporum.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ec-mod-latinos.py

Sinais: (1) citação «Eccle./Eccles./Eccl./Ecclesiastes N, v» (nunca Eccli./Ecclesiasticus), conferida pelo texto citado
(palavras em comum com a Vulgata/Nova Vulgata do capítulo); (2) frase fixa célebre do Eclesiastes; (3) 5+ palavras seguidas da
Vulgata (cc 7199) ou Nova Vulgata, em parágrafo que fala de Salomão/Eclesiastes. Ficam fora os comentários ao livro (grupo lat).
Inteiros: Gregório, Dialogi IV, 4; Agostinho, De civitate Dei XX, 3 e XVII, 20. Cortes APROXIMADOS.
"""
import glob, importlib.util, os, re, sys, collections
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _eclesiastes_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'ec-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)

FORA = {7151, 8678, 10880, 11065, 10995, 7199}
BIBLIA = re.compile(r'^(Liber |Biblia)')

# ---------- arquivos sem repetição
ARQ = {}
for f in sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '**', 'cc_*.txt'), recursive=True)):
    m = re.search(r'cc_(\d+)\.txt$', f)
    if m:
        ARQ.setdefault(int(m.group(1)), f)


def nrm(s):
    return ' '.join(C.norm(s))


# ---------- índices da Vulgata (cc 7199) e da Nova Vulgata
VG = collections.defaultdict(list)
cap = None
for par in re.split(r'\n\s*\n', C.cc_limpo(C.ler(ARQ[7199]))):
    m = re.search(r'\[Cap\. ([IVXL]+)', par)
    if m:
        cap = C.romano(m.group(1))
        par = par.replace(m.group(0), ' ')
    if cap:
        w = C.norm(re.sub(r'-{5,}.*', ' ', par))
        if w:
            VG[cap].extend(w)
NV = C.vulgata()
assert len(NV) == 12 and len(VG) == 12, (len(NV), len(VG))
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
    if cap < 12:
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


FIXAS = [(1, 2, r'[uv]anitas [uv]anitatum'), (1, 10, r'nihil (est )?sub sole no[uv]um|nihil no[uv]um sub sole'), (1, 15, r'stultorum infinitus'), (1, 18, r'(addit|apponit) scientiam,? (addit|apponit) ?(et )?(dolorem|laborem)'),
         (3, 1, r'omnia tempus habent'), (3, 7, r'tempus tacendi,? (et )?tempus loquendi'), (3, 11, r'mundum tradidit disputationi'), (3, 21, r'spiritus (filiorum adam|hominis) ascendat sursum'),
         (4, 10, r'[uv]ae soli\b'), (4, 12, r'funiculus triplex'), (4, 17, r'custodi pedem tuum'), (5, 3, r'displicet (enim )?(ei|deo) infidelis'), (5, 9, r'a[uv]arus non implebitur pecunia'),
         (7, 2, r'melius est ire ad domum luctus'), (7, 4, r'cor sapientium,? ubi (est )?tristitia'), (7, 16, r'noli esse (multum )?justus multum|noli (nimium )?esse justus multum|noli esse iustus multum'), (7, 20, r'non est (enim )?(homo )?[ij]ustus in terra'),
         (7, 29, r'deus fecit hominem rectum'), (8, 11, r'non (cito )?profertur (cito )?contra malos sententia'), (9, 1, r'utrum (amore an|odio an) (odio|amore)'), (9, 8, r'omni tempore (sint )?[uv]estimenta tua (sint )?candida'), (9, 10, r'quodcu[mn]que (facere )?potest manus tua'),
         (10, 1, r'muscae (morientes|moriturae)'), (10, 4, r'si spiritus potestatem habentis'), (10, 8, r'qui fodit fo[uv]eam,? incidet'), (10, 16, r'[uv]ae tibi,? terra,? cujus rex|[uv]ae tibi,? terra,? cuius rex'), (11, 1, r'mitte panem tuum super (transeuntes )?aquas'),
         (11, 3, r'ubicu[mn]que (ceciderit lignum|lignum ceciderit)|si ceciderit lignum ad austrum'), (11, 9, r'laetare (ergo,? )?[ij]u[uv]enis in adolescentia'), (12, 1, r'memento creatoris tui'), (12, 7, r're[uv]ertatur pul[uv]is in terram'), (12, 11, r'[uv]erba sapientium (sicut|quasi) stimuli'), (12, 13, r'deum time,? et mandata ejus obser[uv]a|deum time,? et mandata eius obser[uv]a')]
RFIX = [(c, v, re.compile(r.replace(' ', r'\s*[,;:]?\s*'))) for c, v, r in FIXAS]
TODAS = re.compile('|'.join(f'(?:{r.pattern})' for _, _, r in RFIX))
CIT = re.compile(r'(?<![\w])(Eccle|Eccles|Eccl|Ecclesiast(?:es|is|e|en)?)(?![a-zæ])\s*\.?\s*,?\s*(?:cap(?:ite|ut)?\.?\s*)?([IVXL]+(?![a-zA-Z])|\d{1,2}(?!\d))(?:\s*[,.]?\s*(\d{1,2})(?!\d))?')
GATILHO = re.compile(r'Eccle(?:s?\.|siast(?:es|is|e|en)?\b)|Eccl\.|[Ss]alomon|[Ss]olomon')

# ---------- autores
HEREGES = ('Lucifer', 'Novatianus', 'Vigilius Tapsensis')
PADRES = ('Tertullianus', 'Cyprianus', 'Hilarius', 'Rufinus', 'Origenes', 'Ambrosiaster', 'Joannes Cassianus', 'Maximus Taurinensis', 'Chromatius', 'Gaudentius', 'Petrus Chrysologus', 'Salvianus', 'Leo I', 'Fulgentius', 'Caesarius',
          'Isidorus', 'Cassiodorus', 'Beda', 'Lactantius', 'Zeno', 'Eucherius', 'Sulpicius', 'Vincentius', 'Victorinus', 'Pacianus', 'Hildefonsus', 'Prosper', 'Primasius', 'Optatus', 'Paulinus Mediolanensis', 'Benedictus', 'Gregorius Turonensis', 'Quodvultdeus', 'Paterius')
POETAS = ('Prudentius', 'Dracontius', 'Coelius Sedulius', 'Venantius', 'Paulinus Nolanus', 'Aldhelmus', 'Ennodius', 'Arator', 'Avitus', 'Petrus de Riga')
GRUPOS = {
    'agostinho': ('Santo Agostinho (354–430)', 8, 14), 'ambrosio': ('Santo Ambrósio (c. 340–397)', 8, 14), 'jeronimo': ('São Jerônimo (c. 347–420), fora do comentário', 8, 14),
    'gregorio-magno': ('São Gregório Magno (c. 540–604)', 8, 16), 'bernardo': ('São Bernardo de Claraval (1090–1153)', 6, 14),
    'padres': ('Padres latinos e escritores antigos (vários)', 5, 24), 'medievais': ('Autores latinos medievais (vários)', 2, 24), 'poetas': ('Poetas latinos cristãos (vários)', 3, 10),
    'hereges': ('Autores fora da comunhão (só pista)', 0, 0),
}


def grupo(autor):
    if autor.startswith('Auctor incertus'):
        return 'medievais'
    if 'Prudentius Trecensis' in autor:
        return 'medievais'
    for pref, g in (('Augustinus', 'agostinho'), ('Ambrosius Mediolanensis', 'ambrosio'), ('Hieronymus', 'jeronimo'), ('Gregorius I', 'gregorio-magno'), ('Bernardus Claraev', 'bernardo')):
        if autor.startswith(pref):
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
    if not (GATILHO.search(t) or TODAS.search(low)):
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
        gat, fix = GATILHO.search(cru), TODAS.search(lc)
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
            ab = m.group(1)
            try:
                c = int(m.group(2)) if m.group(2).isdigit() else C.romano(m.group(2))
            except (KeyError, ValueError):
                return
            if not 1 <= c <= 12:
                descartes['capítulo > 12 (é Eclesiástico)'] += 1
                return
            v = int(m.group(3)) if m.group(3) else None
            p, ncom, c2, v2 = conferir(c, v, radicais(C.norm(janela)))
            if ncom >= 2 or (v and ncom >= 1 and abs(v2 - v) <= 1 and c2 == c):
                if v and c2 == c and abs(v2 - v) > 1:
                    v2 = v
                add(c2, v2, 0, f'citação «{m.group(0).strip()}»{via_extra}, confirmada pelo texto', chave)
            elif ab != 'Eccl':
                add(c, v, 2, f'citação «{m.group(0).strip()}»{via_extra}, SÓ pela abreviatura (texto não confere)', chave)
            else:
                descartes['«Eccl.» sem texto do Eclesiastes'] += 1

        for m in CIT.finditer(txt):
            cit(m, txt[max(0, m.start() - 500):m.end() + 250], '', m.group(1))
        for nl in notas:
            mn = re.match(r'^\s*(\d+): \(', nl)
            m = CIT.search(nl)
            if mn and m:
                marca = f'[{mn.group(1)}]'
                q = txt.find(marca)
                if q >= 0:
                    cit(m, txt[max(0, q - 450):q + 120], ' (nota de Migne)', marca)
        if fix:
            for c, v, r in RFIX:
                m = r.search(lc)
                if m:
                    k = lc[:m.start()].count('\n')
                    if c not in hits or hits[c][0] > 1:
                        hits[c] = (1, v, f'frase «{" ".join(m.group(0).split())}»', a + k)
        if gat and re.search(r'Eccle|Eccl\.', cru):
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
                            add(c, v2 if c2 == c else None, 1.5, 'texto do Eclesiastes citado (6+ palavras)', w[z])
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

FIX_FILES = []
specs = [
    (8063, r'liber quartus', r'CAP(UT)?\.? ?IV\b', r'CAP(UT)?\.? ?V\b', 'gregorio-magno-dialogi-iv-4', 'São Gregório Magno, Dialogi IV, 4 (sobre o livro do Eclesiastes)', 'São Gregório Magno (c. 540–604)', 'Dialogi', 'IV, 4', 'PL 77', (1, 3, 5, 7, 9, 11, 12)),
    (21364, r'liber (xx|vigesimus)', r'CAPUT III\b', r'CAPUT IV\b', 'agostinho-civ-xx-3', 'Santo Agostinho, De civitate Dei XX, 3 (os juízos de Deus segundo o Eclesiastes)', 'Santo Agostinho (354–430)', 'De civitate Dei', 'XX, 3', 'PL 41', (1, 2, 8, 12)),
    (21364, r'liber (xvii|decimus septimus)', r'CAPUT XX\b', r'CAPUT XXI\b', 'agostinho-civ-xvii-20', 'Santo Agostinho, De civitate Dei XVII, 20 (os livros de Salomão)', 'Santo Agostinho (354–430)', 'De civitate Dei', 'XVII, 20', 'PL 41', (7, 8, 10)),
]
falhas = []
for idno, livro, ini, fim, arq, tit, autor, obra, pas, ed, caps in specs:
    L = C.cc_limpo(C.ler(ARQ[idno])).split('\n')
    lv = next((i for i, l in enumerate(L) if re.search(r'(?i)^\s*' + livro + r'\b', l.strip())), None)
    a = None
    if lv is not None:
        a = next((i for i in range(lv, len(L)) if re.search(ini, L[i]) and any('Ecclesiast' in x or 'Salomon' in x for x in L[i:i + 25])), None)
    if a is None:
        falhas.append(arq); continue
    b = next((i for i in range(a + 3, len(L)) if re.search(fim, L[i])), min(a + 150, len(L)))
    corpo = C.cortar(L, a, b)
    for c in caps:
        C.gravar(c, arq, tit, {'Autor': autor, 'Obra': obra, 'Passagem': pas, 'Edição': ed + ' (Corpus Corporum)', 'Fonte': f'https://mlat.uzh.ch/ (idno {idno})', 'Cobre': 'o capítulo da obra inteiro (trata do Eclesiastes); gravado nos caps. ' + ', '.join(map(str, caps)), 'Oriental': 'não', 'Língua': 'la'}, corpo)
    FIX_FILES.append((arq, len(corpo)))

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
            C.ausente(c, 'mod-latinos', f'{autor}: nenhuma passagem localizada sobre Ecl {c} no cache do Corpus Corporum (citação ou frase).')
            continue
        caps.append(c)
        sel.sort(key=lambda x: (x['autor'], x['obra'], x['col'] or ''))
        partes = [f'**[{x["autor"]}, {x["obra"]}, {"PL " if x["pl"] else ""}col. {x["col"]} (cc {x["idno"]}); Ecl {c}' + (f',{x["v"]}' if x['v'] else '') + f'; achado por {x["via"]}]**\n\n' + x['txt'] for x in sel]
        C.gravar(c, f'{g}-passagens-sobre-eclesiastes', f'{autor}: passagens sobre Eclesiastes {c}',
                 {'Autor': autor, 'Obra': 'passagens em: ' + '; '.join(sorted({x['obra'] for x in sel})), 'Passagem': f'Ecl {c}; {len(sel)} trecho(s)', 'Edição': 'Patrologia Latina e outras (texto do Corpus Corporum; colunas no rótulo)',
                  'Fonte': 'https://mlat.uzh.ch/ : idno ' + ', '.join(map(str, sorted({x['idno'] for x in sel}))), 'Cobre': f'só os parágrafos que citam Ecl {c} (corte APROXIMADO)', 'Oriental': 'não', 'Língua': 'la'},
                 '\n\n'.join(partes), nota='Corte APROXIMADO: parágrafo em que o autor cita o Eclesiastes; o número do versículo é o mais provável pela Nova Vulgata (conferir). Obras atribuídas ou espúrias aparecem com o nome que têm na PL: conferir a autoria.')
        for x in resto[:12]:
            C.pista(c, 'mod-latinos', f'{x["autor"]}, {x["obra"]}, col. {x["col"]} (cc {x["idno"]}): {x["via"]}' + (f' (+{len(resto) - 12} não listadas)' if x is resto[:12][-1] and len(resto) > 12 else ''))
        contagem[g][c] = (len(sel), len(itens))
    if g != 'hereges':
        M.registrar(f'ec-mod-latinos:{g}', autor, caps, f'{sum(v[0] for v in contagem[g].values())} trechos gravados de {sum(v[1] for v in contagem[g].values())}; corte aproximado')
C.gravar_extras('mod-latinos')
C.finalizar()
for g in contagem:
    print(g, contagem[g])
print('inteiros', FIX_FILES, 'falhas', falhas, 'descartes', dict(descartes), 'arquivos varridos', len(ARQ))
