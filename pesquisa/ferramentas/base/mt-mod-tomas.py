"""Santo Tomás: Mateus na Suma (páginas do Corpus Thomisticum em cache): artigos inteiros das perícopes, pistas por versículo e trechos que explicam.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mt-mod-tomas.py"""
import collections, glob, html, importlib, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _mateus_comum as C
M = importlib.import_module('mt-mod-comum')
L = importlib.import_module('mt-mod-latinos') if False else None
RX = re.compile(r'(?:ct_)?(sth\d{4}|scg\d{4}|qd\w\d{2,4})\.html?$')
PECA = re.compile(r'<P TITLE="([^"]+)">(.*?)</P>', re.S | re.I)
CIT = re.compile(r'(?<![\wÀ-ÿ])(?:Matthaei|Matthaeus|Matth|Matt)\b\.?\s*(?P<c>[IVXL]+(?![\w])|\d{1,2}(?!\d))(?:\s*[,.]\s*(?P<v>\d{1,2})(?!\d))?')

pags = {}
for f in sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '**', '*.htm*'), recursive=True)):
    m = RX.match(os.path.basename(f))
    if m and os.path.getsize(f) > 5000:
        pags.setdefault(m.group(1), f)

pecas = []
for pg, f in sorted(pags.items()):
    b = open(f, 'rb').read()
    h = b.decode('utf-8' if b'charset=utf-8' in b[:2000].lower() else 'latin-1', 'replace')
    for pm in PECA.finditer(h):
        rot = pm.group(1).strip()
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', pm.group(2)))).strip()
        pecas.append((rot, pg, t))

ARTIGOS = [(5, r'I-II q\. 69 ', 'as bem-aventuranças (I-II q. 69)'), (6, r'II-II q\. 83 a\. 9 ', 'o Pai-Nosso (II-II q. 83 a. 9)'),
           (2, r'III q\. 36 ', 'a manifestação de Cristo aos magos (III q. 36)'), (3, r'III q\. 39 ', 'o batismo de Cristo (III q. 39)'),
           (4, r'III q\. 41 ', 'a tentação (III q. 41)'), (17, r'III q\. 45 ', 'a transfiguração (III q. 45)'), (5, r'I-II q\. 108 a\. 3 ', 'o Sermão da Montanha (I-II q. 108 a. 3)')]
partes = collections.defaultdict(list)
for cap, rx, nome in ARTIGOS:
    xs = [(r, p, t) for r, p, t in pecas if re.match(rx, r + ' ')]
    if not xs:
        print('FALTA', nome)
        C.pista(cap, 'mod-tomas', f'Santo Tomás, Suma, {nome}: página não está no cache.')
        continue
    partes[cap].append((nome, xs))
for cap, L_ in partes.items():
    C.gravar(cap, 'tomas-suma', f'Santo Tomás de Aquino: Suma, sobre Mateus {cap}',
             {'Autor': 'Santo Tomás de Aquino (c. 1225–1274)', 'Obra': 'Summa theologiae: ' + '; '.join(n for n, _ in L_), 'Passagem': f'Mt {cap}', 'Edição': 'Corpus Thomisticum (texto leonino)',
              'Fonte': ' ; '.join(sorted({f'https://www.corpusthomisticum.org/{p}.html' for _, xs in L_ for _, p, _ in xs})), 'Cobre': 'as questões/artigos inteiros', 'Oriental': 'não', 'Língua': 'latim'},
             '\n\n'.join(f'## {n}\n\n' + '\n\n'.join(f'**[{r}]** {t}' for r, _, t in xs) for n, xs in L_))

por = collections.defaultdict(list)
inteiros = [re.compile(rx) for _, rx, _ in ARTIGOS]
for rot, pg, t in pecas:
    if any(x.match(rot + ' ') for x in inteiros) or 'Matt' not in t:
        continue
    for m in CIT.finditer(t):
        s = m.group('c')
        try:
            c = int(s) if s.isdigit() else C.romano(s)
        except KeyError:
            continue
        if not 1 <= c <= 28:
            continue
        v = int(m.group('v')) if m.group('v') else None
        jan = t[max(0, m.start() - 300):m.end() + 450]
        pts = C.cap_vg(jan, palavras=None).get(c, 0)
        corpo = bool(re.search(r' ad \d| co\.', rot))
        explica = corpo and pts >= 2
        por[c].append((v, rot, pg, t[max(0, m.start() - 100):m.end() + 100], t, explica, pts + 3 * explica + 2 * pg.startswith('sth')))
tc, n = [], 0
for c in C.CAPS:
    vistos, porv = set(), collections.Counter()
    for v, rot, pg, ctx, t, ex, sc in sorted(por[c], key=lambda x: (x[0] or 99, -x[6], x[2], x[1])):
        if (rot, v) in vistos:
            continue
        vistos.add((rot, v)); porv[v] += 1
        if porv[v] > 4:
            continue
        n += 1
        C.pista(c, 'mod-tomas', f'Santo Tomás, {rot}: Mt {c},{v or "?"} («…{ctx}…») — https://www.corpusthomisticum.org/{pg}.html')
    for v, q in sorted(porv.items(), key=lambda x: x[0] or 99):
        if q > 4:
            C.pista(c, 'mod-tomas', f'Santo Tomás: mais {q - 4} lugar(es) citam Mt {c},{v or "?"}.')
    sel, ja, pv = [], set(), collections.Counter()
    for x in sorted((x for x in por[c] if x[5]), key=lambda x: (-x[6], x[2], x[1])):
        if x[1] not in ja and len(sel) < 8 and pv[x[0]] < 2:
            sel.append(x); ja.add(x[1]); pv[x[0]] += 1
    if sel:
        tc.append(c)
        sel.sort(key=lambda x: (x[0] or 99, x[2], x[1]))
        C.gravar(c, 'tomas-passagens', f'Santo Tomás de Aquino: passagens que explicam Mateus {c}',
                 {'Autor': 'Santo Tomás de Aquino (c. 1225–1274)', 'Obra': '; '.join(sorted({x[1].split(' q.')[0] + ' q.' + x[1].split(' q.')[1].split()[0] for x in sel if ' q.' in x[1]}))[:600] or 'Suma', 'Passagem': f'Mt {c}; {len(sel)} trecho(s)', 'Edição': 'Corpus Thomisticum (texto latino)',
                  'Fonte': ' ; '.join(sorted({f'https://www.corpusthomisticum.org/{x[2]}.html' for x in sel})), 'Cobre': 'parágrafos do artigo que citam e explicam o versículo (escolha por máquina)', 'Oriental': 'não', 'Língua': 'latim'},
                 '\n\n'.join(f'**[{rot}; Mt {c},{v or "?"}]**\n\n{t[:2400]}' for v, rot, pg, ctx, t, ex, sc in sel),
                 nota='Escolha por máquina (resposta ou corpo com o texto do versículo): conferir se comenta ou só cita.')
C.gravar_extras('mod-tomas')
C.finalizar()
sth = sum(1 for p in pags if p.startswith('sth'))
M.registrar('mt-mod-tomas.py', 'Santo Tomás: artigos das perícopes, trechos e pistas', tc + list(partes), f'{n} pistas; {len(pags)} páginas ({sth} da Suma); Suplemento e obras não baixadas não vistas', len(tc) + len(partes))
print(n, len(pags), sth, len(tc), {c: len(v) for c, v in partes.items()})
