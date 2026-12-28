"""Santo Tomás: Isaías na Suma (e nas outras páginas do Corpus Thomisticum em cache): PISTA por versículo e TRECHO quando
a resposta ou o corpo do artigo o explica. O comentário corrido (Expositio super Isaiam, cis*) é do grupo lat.

    python3 -I -X utf8 pesquisa/ferramentas/base/is-mod-tomas.py baixar     # as 87 páginas da Suma; repetir até «faltam 0»
    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/is-mod-tomas.py
"""
import collections, glob, html, importlib.util, os, re, sys, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _isaias_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'is-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
RX = re.compile(r'(?:ct_)?((?:sth|scg|qd|snp|cth|cps|cio|c[a-hj-z][a-z]?)\d{2,4})\.html?$')


def paginas():
    T = {}
    for f in sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '*', '**', '*.htm*'), recursive=True)):
        m = RX.match(os.path.basename(f))
        if m and not m.group(1).startswith('cis') and os.path.getsize(f) > 5000:
            T.setdefault(m.group(1), f)
    return T


if sys.argv[1:] == ['baixar']:
    D = os.path.join(C.CACHE, 'modernos', 'tomas')
    nomes = sorted(set(re.findall(r'sth[1-9]\d{3}(?=\.html)', C.ler(os.path.join(D, 'iopera.html')))))
    falta = [n for n in nomes if n not in paginas()]
    t0 = time.time()
    for n in falta:
        if time.time() - t0 > 80:
            break
        try:
            C.baixar(f'https://www.corpusthomisticum.org/{n}.html', f'modernos/tomas/{n}.html', minimo=5000, tentativas=1, timeout=30)
        except Exception as e:  # noqa
            print(n, e)
    print(len(nomes), 'faltam', len([n for n in nomes if n not in paginas()]))
    sys.exit()

PECA = re.compile(r'<P TITLE="([^"]+)">(.*?)</P>', re.S | re.I)
TODAS = paginas()
por = collections.defaultdict(list)
for pg, f in sorted(TODAS.items()):
    b = open(f, 'rb').read()
    if b'Isai' not in b and b'Isa.' not in b:
        continue
    h = b.decode('utf-8' if b'charset=utf-8' in b[:2000].lower() else 'latin-1', 'replace')
    for pm in PECA.finditer(h):
        if 'Isa' not in pm.group(2):
            continue
        rot = pm.group(1).strip()
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', pm.group(2)))).strip()
        for c0, v0, i, j, cit in M.citacoes(t):
            jan = t[max(0, i - 300):j + 450]
            for c, v in M.nossos(c0, v0):
                pts = M.pontos(c, jan)[0]
                v2 = v or M.versiculo(c, t[j:j + 250])
                corpo = bool(re.search(r' ad \d| co\.', rot))
                explica = corpo and bool(M.EXPLICA.search(t[max(0, i - 250):j + 450]))
                por[c].append((v2, rot, pg, t[max(0, i - 120):j + 110], t, explica and pts >= 1, pts + 3 * explica + 2 * pg.startswith('sth')))
n, tot, caps_t = 0, {}, []
for c in C.CAPS:
    vistos, porv = set(), collections.Counter()
    for v, rot, pg, ctx, t, ex, sc in sorted(por[c], key=lambda x: (x[0] or 99, -x[6], x[2], x[1])):
        if (rot, v) in vistos:
            continue
        vistos.add((rot, v)); porv[v] += 1
        if porv[v] > 6:
            continue
        n += 1
        C.pista(c, 'mod-tomas', f'Santo Tomás, {rot}: Is {c},{v or "?"} («…{ctx}…») — https://www.corpusthomisticum.org/{pg}.html')
    for v, q in sorted(porv.items(), key=lambda x: x[0] or 99):
        if q > 6:
            C.pista(c, 'mod-tomas', f'Santo Tomás: mais {q - 6} lugar(es) citam Is {c},{v or "?"} (teto de 6).')
    tot[c] = len(vistos)
    if not vistos:
        C.ausente(c, 'mod-tomas', f'Santo Tomás: nenhuma citação de Isaías {c} na Suma e nas páginas do Corpus Thomisticum em cache.')
    sel, ja, pv = [], set(), collections.Counter()
    for x in sorted((x for x in por[c] if x[5]), key=lambda x: (-x[6], x[2], x[1])):
        if x[1] not in ja and len(sel) < 8 and pv[x[0]] < 2:
            sel.append(x); ja.add(x[1]); pv[x[0]] += 1
    if sel:
        caps_t.append(c)
        sel.sort(key=lambda x: (x[0] or 99, x[2], x[1]))
        C.gravar(c, 'tomas-passagens-sobre-isaias', f'Santo Tomás de Aquino: passagens que explicam Isaías {c}',
                 {'Autor': 'Santo Tomás de Aquino (c. 1225–1274)', 'Obra': '; '.join(sorted({x[1].split(',')[0] for x in sel}))[:600], 'Passagem': f'Is {c}; {len(sel)} trecho(s)', 'Edição': 'Corpus Thomisticum (texto latino)',
                  'Fonte': ' ; '.join(sorted({f'https://www.corpusthomisticum.org/{x[2]}.html' for x in sel})), 'Cobre': 'parágrafos do artigo que citam e explicam o versículo (escolha por máquina)', 'Oriental': 'não', 'Língua': 'la'},
                 '\n\n'.join(f'**[{rot}; Is {c},{v or "?"}]**\n\n{t[:2600]}' for v, rot, pg, ctx, t, ex, sc in sel),
                 nota='Escolha por máquina (resposta ou corpo com fórmula de explicação e texto do versículo): conferir se comenta ou só cita.')
C.gravar_extras('mod-tomas')
C.finalizar()
sth = sum(1 for p in TODAS if p.startswith('sth'))
M.registrar('is-mod-tomas', 'Santo Tomás (Suma e páginas em cache): pistas por versículo e trechos', caps_t, f'{n} pistas; trechos em {len(caps_t)} caps; {len(TODAS)} páginas ({sth} da Suma); Suplemento e obras não baixadas não vistas')
print(n, len(TODAS), sth, len(caps_t), sum(tot.values()))
