"""Santo Tomás de Aquino, *Suma teológica*: o que cita Provérbios («Prov. N, v»), como PISTA por capítulo e versículo. Grupo `mod-suma`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/pv-mod-suma.py

Fonte: Corpus Thomisticum (https://www.corpusthomisticum.org/sthNNNN.html; as páginas já em cache de outros livros são reaproveitadas).
Procura «Prov. N[, v]» em toda a Suma (N = capítulo da Vulgata = nosso), peça por peça (objeção, sed contra, corpo, resposta; rótulo «II-II q. 110 a. 3 ad 3»),
e grava uma linha de pista por citação em `_pistas-mod-suma.md` do capítulo: rótulo, versículo, o trecho em volta da citação e o link. Nada é cortado em `base/` (o pedido é «pista por versículo»).
Peças sem versículo («Iob XIV» só) ficam com «v. ?». Também conta as peças «in Iob»: a Suma remete à Expositio… (não há de Provérbios).
"""
import glob, html, os, re, shutil, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_sp = importlib.util.spec_from_file_location("M", os.path.join(os.path.dirname(os.path.abspath(__file__)), "pv-mod-comum.py"))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)

G = 'mod-suma'
URL = 'https://www.corpusthomisticum.org/{}.html'
ORIG = [os.path.join(C.RAIZ, 'cache', x, 'modernos', 'santos') for x in ('2reis', '2macabeus', '1macabeus', 'ester', 'judite')]
PECA = re.compile(r'<P TITLE="([^"]+)"><A NAME="(\d+)"><SPAN CLASS="ref">\[\d+\][^<]*</SPAN></A>(.*?)</P>', re.S)
REF = re.compile(r'(?<![\w])(?:in\s+)?Prov(?:erb)?\.?\s+([IVXL]+|\d+)\b(?:\s*,\s*(\d+))?')


def paginas():
    os.makedirs(os.path.join(C.CACHE, 'modernos', 'santos'), exist_ok=True)
    for o in ORIG:
        for f in glob.glob(os.path.join(o, '*')):
            d = os.path.join(C.CACHE, 'modernos', 'santos', os.path.basename(f))
            if not os.path.exists(d):
                shutil.copy(f, d)
    p = C.baixar('https://www.corpusthomisticum.org/iopera.html', 'modernos/santos/iopera.html', minimo=1000)
    pg = sorted(set(re.findall(r'sth(\d{4})\.html', C.ler(p, 'utf-8'))))
    return [x for x in pg if not x.endswith('000')]


def texto(h):
    h = re.sub(r'<[^>]+>', '', h)
    return re.sub(r'\s+', ' ', html.unescape(h)).strip()


def main():
    por_cap = {c: [] for c in C.CAPS}
    npecas = 0
    for pg in paginas():
        try:
            h = C.ler(C.baixar(URL.format('sth' + pg), f'modernos/santos/sth{pg}.html', minimo=5000), 'utf-8')
        except Exception as e:  # noqa
            print('  falhou sth' + pg, str(e)[:60])
            continue
        for m in PECA.finditer(h):
            t = texto(m.group(3))
            rot = m.group(1).strip()
            for mm in REF.finditer(t):
                s = mm.group(1)
                c = int(s) if s.isdigit() else C.romano(s)
                if 1 <= c <= 31:
                    ctx = t[max(0, mm.start() - 100):mm.end() + 120]
                    por_cap[c].append((rot, mm.group(2) or '?', pg, ctx))
                    npecas += 1
    n = 0
    for cap in C.CAPS:
        vistos = set()
        for rot, v, pg, ctx in sorted(por_cap[cap], key=lambda x: (int(x[1]) if x[1].isdigit() else 999, x[0])):
            if (rot, v) in vistos:
                continue
            vistos.add((rot, v))
            C.pista(cap, G, f'Santo Tomás de Aquino, *Suma teológica* {rot}: cita Provérbios {cap},{v} («…{ctx}…»; Vulgata; conferir o versículo) — {URL.format("sth" + pg)}')
        if vistos:
            n += 1
        else:
            C.ausente(cap, G, f'Suma: nenhuma peça cita «Prov. {cap}» (grupo mod-suma; conferir também a Expositio super Iob ad litteram, grupo lat-b).')
    C.gravar_extras(G)
    C.finalizar()
    M.registrar(G, 'Suma teológica (Tomás): citações de Provérbios como pista', [c for c in C.CAPS if por_cap[c]], f'só pistas por versículo em _pistas-mod-suma.md; {npecas} citações em {n} capítulos')
    print(npecas, 'citações;', n, 'capítulos')


if __name__ == '__main__':
    main()
