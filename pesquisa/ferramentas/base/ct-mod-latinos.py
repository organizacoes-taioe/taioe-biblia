"""Passagens latinas (Padres, medievais, poetas) que citam o Cântico: UMA varredura de todo o cache do Corpus Corporum.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ct-mod-latinos.py

Sinais: citação «Cant. N, v» (Vulgata antiga, convertida), sequências de 4 palavras da Vulgata antiga do Cântico e frases célebres.
Ficam fora os comentários ao Cântico (grupo lat). Ambrósio (De Isaac, Sl 118, virgindade, mistérios) e Jerônimo (Ep. 22, Adv. Iov.)
vão em arquivos próprios, obra por obra. Cortes por parágrafo (APROXIMADOS quando aparados).
"""
import collections, glob, importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _cantico_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'ct-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)

FORA = {7164, 8105, 8455, 21413, 6963, 10804, 10876, 10988, 10999, 11258, 11316, 11321, 11550, 11632, 11703, 9937, 7196, 6949, 21434}
ARQ = {}
for f in sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '*', '**', 'cc_*.txt'), recursive=True)):
    m = re.search(r'cc_(\d+)\.txt$', f)
    if m:
        ARQ.setdefault(int(m.group(1)), f)

# índice de 4-gramas da Vulgata antiga (só os que são de um capítulo)
G = collections.defaultdict(set)
for c, t in C.vulgata_antiga().items():
    w = C.norm(t)
    for i in range(len(w) - 3):
        G[tuple(w[i:i + 4])].add(c)
COMUM = [('in', 'die', 'illa'), ]
G = {k: next(iter(v)) for k, v in G.items() if len(v) == 1}
PRIM = {k[0] for k in G}
# palavras próprias: um parágrafo sem nenhuma delas nem «Cant» não é examinado
PORTAO = re.compile(r'[Cc]ant\.|[Cc]antic|dilect|sponsa|spons[ou]|[uv]bera|lilium|colum|libano|osculetur|ascend|[uv]ulner|hortus|c?h?aritatem|ungent|unguent')

HEREGES = ('Lucifer', 'Novatianus', 'Vigilius Tapsensis')
PADRES = ('Tertullianus', 'Cyprianus', 'Hilarius', 'Rufinus', 'Origenes', 'Ambrosiaster', 'Joannes Cassianus', 'Maximus Taurinensis', 'Chromatius', 'Gaudentius', 'Petrus Chrysologus', 'Salvianus', 'Leo I', 'Fulgentius',
          'Isidorus', 'Cassiodorus', 'Beda', 'Lactantius', 'Zeno', 'Eucherius', 'Sulpicius', 'Vincentius', 'Victorinus', 'Pacianus', 'Hildefonsus', 'Prosper', 'Primasius', 'Optatus', 'Paulinus Mediolanensis', 'Benedictus', 'Caesarius', 'Eusebius', 'Faustus', 'Julianus Pomerius', 'Leander', 'Philastrius', 'Verecundus', 'Arnobius', 'Niceta', 'Gregorius Turonensis', 'Martinus')
POETAS = ('Prudentius', 'Dracontius', 'Coelius Sedulius', 'Venantius', 'Paulinus Nolanus', 'Aldhelmus', 'Ennodius', 'Arator', 'Avitus', 'Petrus de Riga')
# chave: (nome, teto por capítulo)
GRUPOS = {
    'agostinho': ('Santo Agostinho (354–430)', 22), 'jeronimo': ('São Jerônimo (c. 347–420), outras obras', 14), 'gregorio-magno': ('São Gregório Magno (c. 540–604), fora da Expositio', 18),
    'bernardo': ('São Bernardo de Claraval (1090–1153), fora dos Sermões sobre o Cântico', 14), 'cipriano': ('São Cipriano de Cartago (m. 258)', 10), 'ambrosio': ('Santo Ambrósio (c. 340–397), outras obras', 18),
    'cassiano-isidoro': ('Cassiano e Santo Isidoro', 14), 'padres': ('Padres latinos e escritores antigos (vários)', 24), 'medievais': ('Autores latinos medievais (vários)', 24), 'poetas': ('Poetas latinos cristãos (vários)', 10),
}
# obras com arquivo próprio: idno → (arquivo, autor, teto)
PROPRIAS = {6966: ('ambrosio-expositio-psalmi-118', 'Santo Ambrósio, Expositio in Psalmum CXVIII', 30),
            21380: ('ambrosio-de-virginibus', 'Santo Ambrósio, De virginibus', 30), 6978: ('ambrosio-de-virginitate', 'Santo Ambrósio, De virginitate', 60), 6980: ('ambrosio-exhortatio-virginitatis', 'Santo Ambrósio, Exhortatio virginitatis', 30),
            21372: ('ambrosio-de-institutione-virginis', 'Santo Ambrósio, De institutione virginis', 40), 6971: ('ambrosio-de-mysteriis', 'Santo Ambrósio, De mysteriis', 20), 6976: ('ambrosio-de-sacramentis', 'Santo Ambrósio, De sacramentis', 20),
            7149: ('jeronimo-adversus-iovinianum-outros', 'São Jerônimo, Adversus Iovinianum (parágrafos soltos)', 30), 127: ('cipriano-de-unitate-ecclesiae', 'São Cipriano, De unitate ecclesiae', 10)}


