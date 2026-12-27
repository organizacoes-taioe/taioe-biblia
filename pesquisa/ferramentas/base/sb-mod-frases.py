"""Segunda varredura latina, só Sb 10–19 (capítulos fracos): 5+ palavras seguidas da Vulgata (antiga ou NV) ou frase fixa,
SEM depender da abreviatura «Sap.». Pula parágrafos já gravados pelo sb-mod-latinos.py.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/sb-mod-frases.py

Depois rodar sb-mod-miolo.py. Grava <ccc>/base/latinos-frases-sobre-sabedoria.md. Corte por parágrafo (APROXIMADO).
"""
import collections, glob, importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _sabedoria_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'sb-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
ALVO = range(10, 20)
TUDO = {c: [C.norm(t)] for c, t in C.vulgata_antiga().items()}
for c, vs in C.vulgata().items():
    TUDO[c] += [C.norm(t) for t in vs.values()]
G = collections.defaultdict(set)
for c, ws in TUDO.items():
    for w in ws:
        for i in range(len(w) - 4):
            G[tuple(w[i:i + 5])].add(c)
# só os de um capítulo, do alvo; fora fórmulas com menos de 3 palavras de 5+ letras (ruído)
G = {k: next(iter(v)) for k, v in G.items() if len(v) == 1 and next(iter(v)) in ALVO and sum(len(x) >= 5 for x in k) >= 2}
PRIM = {k[0] for k in G}
EXTRA = [(11, r'misereris omnium|parcis autem omnibus'), (11, r'diligis (enim )?omnia quae sunt'), (11, r'mensura,? (et )?numero,? et pondere|numero,? (et )?pondere,? (et )?mensura'), (12, r'(bonus|suavis) (et suavis )?(est )?spiritus tuus'), (12, r'cum magna reuerentia disponis'),
         (13, r'uani (autem )?sunt (omnes )?homines'), (13, r'a magnitudine (enim )?(speciei|pulchritudinis)'), (14, r'initium (enim )?fornicationis'), (14, r'infandorum (enim )?idolorum cultura'), (16, r'sermo,? domine,? qui sanat omnia|tuus,? domine,? sermo,? qui sanat'),
         (16, r'omne delectamentum|panem angelorum'), (18, r'dum (quietum|medium) silentium|cum (enim )?quietum silentium'), (18, r'omnipotens sermo tuus')]
EXTRA = [(c, re.compile(r.replace('u', '[uv]').replace('i', '[ij]').replace(' ', r'\s*[,;:]?\s*'))) for c, r in EXTRA]
# pré-filtro por palavra (barato): primeira palavra rara das sequências não serve; usa um conjunto de radicais do latim destes capítulos
freq = collections.Counter(x for c, ws in TUDO.items() for x in set(ws[0]))
ja = ''
for f in glob.glob(os.path.join(C.RAIZ, 'sabedoria', '0*', 'base', '*-passagens-sobre-sabedoria.md')):
    ja += C.ler(f)
ja = re.sub(r'\[col\. \w+\]|\s+', '', ja)
ARQ = {}
for f in sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '**', 'cc_*.txt'), recursive=True)):
    m = re.search(r'cc_(\d+)\.txt$', f)
    if m:
        ARQ.setdefault(int(m.group(1)), f)
