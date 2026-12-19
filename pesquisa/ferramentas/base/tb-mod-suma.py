"""Tomás de Aquino, *Suma teológica*: o que cita Tobias («Tob.»). Grupo `mod-suma`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/tb-mod-suma.py

Fonte: Corpus Thomisticum (https://www.corpusthomisticum.org/sthNNNN.html; Suma em latim; as páginas já em cache de II Reis etc. são reaproveitadas pelo `C.baixar`).
Cada peça (objeção, sed contra, corpo, resposta) tem rótulo «II-II q. 95 a. 3 ad 2». Procura «Tob. N» (capítulo da Vulgata de Jerônimo)
em TODA a Suma, e também frases e nomes distintivos (Asmodeu, Rafael, o preceito «quod tibi non vis fieri»), que a Suma cita sem referência:
  - peças com «Tob. N»: cortadas por capítulo em `tomas-suma-pecas-que-citam-tobias.md` (latim; texto do Corpus Thomisticum: conferir direitos antes do site);
  - peças só com o nome: pista por capítulo (rótulo + link) em `_pistas-mod-suma.md` (APROXIMADO).
"""
import glob, html, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_comum as C
import _tobias_mod_passagens as P

G = 'mod-suma'
APOCS = []
URL = 'https://www.corpusthomisticum.org/{}.html'
ORIG = os.path.join(C.RAIZ, 'cache', '2reis', 'modernos', 'santos')
PECA = re.compile(r'<P TITLE="([^"]+)"><A NAME="(\d+)"><SPAN CLASS="ref">\[\d+\][^<]*</SPAN></A>(.*?)</P>', re.S)
REF = re.compile(r'(?<![IVXivx])(?:Tob\.?|Tobiae|Thob\.?)\s*,?\s*(?:cap\.\s*)?([IVXL]+|\d+)\b(?:\s*,\s*(\d+))?')
APOC = re.compile(r'(?!x)x')
NOMES = [(1, r'\bTobias\b .{0,100}(?:captiv\w+|mortuos sepel\w+|sepeli\w+)'), (2, r'\bTobias\b .{0,100}(?:caecit\w+|caecat\w+|hirundin\w+)|hirundin\w+'), (3, r'Asmodae\w+|Sarr?a\b .{0,60}septem'),
         (4, r'quod tibi non vis fieri|eleemosyna .{0,40}Tobi\w+|Tobi\w+ .{0,60}eleemosyn\w+'), (5, r'Raphael .{0,60}(?:comes|ductor)'), (6, r'pisc\w+ .{0,60}Tobi\w+|Tobi\w+ .{0,60}pisc\w+'), (8, r'Tobias .{0,80}(?:tres noctes|luxuri\w+ causa|Sarr?a\b)|tertia nocte'),
         (12, r'Raphael .{0,60}(?:angelus|archangelus)|Raphael\b|sacramentum regis'), (11, r'canis .{0,40}Tobi\w+')]


def paginas():
    os.makedirs(os.path.join(C.CACHE, 'modernos', 'santos'), exist_ok=True)
    for f in glob.glob(os.path.join(ORIG, '*')):
        d = os.path.join(C.CACHE, 'modernos', 'santos', os.path.basename(f))
        if not os.path.exists(d):
            shutil.copy(f, d)
    p = C.baixar('https://www.corpusthomisticum.org/iopera.html', 'modernos/santos/iopera.html', minimo=1000)
    pg = sorted(set(re.findall(r'sth(\d{4})\.html', C.ler(p, 'utf-8'))))
    return [x for x in pg if not x.endswith('000')]


def texto(h):
    h = re.sub(r'<[^>]+>', '', h)
    return re.sub(r'\s+', ' ', html.unescape(h)).strip()


