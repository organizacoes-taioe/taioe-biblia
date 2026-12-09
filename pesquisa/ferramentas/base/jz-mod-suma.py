"""Tomás de Aquino, *Suma teológica*: o que cita Juízes. Grupo `modernos-suma`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-mod-suma.py

Fonte: Corpus Thomisticum (https://www.corpusthomisticum.org/sthNNNN.html; páginas da Suma em latim, cache em cache/juizes/modernos/santos/, que é o mesmo
do Levítico). Cada peça (objeção, sed contra, corpo, resposta) tem rótulo «II-II q. 88 a. 2 ad 1». Procura «Judic. N» / «Iudic. N» (capítulo da Vulgata =
NV) em TODA a Suma, e também os nomes (Jephte, Samson, Gedeon, Debora, Jahel, Abimelech, Aod, Michas), que a Suma cita muitas vezes sem referência.
  - peças com «Judic. N»: cortadas por capítulo em `tomas-suma-peças-que-citam-juizes.md` (latim; texto do Corpus Thomisticum: conferir direitos antes do site);
  - peças só com o nome: pista por capítulo (rótulo + link), em `_pistas-modernos-suma.md`. Nome sem versículo: Sansão vai em Jz 16 (a morte, II-II q. 64 a. 5),
    Jefté em Jz 11 (o voto, II-II q. 88 a. 2), Gedeão em Jz 6, Débora em Jz 4: conferir.
"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as C

G = 'modernos-suma'
URL = 'https://www.corpusthomisticum.org/{}.html'
PECA = re.compile(r'<P TITLE="([^"]+)"><A NAME="(\d+)"><SPAN CLASS="ref">\[\d+\][^<]*</SPAN></A>(.*?)</P>', re.S)
REF = re.compile(r'\b[IJ]udic\.?\s+([IVXL]+)\b(?:\s*,\s*(\d+))?')
NOMES = [(11, r'\bIephth?\w*|\bJephth?\w*|\bIepht\w*'), (16, r'\bSams[oó]n\w*'), (6, r'\bGedeon\w*|\bGideon\w*'), (4, r'\bDebor\w+|\bIahel|\bJahel|\bSisar\w+|\bBarac\b'),
         (9, r'\bAbimelech\b[^.]{0,80}(Sichem|frat|Gedeon)|\bIoatham|\bJoatham'), (3, r'\bAod\b|\bEglon'), (17, r'\bMich(as|a)\b[^.]{0,60}(idol|Levit|sacerdot)')]


def paginas():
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
                c = C.romano(mm.group(1))
                if 1 <= c <= 21 and c not in ref:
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
    print(len(ps), 'peças citam Juízes (referência ou nome)')
    por_cap = {c: [] for c in C.CAPS}
    for rot, pg, t, ref, nom in ps:
        for c in ref:
            por_cap[c].append((rot, pg, t))
        for c in nom:
            C.pista(c, G, f'Santo Tomás de Aquino, *Suma teológica* {rot}: nomeia a personagem deste capítulo, sem «Judic.» (atribuição por nome; conferir) — {URL.format("sth" + pg)}')
    n = 0
    for cap in C.CAPS:
        L = sorted(por_cap[cap], key=lambda x: rot_sort(x[0]))
        if not L:
            C.ausente(cap, G, f'Suma: nenhuma peça cita «Judic.» para Jz {cap} (as pistas por nome, se houver, estão em _pistas-modernos-suma.md).')
            continue
        vistos, partes = set(), []
        for rot, pg, t in L:
            if rot in vistos:
                continue
            vistos.add(rot)
            partes.append(f'**[{rot}]**\n\n{t}')
        C.gravar(cap, 'tomas-suma-pecas-que-citam-juizes', f'Santo Tomás de Aquino, Suma teológica: peças que citam Jz {cap}',
                 {'Autor': 'Santo Tomás de Aquino (1225–1274)', 'Obra': 'Summa theologiae (todas as partes)',
                  'Passagem': f'Jz {cap}: {len(partes)} peça(s) (objeção, «sed contra», corpo ou resposta) que citam «Judic.» no capítulo da Vulgata',
                  'Edição': 'texto latino do Corpus Thomisticum (https://www.corpusthomisticum.org/); conferir os direitos da edição antes de levar ao site',
                  'Fonte': URL.format('sth' + L[0][1]) + ' (e as outras páginas dos rótulos)',
                  'Cobre': f'Jz {cap}: só as peças que citam o capítulo; a peça inteira (cita também outros capítulos e livros)',
                  'Oriental': 'não', 'Língua': 'la'}, '\n\n'.join(partes),
                 nota='Corte por peça: cada peça traz o capítulo citado («Judic. XI»); a numeração da Vulgata de Juízes coincide com a da NV; versículo a conferir.')
        n += 1
    C.gravar_extras(G)
    C.finalizar()
    print('capítulos com peças:', n)


if __name__ == '__main__':
    main()
