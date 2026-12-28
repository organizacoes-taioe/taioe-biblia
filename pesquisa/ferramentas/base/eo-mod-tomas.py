"""Santo Tomás: «Eccli. N, v» na Suma e nas outras páginas do Corpus Thomisticum em cache: PISTA por versículo e TRECHO quando
o parágrafo (resposta ou corpo do artigo) explica o versículo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/eo-mod-tomas.py
"""
import collections, glob, html, importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _eclesiastico_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'eo-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
PECA = re.compile(r'<P TITLE="([^"]+)">(.*?)</P>', re.S | re.I)
EXPLICA = re.compile(r'intelligi|intelligen|intelligitur|exponi|dicendum quod (illud|hoc|verbum|auctoritas)|quod (autem )?dicitur|verbum illud|auctoritas illa|loquitur|ostendit', re.I)
TODAS = {}
for f in sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '*', '**', '*.htm*'), recursive=True)):
    m = re.match(r'(?:ct_)?((?:sth|scg|qd|snp|cth|cps|cio|c[a-z]{1,3})\d{2,4})\.html?$', os.path.basename(f))
    if m:
        TODAS.setdefault(m.group(1), f)
por = collections.defaultdict(list)
for pg, f in sorted(TODAS.items()):
    b = open(f, 'rb').read()
    if b'Eccli' not in b and b'Sirac' not in b:
        continue
    h = b.decode('utf-8' if b'charset=utf-8' in b[:2000].lower() else 'latin-1', 'replace')
    for pm in PECA.finditer(h):
        if 'Eccli' not in pm.group(2) and 'Sirac' not in pm.group(2):
            continue
        rot = pm.group(1).strip()
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', pm.group(2)))).strip()
        for c, v, i, j, cit, amb in M.citacoes(t):
            if amb:
                continue
            explica = bool(re.search(r' ad \d', rot) or (re.search(r' co\.', rot) and EXPLICA.search(t[max(0, i - 250):j + 350])))
            por[c].append((v, rot, pg, t[max(0, i - 140):j + 90], t, explica))
n, tot, caps_t = 0, {}, []
for c in C.CAPS:
    vistos, porv = set(), collections.Counter()
    itens = sorted(por[c], key=lambda x: (x[0] or 99, not x[2].startswith('sth'), x[2], x[1]))
    for v, rot, pg, ctx, t, ex in itens:
        if (rot, v) in vistos:
            continue
        vistos.add((rot, v)); porv[v] += 1
        if porv[v] > 6:
            continue
        n += 1
        C.pista(c, 'mod-tomas', f'Santo Tomás, {rot}: Eclo {c},{v or "?"} («…{ctx}…») — https://www.corpusthomisticum.org/{pg}.html')
    for v, q in sorted(porv.items(), key=lambda x: x[0] or 99):
        if q > 6:
            C.pista(c, 'mod-tomas', f'Santo Tomás: mais {q - 6} lugar(es) citam Eclo {c},{v or "?"} (teto de 6).')
    tot[c] = len(vistos)
    if not vistos:
        C.ausente(c, 'mod-tomas', f'Santo Tomás: nenhuma citação «Eccli. {c}» nas páginas do Corpus Thomisticum em cache (não é a obra inteira).')
    bons = [x for x in itens if x[5]]
    bons.sort(key=lambda x: (not x[2].startswith('sth'), ' co.' not in x[1], x[0] or 99))
    sel, ja, pv = [], set(), collections.Counter()
    for x in bons:
        if x[1] not in ja and len(sel) < 12 and pv[x[0]] < 3:
            sel.append(x); ja.add(x[1]); pv[x[0]] += 1
    if sel:
        caps_t.append(c)
        sel.sort(key=lambda x: (x[0] or 99, x[2], x[1]))
        C.gravar(c, 'tomas-passagens-sobre-eclesiastico', f'Santo Tomás de Aquino: passagens que explicam Eclesiástico {c}',
                 {'Autor': 'Santo Tomás de Aquino (c. 1225–1274)', 'Obra': '; '.join(sorted({x[1].split(',')[0] for x in sel}))[:600], 'Passagem': f'Eclo {c}; {len(sel)} trecho(s)', 'Edição': 'Corpus Thomisticum (texto latino)',
                  'Fonte': ' ; '.join(sorted({f'https://www.corpusthomisticum.org/{x[2]}.html' for x in sel})), 'Cobre': 'parágrafos do artigo que citam e explicam o versículo (escolha por máquina)', 'Oriental': 'não', 'Língua': 'la'},
                 '\n\n'.join(f'**[{rot}; Eclo {c},{v or "?"} (numeração da Vulgata)]**\n\n{t[:2600]}' for v, rot, pg, ctx, t, ex in sel),
                 nota='Escolha por máquina (resposta ou corpo com fórmula de explicação): conferir se comenta ou só cita. O artigo inteiro está no endereço.')
C.gravar_extras('mod-tomas')
C.finalizar()
sth = sum(1 for p in TODAS if p.startswith('sth'))
M.registrar('eo-mod-tomas', 'Santo Tomás (Suma e páginas em cache): pistas por versículo e trechos', caps_t, f'{n} pistas; trechos em {len(caps_t)} caps; {len(TODAS)} páginas em cache ({sth} da Suma; não é a obra inteira); contagem {tot}')
print(n, len(TODAS), sth, len(caps_t), tot)
