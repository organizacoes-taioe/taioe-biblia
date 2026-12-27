"""Santo Tomás: pista por versículo (Suma e outras páginas em cache) e os dois comentários ao Cântico que o Corpus Thomisticum traz entre os textos
atribuídos e que NÃO são dele: «Sonet vox tua» (xc2, Egídio Romano) e «Salomon inspiratus» (xcc, Haimo de Auxerre), cortados pelos capítulos.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ct-mod-tomas.py
"""
import collections, glob, html, importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _cantico_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'ct-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
PECA = re.compile(r'<P TITLE="([^"]+)">(.*?)</P>', re.S | re.I)


def pecas(f):
    b = open(f, 'rb').read()
    h = b.decode('utf-8' if b'charset=utf-8' in b[:2000].lower() else 'latin-1', 'replace')
    for m in PECA.finditer(h):
        yield m.group(1).strip(), re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', m.group(2)))).strip()


# ---------- os dois comentários
for pg, arq, autor, tit, nota in (
        ('xc2', 'egidio-romano-sonet-vox', 'Egídio Romano (atribuição do Corpus Thomisticum); pseudo-Tomás', 'In Canticum canticorum («Sonet vox tua»)',
         'NÃO é de Santo Tomás: impresso entre as obras dele; o Corpus Thomisticum atribui a Egídio Romano (atribuição a conferir).'),
        ('xcc', 'haimo-salomon-inspiratus', 'Haimo de Auxerre (atribuição do Corpus Thomisticum); pseudo-Tomás', 'In Canticum canticorum («Salomon inspiratus»)',
         'NÃO é de Santo Tomás: impresso entre as obras dele; o Corpus Thomisticum atribui a Haimo de Auxerre (atribuição a conferir; o grupo lat tinha Haimo, PL 117, na lista a buscar).')):
    caps = collections.defaultdict(list)
    for rot, t in pecas(os.path.join(C.CACHE, 'modernos', 'tomas', pg + '.html')):
        m = re.search(r'cap\. (\d)', rot)
        caps[int(m.group(1)) if m else 1].append(t)
    txt = {c: '\n\n'.join(v) for c, v in caps.items()}
    for de, marca in ((5, r'Quo abiit dilectus'), (6, r'Revertere,? revertere')):
        ms = [x for x in re.finditer(marca, txt[de]) if x.start() > len(txt[de]) * .5]  # só o lema, no fim do capítulo
        if ms:
            i = ms[0].start()
            txt[de + 1] = txt[de][i:] + '\n\n' + txt[de + 1]; txt[de] = txt[de][:i]
        else:
            print(pg, 'sem corte do fim do cap. Vg', de)
    for c, t in sorted(txt.items()):
        C.gravar(c, arq, f'{autor.split(" (")[0]} (pseudo-Tomás): {tit}, Ct {c}', {'Autor': autor, 'Obra': tit, 'Passagem': f'Ct {c}', 'Edição': 'Corpus Thomisticum (texto digital)',
                 'Fonte': f'https://www.corpusthomisticum.org/{pg}.html', 'Cobre': f'o comentário do capítulo (nosso Ct {c})' + ('; inclui o proêmio' if c == 1 else ''), 'Oriental': 'não', 'Língua': 'la'}, t, nota=nota)
    M.registrar(f'ct-mod-tomas:{arq}', f'{autor}: {tit}', sorted(txt), 'capítulo inteiro; atribuição do site, a conferir')
    print(pg, {c: len(t) for c, t in sorted(txt.items())})

# ---------- pistas
TODAS = {}
for f in sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '**', '*.htm*'), recursive=True)):
    m = re.match(r'(?:ct_)?((?:sth|scg|qd|snp|cth|cps|cio|c[a-z]{1,3})\d{2,4})\.html?$', os.path.basename(f))
    if m:
        TODAS.setdefault(m.group(1), f)
por = collections.defaultdict(list)
for pg, f in sorted(TODAS.items()):
    if b'Cant' not in open(f, 'rb').read():
        continue
    for rot, t in pecas(f):
        if 'Cant' in t:
            for c, v, i, j, cit in M.citacoes(t):
                por[c].append((v, rot, pg, t[max(0, i - 140):j + 90]))
n = 0
for c in C.CAPS:
    vistos = set()
    for v, rot, pg, ctx in sorted(por[c], key=lambda x: (not x[2].startswith('sth'), x[0] or 99, x[1])):
        if (rot, v) in vistos:
            continue
        vistos.add((rot, v)); n += 1
        C.pista(c, 'mod-tomas', f'Santo Tomás, {rot}: Ct {c},{v or "?"} («…{ctx}…») — https://www.corpusthomisticum.org/{pg}.html')
    if not vistos:
        C.ausente(c, 'mod-tomas', f'Santo Tomás: nenhuma citação «Cant. {c}» nas páginas varridas.')
C.gravar_extras('mod-tomas')
sth = sum(1 for p in TODAS if p.startswith('sth'))
M.registrar('ct-mod-tomas:pistas', 'Santo Tomás (Suma e páginas em cache): pistas por versículo', [c for c in C.CAPS if por[c]], f'{n} pistas; {len(TODAS)} páginas em cache, {sth} da Suma (não é a obra inteira dele)', arquivos=0)
print(n, len(TODAS), sth, {c: len(por[c]) for c in C.CAPS})
