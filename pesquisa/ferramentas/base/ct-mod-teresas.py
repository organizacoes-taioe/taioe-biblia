"""Santa Teresinha (poesias, orações, cartas) e Santa Teresa (Moradas): passagens que citam ou ecoam o Cântico.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ct-mod-teresas.py

Baixa (uma vez, 4 de cada vez) as páginas de archives.carmeldelisieux.fr; usa os índices ter-idx-*.html já salvos.
"""
import collections, concurrent.futures as F, glob, html, importlib.util, json, os, re, sys, urllib.request
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _cantico_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'ct-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
D = os.path.join(C.CACHE, 'modernos', 'santos')
T = os.path.join(D, 'teresinha')
os.makedirs(T, exist_ok=True)

urls = set()
for f in glob.glob(os.path.join(D, 'ter-idx-*.html')):
    urls.update(re.findall(r'href="(https://archives\.carmeldelisieux\.fr/(?:archive/(?:pn-|ps-|pri)[^"#?]*|correspondance/lt-[^"#?]*))"', C.ler(f)))


def pegar(u):
    p = os.path.join(T, u.rstrip('/').rsplit('/', 1)[1][:90] + '.html')
    if not os.path.exists(p):
        try:
            req = urllib.request.Request(u, headers={'User-Agent': C.UA})
            dados = urllib.request.urlopen(req, timeout=20).read()
            open(p, 'wb').write(dados)
        except Exception:  # noqa
            return u, None
    return u, p


with F.ThreadPoolExecutor(4) as ex:
    res = list(ex.map(pegar, sorted(urls)))


def texto(p):
    b = C.ler(p)
    if '"content_one"' in b:
        out = []
        for m in re.finditer(r'"(content_one|content_two)"\s*:\s*"((?:[^"\\]|\\.)*)"', b, re.S):
            try:
                out.append(json.loads(f'"{m.group(2)}"', strict=False))
            except ValueError:
                out.append(m.group(2))
        b = '\n'.join(out)
    else:
        m = re.search(r'(?is)<main\b.*?</main>|<article\b.*?</article>', b)
        b = re.sub(r'(?is)<(script|style|nav|footer|header)\b.*?</\1>', ' ', m.group(0) if m else b)
    b = re.sub(r'(?i)<(br|/p|p|/h\d|h\d)\b[^>]*>', '\n', b)
    b = html.unescape(re.sub(r'<[^>]+>', ' ', b))
    return re.sub(r'\n\s*\n+', '\n\n', re.sub(r'[\xa0 \t]+', ' ', b)).strip()


FR = [(1, r'qu.il me baise|baiser de (sa|ta) bouche'), (1, r'[Aa]ttirez[- ]moi|[Aa]ttire[- ]moi|odeur de (tes|vos) parfums|huile répandue'), (1, r'[Jj]e suis noire'), (2, r'[Ll]is (entre|au milieu) (les |des )épines|fleur des champs'),
      (2, r'à l.ombre de (celui|mon [Bb]ien)'), (2, r'[Ll].hiver (est|a) (passé|fini)|les pluies ont (cessé|disparu)|[Ll]ève[- ]toi, ma (bien[- ]aimée|colombe)'), (2, r'petits renards'), (2, r'[Mm]on [Bb]ien[- ]?[Aa]imé est à moi'),
      (4, r'[Jj]ardin fermé|blessé (mon|ton) c[œoe]+ur|un (seul )?cheveu'), (5, r'[Jj]e dors,? (mais|et) mon c[œoe]+ur veille|blanc et vermeil|le choisi entre mille'), (7, r'chœurs de musique|choeurs de musique|Sulamite'), (8, r'fort comme la [Mm]ort|les grandes eaux')]