def grupo(autor):
    if autor.startswith('Auctor incertus') or 'Prudentius Trecensis' in autor:
        return 'medievais'
    for pref, g in (('Augustinus', 'agostinho'), ('Ambrosius Mediolanensis', 'ambrosio'), ('Hieronymus Strid', 'jeronimo'), ('Gregorius I', 'gregorio-magno'), ('Bernardus Claraev', 'bernardo'), ('Cyprianus', 'cipriano'), ('Joannes Cassianus', 'cassiano-isidoro'), ('Isidorus Hisp', 'cassiano-isidoro')):
        if (autor == pref) if pref == 'Gregorius I' else autor.startswith(pref):
            return g
    if autor.startswith(HEREGES):
        return 'hereges'
    if autor.startswith(POETAS):
        return 'poetas'
    if autor.startswith(PADRES):
        return 'padres'
    return 'medievais'


NOTA = re.compile(r'^\s*(_{5,}|\d+: \()')
achados = collections.defaultdict(list)   # (chave, cap) -> [(pontos, idno, obra, autor, via, texto, col)]


def hits_de(txt):
    """{cap: [pontos, via]}"""
    h = {}

    def add(c, p, via):
        x = h.setdefault(c, [0, []]); x[0] += p
        if via not in x[1] and len(x[1]) < 4:
            x[1].append(via)
    for c, v, i, j, cit in M.citacoes(txt):
        add(c, 6, f'«{cit}»' + (f' = nosso {c},{v}' if v else ''))
    low = txt.lower()
    frase = set()
    for c, v, r in M.RFRASES:
        if r.search(low):
            add(c, 5, f'frase ({c},{v})'); frase.add(c)
    w = C.norm(txt)
    n4 = collections.Counter()
    for i in range(len(w) - 3):
        if w[i] in PRIM:
            c = G.get(tuple(w[i:i + 4]))
            if c:
                n4[c] += 1
    for c, n in n4.items():
        if n >= 2 or c in h:
            add(c, n, f'{n} sequência(s) da Vulgata')
    return h


for idno, f in sorted(ARQ.items()):
    if idno in FORA:
        continue
    t = C.ler(f)
    cab = t[:900].split('\n')
    if len(cab) < 5 or cab[3].startswith('Stack'):
        continue
    autor, obra = cab[3].strip(), cab[4].strip()
    if re.match(r'^(Liber |Biblia|Canticum)', obra) and autor.startswith('Hieronymus'):
        continue
    if not PORTAO.search(t):
        continue
    g = grupo(autor)
    propria = PROPRIAS.get(idno)
    chave = propria[0] if propria else g
    L = C.cc_limpo(t).split('\n')
    if idno == 7149:  # I, 30–31 já vai inteiro (ct-mod-inteiras.py)
        a0 = next(k for k, x in enumerate(L) if k > 1900 and re.match(r'\s*30\.', x))
        b0 = next(k for k, x in enumerate(L) if k > a0 and re.match(r'\s*32\.', x))
        L = L[:a0] + L[b0:]
    n, i, col = len(L), 0, None
    while i < n:
        if not L[i].strip():
            i += 1; continue
        j = i
        while j + 1 < n and L[j + 1].strip():
            j += 1
        blk, i = L[i:j + 1], j + 1
        for x in blk:
            m = C.COL_RE.match(x.strip())
            if m:
                col = m.group(1)
        cru = '\n'.join(blk)
        if NOTA.match(blk[0]) or not PORTAO.search(cru):
            continue
        txt = re.sub(r'\s+', ' ', re.sub(r'\[col\. \w+\]', ' ', cru)).strip()
        if len(txt) < 40:
            continue
        h = hits_de(txt)
        if not h:
            continue
        for c, (p, via) in h.items():
            corte = txt
            if len(txt) > 2600:
                m = M.CIT.search(txt)
                k = m.start() if m else next((mm.start() for cc, v, r in M.RFRASES if cc == c for mm in [r.search(txt.lower())] if mm), None)
                if k is None:
                    w0 = C.cap_vg  # sem ponto de apoio: procura o pedaço com mais sequências
                    k = max(range(0, len(txt), 800), key=lambda a: (w0(txt[a:a + 1600], palavras=None) or {}).get(c, 0)) + 800
                a = max(0, k - 1200); corte = ('[…] ' if a else '') + txt[a:a + 2600] + ' […]'
            achados[(chave, c)].append((p, idno, obra, autor, '; '.join(via), corte, col, len(achados[(chave, c)])))

