"""Santo Tomás: o que cita a Sabedoria («Sap. N, v») na Suma e nas outras páginas do Corpus Thomisticum em cache, como PISTA por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/sb-mod-tomas.py
"""
import collections, glob, html, importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _sabedoria_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'sb-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
PECA = re.compile(r'<P TITLE="([^"]+)">(.*?)</P>', re.S | re.I)
TODAS = {}
for f in sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '*', '**', '*.htm*'), recursive=True)):
    m = re.match(r'(?:ct_)?((?:sth|scg|qd|snp|cth|cps|cio|c[a-z]{1,3})\d{2,4})\.html?$', os.path.basename(f))
    if m:
        TODAS.setdefault(m.group(1), f)
por = collections.defaultdict(list)
for pg, f in sorted(TODAS.items()):
    b = open(f, 'rb').read()
    if b'Sap' not in b:
        continue
    h = b.decode('utf-8' if b'charset=utf-8' in b[:2000].lower() else 'latin-1', 'replace')
    for pm in PECA.finditer(h):
        if 'Sap' not in pm.group(2):
            continue
        rot = pm.group(1).strip()
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', pm.group(2)))).strip()
        for c, v, i, j, cit in M.citacoes(t):
            por[c].append((v, rot, pg, t[max(0, i - 140):j + 90]))
n, tot = 0, {}
for c in C.CAPS:
    vistos, porv = set(), collections.Counter()
    for v, rot, pg, ctx in sorted(por[c], key=lambda x: (x[0] or 99, not x[2].startswith('sth'), x[2], x[1])):
        if (rot, v) in vistos:
            continue
        vistos.add((rot, v)); porv[v] += 1
        if porv[v] > 6:   # teto por versículo; o resto, só contado
            continue
        n += 1
        C.pista(c, 'mod-tomas', f'Santo Tomás, {rot}: Sb {c},{v or "?"} («…{ctx}…») — https://www.corpusthomisticum.org/{pg}.html')
    for v, q in sorted(porv.items(), key=lambda x: x[0] or 99):
        if q > 6:
            C.pista(c, 'mod-tomas', f'Santo Tomás: mais {q - 6} lugar(es) citam Sb {c},{v or "?"} (teto de 6; rodar o script sem teto).')
    tot[c] = len(vistos)
    if not vistos:
        C.ausente(c, 'mod-tomas', f'Santo Tomás: nenhuma citação «Sap. {c}» nas páginas varridas.')
C.gravar_extras('mod-tomas')
sth = sum(1 for p in TODAS if p.startswith('sth'))
M.registrar('sb-mod-tomas', 'Santo Tomás (Suma e páginas em cache): pistas por versículo', [c for c in C.CAPS if por[c]], f'{n} pistas listadas; {len(TODAS)} páginas em cache ({sth} da Suma; não é a obra inteira); contagem {tot}', arquivos=0)
print(n, len(TODAS), sth, tot)
