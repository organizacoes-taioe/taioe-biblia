"""Tomás de Aquino, *Suma teológica*: o que cita I Crônicas (I Paralip.). Grupo `mod-suma`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1cr-mod-suma.py

Fonte: Corpus Thomisticum (https://www.corpusthomisticum.org/sthNNNN.html; Suma em latim; as páginas já estão no cache de II Reis, I Reis e I Samuel, que o `C.baixar` reaproveita).
Cada peça (objeção, sed contra, corpo, resposta) tem rótulo «II-II q. 95 a. 3 ad 2». Procura «I Paralip. N» / «I Par. N» (capítulo da Vulgata; Vg 6,1-15 = hebr. 5,27-41 convertido; as peças sem número ficam de fora)
em TODA a Suma, e também frases e nomes distintivos (Jabes, Ornã, «scrutatur corda», «tua est magnificentia», Salatiel…), que a Suma cita sem referência:
  - peças com «I Par. N»: cortadas por capítulo em `tomas-suma-pecas-que-citam-1cronicas.md` (latim; texto do Corpus Thomisticum: conferir direitos antes do site);
  - peças só com o nome: pista por capítulo (rótulo + link) em `_pistas-mod-suma.md`.
"""
import glob, html, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1cronicas_comum as C
import _1cronicas_mod_passagens as P

G = 'mod-suma'
URL = 'https://www.corpusthomisticum.org/{}.html'
ORIG = os.path.join(C.RAIZ, 'cache', '1cronicas', 'modernos', 'santos')
PECA = re.compile(r'<P TITLE="([^"]+)"><A NAME="(\d+)"><SPAN CLASS="ref">\[\d+\][^<]*</SPAN></A>(.*?)</P>', re.S)
REF = re.compile(r'(?<![IVXivx])I\s+Par(?:al\w*)?\.?\s+([IVXL]+|ult)\b(?:\s*,\s*(\d+))?')
NOMES = [(4, r'\bIabes\b|\bJabes\b'), (21, r'\bOrnan\b|area Ornan|David .{0,60}numer\w+ .{0,30}populum|numerat\w+ populi .{0,40}David'), (22, r'multum sanguinem|vir sanguinum'), (28, r'scrutatur corda|omnia corda scrutatur|corda scrutatur'),
         (29, r'tua est magnificentia|magnificentia, et potentia|de manu tua accepimus|quae de manu tua|peregrini sumus coram te'), (12, r'intellig\w+ tempora|intellegere tempora|filii Issachar'), (3, r'\bZorobabel\b.{0,60}Salathiel|\bSalathiel\b'),
         (15, r'\bChonenias\b|stola byssina'), (24, r'\bAbia\b.{0,40}(?:vice|Zacharias)|vice Abia'), (25, r'prophetar\w+ in citharis|Asaph, Heman|\bHeman\b'), (17, r'in domo mea et in regno meo|ero ei in patrem')]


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
                c = 29 if mm.group(1) == 'ult' else P.converter(C.romano(mm.group(1)), int(mm.group(2)) if mm.group(2) else None)
                if 1 <= c <= 29 and c not in ref:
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
    print(len(ps), 'peças citam I Crônicas (referência ou nome)')
    por_cap = {c: [] for c in C.CAPS}
    for rot, pg, t, ref, nom in ps:
        for c in ref:
            por_cap[c].append((rot, pg, t))
        for c in nom:
            C.pista(c, G, f'Santo Tomás de Aquino, *Suma teológica* {rot}: nomeia a personagem deste capítulo, sem «I Par.» (atribuição por nome; conferir) — {URL.format("sth" + pg)}')
    n = 0
    for cap in C.CAPS:
        L = sorted(por_cap[cap], key=lambda x: rot_sort(x[0]))
        if not L:
            C.ausente(cap, G, f'Suma: nenhuma peça cita «I Par. {cap}» para 1 Cr {cap} (as pistas por nome, se houver, estão em _pistas-mod-suma.md).')
            continue
        vistos, partes = set(), []
        for rot, pg, t in L:
            if rot in vistos:
                continue
            vistos.add(rot)
            partes.append(f'**[{rot}]**\n\n{t}')
        C.gravar(cap, 'tomas-suma-pecas-que-citam-1cronicas', f'Santo Tomás de Aquino, Suma teológica: peças que citam 1 Cr {cap}',
                 {'Autor': 'Santo Tomás de Aquino (1225–1274)', 'Obra': 'Summa theologiae (todas as partes)',
                  'Passagem': f'1 Cr {cap}: {len(partes)} peça(s) (objeção, «sed contra», corpo ou resposta) que citam «IV Reg. {cap}» (capítulo da Vulgata, convertido à NV)',
                  'Edição': 'texto latino do Corpus Thomisticum (https://www.corpusthomisticum.org/); conferir os direitos da edição antes de levar ao site',
                  'Fonte': URL.format('sth' + L[0][1]) + ' (e as outras páginas dos rótulos)',
                  'Cobre': f'1 Cr {cap}: só as peças que citam o capítulo; a peça inteira (cita também outros capítulos e livros)',
                  'Oriental': 'não', 'Língua': 'la'}, '\n\n'.join(partes),
                 nota='Corte por peça: cada peça traz o capítulo citado («I Par. XXIX»); a numeração da Vulgata difere da NV só em 11,21–12,21 (hebr. 12,1–22); versículo a conferir. A Suma cita I Crônicas também sem referência (p. ex. Elias, Salomão, Nabot): ver as pistas por nome.')
        n += 1
    C.gravar_extras(G)
    C.finalizar()
    print('capítulos com peças:', n)


if __name__ == '__main__':
    main()