contagem = collections.defaultdict(dict)
INFO = {p[0]: (p[1], p[2]) for p in PROPRIAS.values()}
INFO.update(GRUPOS)
for chave, (nome, teto) in INFO.items():
    for c in C.CAPS:
        it = achados.get((chave, c), [])
        if not it:
            continue
        # os de mais pontos primeiro, no máximo 5 por obra nos grupos de vários
        por, sel, resto = collections.Counter(), [], []
        proprio = chave.count('-') and chave not in GRUPOS
        for x in sorted(it, key=lambda x: (-x[0], x[1], x[7])):
            lim = 999 if proprio else (8 if chave in ('agostinho', 'gregorio-magno', 'bernardo', 'jeronimo', 'ambrosio') else 4)
            if len(sel) < teto and por[x[1]] < lim:
                sel.append(x); por[x[1]] += 1
            else:
                resto.append(x)
        sel.sort(key=lambda x: (x[1], x[7]))
        contagem[chave][c] = len(sel)
        corpo = '\n\n'.join(f'**[{a} — {o} (cc {i}{", col. " + col if col else ""}); achado por {via}]**\n\n{tx}' for p, i, o, a, via, tx, col, _ in sel)
        C.gravar(c, f'{chave}-passagens-sobre-cantico' if chave in GRUPOS else chave, f'{nome}: passagens sobre o Cântico {c}',
                 {'Autor': nome, 'Obra': '; '.join(sorted({x[2] for x in sel}))[:900], 'Passagem': f'Ct {c}; {len(sel)} parágrafo(s)', 'Edição': 'PL/CSEL pelo Corpus Corporum (coluna no rótulo)',
                  'Fonte': ' ; '.join(sorted({f"https://mlat.uzh.ch/browser?text={x[1]}" for x in sel}))[:900], 'Cobre': f'parágrafos que citam Ct {c} (corte APROXIMADO)', 'Oriental': 'não', 'Língua': 'la'},
                 corpo, nota='Parágrafos que citam o Cântico, achados por máquina (citação, frase ou sequência da Vulgata antiga); não é comentário seguido. Numeração já convertida para a nossa. Atribuição dos parágrafos do Corpus Corporum: conferir os «Auctor incertus».')
        for x in resto[:6]:
            C.pista(c, 'mod-latinos', f'{x[3]}, {x[2]} (cc {x[1]}{", col. " + x[6] if x[6] else ""}): {x[4]}')
        if len(resto) > 6:
            C.pista(c, 'mod-latinos', f'{nome}: mais {len(resto) - 6} parágrafo(s) sobre Ct {c} no cache, fora do teto.')
    h = None
for c in C.CAPS:
    for x in achados.get(('hereges', c), [])[:8]:
        C.pista(c, 'mod-latinos', f'só pista (fora da comunhão): {x[3]}, {x[2]} (cc {x[1]}): {x[4]}')
C.gravar_extras('mod-latinos')
C.finalizar()
for k, v in contagem.items():
    M.registrar(f'ct-mod-latinos:{k}', INFO[k][0], v, f'parágrafos por cap {dict(v)}; corte por parágrafo, aproximado')
    print(k, dict(v))
for i in PROPRIAS:
    if i not in ARQ:
        print('SEM no cache', i, PROPRIAS[i][0])