BONS = ('Augustinus', 'Bernardus Claraev', 'Gregorius I', 'Leo', 'Ambrosius', 'Hieronymus', 'Thomas')
ach = collections.defaultdict(list)
vistos = set()
for idno, f in sorted(ARQ.items()):
    t = C.ler(f)
    cab = t[:900].split('\n')
    if len(cab) < 5 or cab[3].startswith('Stack'):
        continue
    autor, obra = cab[3].strip(), cab[4].strip()
    if re.match(r'^(Liber |Biblia)', obra) or re.search(r'(?i)(in|super) (librum )?sapientia', obra) or idno == 8106:
        continue
    pl = 'Patrologia Latina' in t[:300]
    col = None
    for par in re.split(r'\n\s*\n', C.cc_limpo(t)):
        cols = re.findall(r'\[col\. (\w+)\]', par)
        antes, col = col, cols[-1] if cols else col
        if len(par) < 60 or re.match(r'^\s*(_{5,}|\d+: \()', par):
            continue
        txt = re.sub(r'\s+', ' ', re.sub(r'\[col\. \w+\]', ' ', par)).strip()
        low = txt.lower()
        w = C.norm(txt)
        n5, pos = collections.Counter(), {}
        for i in range(len(w) - 4):
            if w[i] in PRIM:
                c = G.get(tuple(w[i:i + 5]))
                if c:
                    n5[c] += 1
                    pos.setdefault(c, ' '.join(w[i:i + 5]))
        for c, r in EXTRA:
            m = r.search(low)
            if m:
                n5[c] += 2
                pos[c] = m.group(0)
        if not n5:
            continue
        chave = re.sub(r'\s+', '', txt)
        if chave[len(chave) // 3:len(chave) // 3 + 80] in ja:
            continue
        for c, n in n5.items():
            k = (c, chave[:200])
            if k in vistos:
                continue
            vistos.add(k)
            corte = txt
            if len(txt) > 2400:
                j = low.find(pos[c][:12].replace('u', 'u'))
                if j < 0:
                    j = max(range(0, len(txt), 700), key=lambda a: (C.cap_vg(txt[a:a + 1400], palavras=None) or {}).get(c, 0)) + 700
                a = max(0, j - 1100)
                corte = ('[…] ' if a else '') + txt[a:a + 2400] + ' […]'
            ach[c].append(dict(n=n, autor=autor, obra=obra, col=cols[0] if cols else antes, idno=idno, txt=corte, via=pos[c], pl=pl))
cont = {}
for c in ALVO:
    it = sorted(ach[c], key=lambda x: (not x['autor'].startswith(BONS), -x['n'], x['idno']))
    por, obras, sel, resto = collections.Counter(), collections.Counter(), [], []
    for x in it:
        if len(sel) < 30 and por[x['autor']] < 4 and obras[x['idno']] < 3:
            sel.append(x); por[x['autor']] += 1; obras[x['idno']] += 1
        else:
            resto.append(x)
    cont[c] = (len(sel), len(it))
    if not sel:
        continue
    sel.sort(key=lambda x: (x['autor'], x['obra'], x['col'] or ''))
    C.gravar(c, 'latinos-frases-sobre-sabedoria', f'Latinos que usam o texto de Sabedoria {c} (sem depender de «Sap.»)',
             {'Autor': 'vários latinos (ver o rótulo)', 'Obra': '; '.join(sorted({x['obra'] for x in sel}))[:900], 'Passagem': f'Sb {c}; {len(sel)} parágrafo(s)', 'Edição': 'PL e outras (Corpus Corporum)',
              'Fonte': 'https://mlat.uzh.ch/ : idno ' + ', '.join(map(str, sorted({x['idno'] for x in sel}))), 'Cobre': f'parágrafos com 5+ palavras seguidas ou frase de Sb {c} (corte APROXIMADO)', 'Oriental': 'não', 'Língua': 'la'},
             '\n\n'.join(f'**[{x["autor"]}, {x["obra"]}, {"PL " if x["pl"] else ""}col. {x["col"]} (cc {x["idno"]}); Sb {c}; achado por «{x["via"]}»]**\n\n{x["txt"]}' for x in sel),
             nota='Achado por máquina pelo texto citado; pode ser alusão ou fórmula litúrgica. Conferir autoria das obras espúrias da PL.')
    for x in resto[:10]:
        C.pista(c, 'mod-frases', f'{x["autor"]}, {x["obra"]}, col. {x["col"]} (cc {x["idno"]}): «{x["via"]}»')
C.gravar_extras('mod-frases')
C.finalizar()
M.registrar('sb-mod-frases', 'Latinos, segunda varredura Sb 10–19 (5+ palavras)', [c for c in ALVO if cont[c][0]], f'selecionados/achados {cont}')
print(cont)
