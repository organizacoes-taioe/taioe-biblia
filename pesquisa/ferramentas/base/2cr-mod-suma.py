"""Tomás de Aquino, *Suma teológica*: o que cita II Crônicas (II Paralip.). Grupo `mod-suma`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2cr-mod-suma.py

Fonte: Corpus Thomisticum (https://www.corpusthomisticum.org/sthNNNN.html; Suma em latim; as páginas já estão no cache de II Reis, I Reis e I Samuel, que o `C.baixar` reaproveita).
Cada peça (objeção, sed contra, corpo, resposta) tem rótulo «II-II q. 95 a. 3 ad 2». Procura «II Paralip. N» / «II Par. N» (capítulo da Vulgata; Vg 6,1-15 = hebr. 5,27-41 convertido; as peças sem número ficam de fora)
em TODA a Suma, e também frases e nomes distintivos (Zacarias apedrejado, Ozias e o incenso, Manassés, Senaqueribe, Ciro…), que a Suma cita sem referência:
  - peças com «II Par. N»: cortadas por capítulo em `tomas-suma-pecas-que-citam-2cronicas.md` (latim; texto do Corpus Thomisticum: conferir direitos antes do site);
  - peças só com o nome: pista por capítulo (rótulo + link) em `_pistas-mod-suma.md`.
"""
import glob, html, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2cronicas_comum as C
import _2cronicas_mod_passagens as P

G = 'mod-suma'
URL = 'https://www.corpusthomisticum.org/{}.html'
ORIG = os.path.join(C.RAIZ, 'cache', '2cronicas', 'modernos', 'santos')
PECA = re.compile(r'<P TITLE="([^"]+)"><A NAME="(\d+)"><SPAN CLASS="ref">\[\d+\][^<]*</SPAN></A>(.*?)</P>', re.S)
REF = re.compile(r'(?<![IVXivx])(?:II|2)\s+Par(?:al\w*)?\.?\s+([IVXL]+|ult)\b(?:\s*,\s*(\d+))?')
NOMES = [(24, r'Zachari\w+ .{0,80}(?:lapid\w+|occis\w+|interfect\w+)|(?:lapid\w+|occis\w+) .{0,40}Zachari\w+|inter templum et altare'), (26, r'\bOzias\b.{0,100}(?:incens\w+|thymiam\w+|lepr\w+|sacerdot\w+)|\bOzias\b.{0,40}\blepr'),
         (33, r'\bManasse[sn]?\b.{0,100}(?:poenitent\w+|paenitent\w+|vinct\w+|captiv\w+|filium suum)|oratio Manasse'), (32, r'Sennacherib|\bEzechias\b.{0,100}(?:aegrot\w+|infirm\w+|ostendit)'), (36, r'\bCyrus\b|Nabuchodonosor .{0,60}templ\w+'),
         (7, r'si humiliatus|dedicatio\w* templi|ignis .{0,30}de caelo .{0,60}Salomon'), (6, r'oratio Salomonis|Salomon .{0,60}orav\w+|caelum et caeli caelorum'), (9, r'regina Austri|regina Saba|regina Sabae'),
         (16, r'\bAsa\b.{0,100}(?:medic\w+|infirmitat\w+)|in infirmitate sua non quaesivit'), (18, r'Michaeas|Micheas|spiritus mendax'), (20, r'\bIosaphat\b.{0,100}(?:bell\w+|cantor\w+|oravit)'), (19, r'impio praebes auxilium|his qui oderunt Dominum'),
         (25, r'Amasias .{0,60}centum talent\w+|centum talenta'), (21, r'Ioram .{0,80}(?:fratres|viscera)'), (30, r'Ezechias .{0,60}phase|phase .{0,60}Ezechia'), (35, r'Iosias .{0,60}(?:phase|Nechao|occis\w+)'), (34, r'Iosias .{0,60}(?:liber\w* legis|scidit)|inventus est liber legis')]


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
                c = 36 if mm.group(1) == 'ult' else P.converter(C.romano(mm.group(1)), int(mm.group(2)) if mm.group(2) else None)
                if 1 <= c <= 36 and c not in ref:
                    ref.append(c)
            for c, rx in NOMES:
                if re.search(rx, t) and c not in nom and c not in ref:
                    nom.append(c)
            if ref or nom:
                out.append((m.group(1).strip(), pg, t, ref, nom))
    return out


def rot_sort(r):
    m = re.match(r'(\S+) q\. (\d+)(?: a\. (\d+))?', r)
    return ({'I': 1, 'I-II': 2, 'II-II': 3, 'III': 4}.get(m.group(1), 9), int(m.group(2)), int(m.group(3) or 0)) if m else (9, 0, 0)


def main():
    ps = pecas()
    print(len(ps), 'peças citam II Crônicas (referência ou nome)')
    por_cap = {c: [] for c in C.CAPS}
    for rot, pg, t, ref, nom in ps:
        for c in ref:
            por_cap[c].append((rot, pg, t))
        for c in nom:
            C.pista(c, G, f'Santo Tomás de Aquino, *Suma teológica* {rot}: nomeia a personagem deste capítulo, sem «II Par.» (atribuição por nome; conferir) — {URL.format("sth" + pg)}')
    n = 0
    for cap in C.CAPS:
        L = sorted(por_cap[cap], key=lambda x: rot_sort(x[0]))
        if not L:
            C.ausente(cap, G, f'Suma: nenhuma peça cita «II Par. {cap}» para 2 Cr {cap} (as pistas por nome, se houver, estão em _pistas-mod-suma.md).')
            continue
        vistos, partes = set(), []
        for rot, pg, t in L:
            if rot in vistos:
                continue
            vistos.add(rot)
            partes.append(f'**[{rot}]**\n\n{t}')
        C.gravar(cap, 'tomas-suma-pecas-que-citam-2cronicas', f'Santo Tomás de Aquino, Suma teológica: peças que citam 2 Cr {cap}',
                 {'Autor': 'Santo Tomás de Aquino (1225–1274)', 'Obra': 'Summa theologiae (todas as partes)',
                  'Passagem': f'2 Cr {cap}: {len(partes)} peça(s) (objeção, «sed contra», corpo ou resposta) que citam «II Par. {cap}» (capítulo da Vulgata, convertido à NV)',
                  'Edição': 'texto latino do Corpus Thomisticum (https://www.corpusthomisticum.org/); conferir os direitos da edição antes de levar ao site',
                  'Fonte': URL.format('sth' + L[0][1]) + ' (e as outras páginas dos rótulos)',
                  'Cobre': f'2 Cr {cap}: só as peças que citam o capítulo; a peça inteira (cita também outros capítulos e livros)',
                  'Oriental': 'não', 'Língua': 'la'}, '\n\n'.join(partes),
                 nota='Corte por peça: cada peça traz o capítulo citado («II Par. XXIX»); a numeração da Vulgata difere da NV só em 1,18/2,1 e 13,23/14,1; versículo a conferir. A Suma cita II Crônicas também sem referência (p. ex. Zacarias, Ozias, Manassés): ver as pistas por nome.')
        n += 1
    C.gravar_extras(G)
    C.finalizar()
    print('capítulos com peças:', n)


if __name__ == '__main__':
    main()
