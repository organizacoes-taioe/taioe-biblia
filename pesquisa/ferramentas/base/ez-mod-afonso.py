"""Santo Afonso: todas as citações «Ezech.»/«Ez.»/«Ezechiele» das Opera omnia italiane, pela concordância do IntraText (via web.archive.org).
As concordâncias (c_ez.htm, c_ezech.htm, c_ezechiel.htm, c_ezechiele.htm) estão em cache/ezequiel/modernos/santos/afonso.

    python3 -I -X utf8 pesquisa/ferramentas/base/ez-mod-afonso.py      (repetir até «faltam 0»; com --gravar grava assim mesmo)

Grava <ccc>/base/afonso-passagens-sobre-ezequiel.md (até 8 parágrafos por capítulo); o resto vira pista.
"""
import collections, concurrent.futures as fut, html, importlib.util, os, re, sys, time, urllib.request
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _ezequiel_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'ez-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
D = os.path.join(C.CACHE, 'modernos', 'santos', 'afonso')
BASE = 'https://www.intratext.com/IXT/ITASA0000/'
ent = []
vistos_e = set()
for nomec in ('c_ez.htm', 'c_ezech.htm', 'c_ezechiel.htm', 'c_ezechiele.htm'):
    h = C.ler(os.path.join(D, nomec), 'latin-1')
    pre = h[h.find('<pre>') + 5:h.rfind('</pre>')]
    obra = None
    for l in pre.split('\n'):
        m = re.match(r'<b>([^<]*\[\d+\])</b>', l)
        if m:
            obra = html.unescape(m.group(1)); continue
        m = re.search(r'(?:^|>)\s*(?:<b>)?\s*(\d+)(?:</b>)?\s*<a href=\.\./([\w/]+\.HTM)#(\w+)>', l)
        if not m:
            continue
        t = ' '.join(html.unescape(re.sub(r'<[^>]+>', '', l)).split()).replace(' .', '.').replace('( ', '(')
        q = re.search(r'\b(?:Ez|Ezech|Ezechiel|Ezechiele|Ezec)\b\s*\.?\s*,?\s*(?:c(?:ap)?\s*\.\s*)?([IVXL]+|\d{1,2})(?![\d\w])(?:\s*[.,]\s*\[?(\d{1,2}))?', t)
        c = M.numero(q.group(1)) if q else None
        v = int(q.group(2)) if q and q.group(2) else None
        if nomec == 'c_ezechiele.htm' and not c:
            continue
        for cc, vv in (M.nossos(c, v) if c else [(None, None)]):
            if (m.group(2), m.group(3), cc) in vistos_e:
                continue
            vistos_e.add((m.group(2), m.group(3), cc))
            ent.append(dict(n=int(m.group(1)), pg=m.group(2), anc=m.group(3), obra=obra, c=cc, v=vv, linha=t.split('|', 1)[-1].strip()))
semcap = [e for e in ent if not e['c']]
por = collections.defaultdict(list)
for e in ent:
    if e['c']:
        por[e['c']].append(e)
sel = {}
for c, l in por.items():
    obras, s = collections.Counter(), []
    for e in sorted(l, key=lambda e: not re.search(r'(?i)natale|passione|incarnazione|novena|gesù cristo|glorie', e['obra'] or '')):
        if len(s) < 8 and obras[e['pg']] < 1 and obras[e['obra']] < 4:
            s.append(e); obras[e['pg']] += 1; obras[e['obra']] += 1
    sel[c] = s


def arq(pg):
    return os.path.join(D, pg.replace('/', '_'))


def baixa(pg):
    p = arq(pg)
    if os.path.exists(p):
        return True
    try:
        req = urllib.request.Request('https://web.archive.org/web/2020id_/http://www.intratext.com/IXT/ITASA0000/' + pg, headers={'User-Agent': C.UA})
        d = urllib.request.urlopen(req, timeout=40).read()
        if len(d) < 1500:
            return False
        open(p, 'wb').write(d); return True
    except Exception:
        return False


pgs = sorted({e['pg'] for s in sel.values() for e in s})
falta = [p for p in pgs if not os.path.exists(arq(p))]
t0 = time.time()
erros = 0
def uma(p):
    if time.time() - t0 < 90:
        time.sleep(2)
        print(p, baixa(p), round(time.time() - t0), flush=True)


