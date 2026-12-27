"""Santo Tomás: o que cita o Eclesiastes na Suma (e nas outras obras já em cache), como PISTA por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ec-mod-tomas.py

Fonte: Corpus Thomisticum. «Eccle./Eccles./Eccl. N, v» (nunca Eccli.); «Eccl.» só com palavra do versículo conferida pelo autor da pesquisa.
"""
import concurrent.futures as F, glob, html, importlib.util, os, re, sys, urllib.request, collections
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _eclesiastes_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'ec-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)

DEST = os.path.join(C.CACHE, 'modernos', 'santos')
os.makedirs(DEST, exist_ok=True)
TODAS = {}
for f in sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '**', '*.htm*'), recursive=True)):
    m = re.match(r'(?:ct_)?((?:sth|scg|qd|snp|cth|cps|cio|c[a-z]{1,3})\d{2,4})\.html?$', os.path.basename(f))
    if m:
        TODAS.setdefault(m.group(1), f)
io = C.ler(glob.glob(os.path.join(C.RAIZ, 'cache', '*', 'modernos', 'santos', 'iopera.html'))[0])
falta = [p for p in sorted(set(re.findall(r'(sth\d{4})\.html', io))) if not p.endswith('000') and p not in TODAS]


def pegar(p):
    d = os.path.join(DEST, p + '.html')
    try:
        req = urllib.request.Request(f'https://www.corpusthomisticum.org/{p}.html', headers={'User-Agent': C.UA})
        open(d, 'wb').write(urllib.request.urlopen(req, timeout=25).read())
        return p, d
    except Exception:  # noqa
        return p, None


with F.ThreadPoolExecutor(10) as ex:
    res = list(ex.map(pegar, falta))
TODAS.update({p: d for p, d in res if d})
falhou = [p for p, d in res if not d]

PECA = re.compile(r'<P TITLE="([^"]+)">(.*?)</P>', re.S | re.I)
REF = re.compile(r'(?<![\w])(Eccle|Eccles|Eccl|Ecclesiast(?:es|is|e|en)?)(?![a-z])\.?\s+([IVXL]+|\d{1,2})\b(?:\s*,\s*(\d{1,2}))?')
por = collections.defaultdict(list)
for pg, f in sorted(TODAS.items()):
    b = open(f, 'rb').read()
    if b'Eccl' not in b:
        continue
    h = b.decode('latin-1' if b'charset=utf-8' not in b[:2000].lower() else 'utf-8', 'replace')
    for m in PECA.finditer(h):
        if 'Eccl' not in m.group(2):
            continue
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', m.group(2)))).strip()
        for r in REF.finditer(t):
            c = int(r.group(2)) if r.group(2).isdigit() else C.romano(r.group(2))
            if 1 <= c <= 12:
                por[c].append((m.group(1).strip(), r.group(3), pg, t[max(0, r.start() - 140):r.end() + 90], r.group(1)))
n = 0
for c in C.CAPS:
    vistos = set()
    for rot, v, pg, ctx, ab in sorted(por[c], key=lambda x: (int(x[1] or 99), x[0])):
        if (rot, v) in vistos:
            continue
        vistos.add((rot, v)); n += 1
        C.pista(c, 'mod-tomas', f'Santo Tomás, {rot}: Ecl {c},{v or "?"}' + (' (abreviado «Eccl.»: conferir se não é Eclesiástico)' if ab == 'Eccl' else '') + f' («…{ctx}…») — https://www.corpusthomisticum.org/{pg}.html')
    if not vistos:
        C.ausente(c, 'mod-tomas', f'Santo Tomás: nenhuma citação «Eccle. {c}» nas páginas varridas.')
C.gravar_extras('mod-tomas')
M.registrar('ec-mod-tomas', 'Santo Tomás (Suma e páginas em cache): pistas por versículo', [c for c in C.CAPS if por[c]], f'{n} citações como pista; {len(TODAS)} páginas, {len(falhou)} falharam', arquivos=0)
print(n, len(TODAS), 'falharam', len(falhou), {c: len(por[c]) for c in C.CAPS})