FR = [(c, re.compile(r.replace(' ', r'\s+'), re.I)) for c, r in FR]
ach = collections.defaultdict(list)
lidas = 0
for u, p in res:
    if not p:
        continue
    lidas += 1
    t = texto(p)
    nome = u.rstrip('/').rsplit('/', 1)[1]
    hits = [(c, i, j, cit) for c, v, i, j, cit in M.citacoes(t)] + [(c, m.start(), m.end(), m.group(0)) for c, r in FR for m in r.finditer(t)]
    vistos = collections.defaultdict(int)
    for c, i, j, cit in sorted(hits):
        if i < vistos[c]:
            continue
        a, b = max(0, i - 500), min(len(t), j + 500)
        vistos[c] = b
        ach[c].append((nome, u, cit, ('[…] ' if a else '') + t[a:b].strip() + (' […]' if b < len(t) else '')))
caps = {}
for c in C.CAPS:
    it = sorted(ach[c], key=lambda x: (not x[0].startswith('lt-'), x[0]))
    if not it:
        continue
    sel = it[:16]
    caps[c] = len(sel)
    C.gravar(c, 'teresinha-cartas-poesias-oracoes', f'Santa Teresinha: cartas, poesias e orações que ecoam o Cântico {c}',
             {'Autor': 'Santa Teresa do Menino Jesus (1873–1897)', 'Obra': 'Cartas, poesias e orações', 'Passagem': f'Ct {c}; {len(sel)} trecho(s)', 'Edição': 'Archives du Carmel de Lisieux (edição moderna: citação curta)',
              'Fonte': ' ; '.join(x[1] for x in sel)[:1200], 'Cobre': 'só as janelas em volta da expressão (corte APROXIMADO)', 'Oriental': 'não', 'Língua': 'fr'},
             '\n\n'.join(f'**[{n}; achado por «{cit}»] — {u}**\n\n{tx}' for n, u, cit, tx in sel), nota='Edição moderna: citação curta. Expressões achadas por máquina; conferir se é eco do Cântico.')
    for x in it[16:]:
        C.pista(c, 'mod-teresas', f'Teresinha, {x[0]}: «{x[2]}» — {x[1]}')
M.registrar('ct-mod-teresas:teresinha', 'Teresinha: cartas, poesias, orações', caps, f'{lidas}/{len(urls)} páginas; trechos {caps}')
print(len(urls), lidas, caps)

# ---------- Moradas
f = glob.glob(os.path.join(C.RAIZ, 'cache', 'numeros20-modernos', 'teresa', '*Las_*.txt'))[0]
t = C.ler(f)
if t.count('\ufffd') > 50:
    t = C.ler(f, 'cp1252')
t = re.sub(r'[ \t]+', ' ', t)
MOR = [(1, r'[Bb]és[ea]me|beso de (su|tu) boca'), (2, r'bodega|vino[^.]{0,20}celario'), (2, r'Cantares'), (2, r'mi Amado a mí|yo a mi Amado'), (8, r'fuerte como la muerte')]
it = collections.defaultdict(list)
for c, r in MOR:
    for m in re.finditer(r, t):
        a, b = max(0, m.start() - 900), min(len(t), m.end() + 900)
        if any(not (b < x or a > y) for l in it.values() for x, y, _ in l):
            continue
        it[c].append((a, b, m.group(0)))
caps = {}
for c, l in sorted(it.items()):
    caps[c] = len(l)
    C.gravar(c, 'teresa-moradas', f'Santa Teresa de Jesus: Moradas, passagens sobre o Cântico {c}', {'Autor': 'Santa Teresa de Jesus (1515–1582)', 'Obra': 'Moradas del castillo interior', 'Passagem': f'Ct {c}; {len(l)} trecho(s)',
             'Edição': 'texto digital (documentacatholicaomnia)', 'Fonte': 'https://documentacatholicaomnia.eu/03d/ (Santa Teresa, ES)', 'Cobre': 'janelas em volta de «bodega», «beso», «Cantares», «Amado» (corte APROXIMADO)', 'Oriental': 'não', 'Língua': 'es'},
             '\n\n'.join(f'**[achado por «{k}»]**\n\n[…] {t[a:b].strip()} […]' for a, b, k in l), nota='Corte por janela. Passagens sobre «Cantares» sem versículo ficam no cap. 2: conferir.')
M.registrar('ct-mod-teresas:moradas', 'Santa Teresa, Moradas', caps, f'janelas {caps}; capítulo do Cântico presumido pela expressão')
print('moradas', caps)
C.gravar_extras('mod-teresas')