PRI = {e['pg'] for s in sel.values() for e in s if re.search(r'(?i)natale|passione|incarnazione|novena', e['obra'] or '')}
falta.sort(key=lambda p: p not in PRI)
with fut.ThreadPoolExecutor(1) as ex:
    list(ex.map(uma, falta))
falta = [p for p in pgs if not os.path.exists(arq(p))]
print('entradas', len(ent), 'sem capítulo', len(semcap), 'páginas', len(pgs), 'faltam', len(falta))
if falta and '--gravar' not in sys.argv:
    sys.exit(0)

caps = []
for c in sorted(sel):
    partes, obras, fontes = [], [], []
    for e in sel[c]:
        p = arq(e['pg'])
        u = BASE + e['pg'] + '#' + e['anc']
        if not os.path.exists(p):
            C.pista(c, 'mod-afonso', f'Santo Afonso, {e["obra"]}: «{e["linha"]}» — {u} (página não baixada)'); continue
        x = open(p, 'rb').read().decode('latin-1')
        tit = html.unescape(re.sub(r'\s+', ' ', (re.search(r'(?is)<title>(.*?)</title>', x) or [0, ''])[1])).replace(' - IntraText CT', '')
        k = re.search(rf'<a name="?{e["anc"]}\b', x, re.I)
        k = k.start() if k else max(0, x.find('Ez'))
        nota = ''
        mn = re.findall(r'name="?\$(\w+)"? href="?#-', x[max(0, k - 250):k])
        if mn:   # citação em nota de rodapé: vai à chamada no corpo
            q = re.search(rf'name="?-{mn[-1]}\b', x)
            if q:
                nota = '\n\n(nota do autor: ' + e['linha'][-120:] + ')'
                k = q.start()
        ini = [m.start() for m in re.finditer(r'(?i)<p\b|<br\s*/?>\s*<br', x[:k])]
        a = ini[-1] if ini else max(0, k - 1500)
        a = max(a, k - 2500)
        f = re.search(r'(?i)<p\b|<br\s*/?>\s*<br|<hr', x[k + 200:])
        b = min(k + 200 + f.start() if f else k + 1500, k + 1800)
        seg = html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'(?i)<br\s*/?>|<p\b[^>]*>', '\n', x[a:b])))
        seg = re.sub(r'\n\s*\n+', '\n\n', seg).strip()
        if len(seg) < 200:
            seg = html.unescape(re.sub(r'<[^>]+>', '', x[max(0, k - 900):k + 900])).strip()
        if not re.search(r'Ez', seg + nota) or len(seg) < 200:
            C.pista(c, 'mod-afonso', f'Santo Afonso, {e["obra"]}: «{e["linha"][:200]}» — {u} (trecho não cortado)'); continue
        partes.append(f'**[{tit}; Ez {c},{e["v"] or "?"}] — {u}**\n\n{seg}'); obras.append(tit.split(':')[0]); fontes.append(u)
    for e in por[c]:
        if e not in sel[c]:
            C.pista(c, 'mod-afonso', f'Santo Afonso, {e["obra"]}: «{e["linha"][:200]}» — {BASE}{e["pg"]}#{e["anc"]}')
    if partes:
        caps.append(c)
        C.gravar(c, 'afonso-passagens-sobre-ezequiel', f'Santo Afonso Maria de Ligório: passagens sobre Ezequiel {c}',
                 {'Autor': 'Santo Afonso Maria de Ligório (1696–1787)', 'Obra': 'Opera omnia italiane: ' + '; '.join(sorted(set(obras))), 'Passagem': f'Ez {c}; {len(partes)} trecho(s)', 'Edição': 'IntraText (cópia do web.archive.org)',
                  'Fonte': ' ; '.join(fontes), 'Cobre': 'o parágrafo em volta de cada citação «Ez.»/«Ezechiele» (concordância completa da palavra)', 'Oriental': 'não', 'Língua': 'it'},
                 '\n\n'.join(partes), nota='Referência lida na própria obra (numeração da Vulgata); corte por parágrafo, por máquina.')
for e in semcap:
    print('  sem cap:', e['obra'], e['linha'][:100])
C.gravar_extras('mod-afonso')
C.finalizar()
M.registrar('ez-mod-afonso', 'Santo Afonso, Opera omnia italiane (concordâncias «ez», «ezech», «ezechiel», «ezechiele»)', caps, f'{len(ent)} citações ({len(semcap)} sem capítulo lido); {len(pgs)} páginas, {len(falta)} não baixadas (pista)')
print({c: len(sel[c]) for c in sorted(sel)})