def pecas():
    out = []
    for pg in paginas():
        try:
            p = C.baixar(URL.format('sth' + pg), f'modernos/santos/sth{pg}.html', minimo=5000)
        except Exception as e:  # noqa
            print('  falhou sth' + pg, e)
            continue
        h = C.ler(p, 'utf-8')
        for m in PECA.finditer(h):
            t = texto(m.group(3))
            ref, nom = [], []
            for mm in REF.finditer(t):
                c0 = int(mm.group(1)) if mm.group(1).isdigit() else C.romano(mm.group(1)); c = P.converter(c0, int(mm.group(2)) if mm.group(2) else None) if 1 <= c0 <= 14 else 0
                if 1 <= c <= 14 and c not in ref:
                    ref.append(c)
            for c, rx in NOMES:
                if re.search(rx, t) and c not in nom and c not in ref:
                    nom.append(c)
            apoc = bool(APOC.search(t))
            if apoc:
                APOCS.append(m.group(1).strip())
            if ref or nom:
                out.append((m.group(1).strip(), pg, t, ref, nom))
    return out


def rot_sort(r):
    m = re.match(r'(\S+) q\. (\d+)(?: a\. (\d+))?', r)
    return ({'I': 1, 'I-II': 2, 'II-II': 3, 'III': 4}.get(m.group(1), 9), int(m.group(2)), int(m.group(3) or 0)) if m else (9, 0, 0)


def main():
    ps = pecas()
    print(len(ps), 'peças citam Tobias (referência ou nome)')
    por_cap = {c: [] for c in C.CAPS}
    for rot, pg, t, ref, nom in ps:
        for c in ref:
            por_cap[c].append((rot, pg, t))
        for c in nom:
            C.pista(c, G, f'Santo Tomás de Aquino, *Suma teológica* {rot}: nomeia a personagem deste capítulo, sem «Tob.» (atribuição por nome; conferir) — {URL.format("sth" + pg)}')
    n = 0
    for cap in C.CAPS:
        L = sorted(por_cap[cap], key=lambda x: rot_sort(x[0]))
        if not L:
            C.ausente(cap, G, f'Suma: nenhuma peça cita «Tob. {cap}» para Tb {cap} (as pistas por nome, se houver, estão em _pistas-mod-suma.md).')
            continue
        vistos, partes = set(), []
        for rot, pg, t in L:
            if rot in vistos:
                continue
            vistos.add(rot)
            partes.append(f'**[{rot}]**\n\n{t}')
        C.gravar(cap, 'tomas-suma-pecas-que-citam-tobias', f'Santo Tomás de Aquino, Suma teológica: peças que citam Tb {cap}',
                 {'Autor': 'Santo Tomás de Aquino (1225–1274)', 'Obra': 'Summa theologiae (todas as partes)',
                  'Passagem': f'Tb {cap}: {len(partes)} peça(s) (objeção, «sed contra», corpo ou resposta) que citam «Tob. {cap}» (capítulo da Vulgata, convertido à NV)',
                  'Edição': 'texto latino do Corpus Thomisticum (https://www.corpusthomisticum.org/); conferir os direitos da edição antes de levar ao site',
                  'Fonte': URL.format('sth' + L[0][1]) + ' (e as outras páginas dos rótulos)',
                  'Cobre': f'Tb {cap}: só as peças que citam o capítulo; a peça inteira (cita também outros capítulos e livros)',
                  'Oriental': 'não', 'Língua': 'la'}, '\n\n'.join(partes),
                 nota='Corte por peça: cada peça traz o capítulo citado («Tob. IV»); numeração da Vulgata convertida à NV quando há versículo. A Suma cita Tobias também sem referência (p. ex. o preceito de Tb 4,16, Rafael): ver as pistas por nome.')
        n += 1
    if APOCS:
        C.pista(8, G, 'Santo Tomás de Aquino, *Suma teológica* cita «III Esdr.» (o apócrifo, Esdras A; NÃO é Ne; paralelo de Ne 7,72–8,13 em 1 Esdr 9,37-55) em: ' + '; '.join(dict.fromkeys(APOCS)))
    C.gravar_extras(G)
    C.finalizar()
    P.registrar(G, 'Suma teológica (Tomás)', [c for c in C.CAPS if por_cap[c]], f'{n} arquivos; {len(ps)} peças; pistas por nome em _pistas-mod-suma.md (APROXIMADO)')
    print('capítulos com peças:', n)


if __name__ == '__main__':
    main()
