"""Tomás de Aquino, *Suma teológica*: o que cita II Samuel (I Regum). Grupo `mod-suma`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-mod-suma.py

Fonte: Corpus Thomisticum (https://www.corpusthomisticum.org/sthNNNN.html; Suma em latim; cache em cache/2samuel/modernos/santos/, copiado do cache de I Samuel).
Cada peça (objeção, sed contra, corpo, resposta) tem rótulo «II-II q. 95 a. 3 ad 2». Procura «II Reg. N» (capítulo da Vulgata; hebr. 19,1 = Vg 18,33 convertido; as peças com «II Reg. ult.» e sem número ficam de fora)
em TODA a Suma, e também os nomes (Betsabé, Urias, Natã, Oza, Semei, Absalão, Aquitofel, recenseamento…), que a Suma cita sem referência:
  - peças com «II Reg. N»: cortadas por capítulo em `tomas-suma-pecas-que-citam-2samuel.md` (latim; texto do Corpus Thomisticum: conferir direitos antes do site);
  - peças só com o nome: pista por capítulo (rótulo + link) em `_pistas-mod-suma.md`.
"""
import glob, html, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_comum as C
import _2samuel_mod_passagens as P

G = 'mod-suma'
URL = 'https://www.corpusthomisticum.org/{}.html'
ORIG = os.path.expanduser('~/Geremias/Software MEU/taioe/biblia/pesquisa/cache/1samuel/modernos/santos')
PECA = re.compile(r'<P TITLE="([^"]+)"><A NAME="(\d+)"><SPAN CLASS="ref">\[\d+\][^<]*</SPAN></A>(.*?)</P>', re.S)
REF = re.compile(r'(?<![IVXivx])II\s+Reg\.?\s+([IVXL]+)\b(?:\s*,\s*(\d+))?')
NOMES = [(11, r'\bBethsab\w+|\bBersabee\b|\bUri(?:as|ae)\b|David .{0,60}(?:adulter|occidit Uriam)'), (12, r'\bNathan\b(?![a-z])'), (6, r'\bOza\b|\bOzam\b|\bOzae\b|Obededom|Michol .{0,80}(?:David|saltav|despex)'),
         (13, r'\bAmnon\b|\bThamar\b'), (15, r'\bAbsalom\b'), (16, r'\bSemei\b|\bSimei\b'), (17, r'\bAchitophel\b|\bChusai\b'), (9, r'\bMiphiboseth\b|\bMephiboseth\b'),
         (24, r'numer\w+ populum|numeratio populi|numerationem populi|\bAreuna\b|David .{0,60}numer'), (23, r'aqua \w* ?cisterna|aquam .{0,40}Bethlehem|\bBanaias\b'), (3, r'\bAbner\b'), (2, r'\bAsael\b|\bIsboseth\b'),
         (1, r'\bAmalecit\w+ .{0,60}Saul|quomodo ceciderunt fortes'), (7, r'aedificare templum|domum cedrinam|templum .{0,40}David'), (21, r'\bGabaonit\w+'), (14, r'\bThecuit\w+'), (20, r'\bSeba\b|\bAmasa\b'), (5, r'\bHiram\b'), (8, r'\bAdarezer\b|\bHadadezer\b'), (10, r'\bHanon\b|\bHanun\b')]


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
                c = P.converter(C.romano(mm.group(1)), int(mm.group(2)) if mm.group(2) else None)
                if 1 <= c <= 24 and c not in ref:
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
    print(len(ps), 'peças citam II Samuel (referência ou nome)')
    por_cap = {c: [] for c in C.CAPS}
    for rot, pg, t, ref, nom in ps:
        for c in ref:
            por_cap[c].append((rot, pg, t))
        for c in nom:
            C.pista(c, G, f'Santo Tomás de Aquino, *Suma teológica* {rot}: nomeia a personagem deste capítulo, sem «II Reg.» (atribuição por nome; conferir) — {URL.format("sth" + pg)}')
    n = 0
    for cap in C.CAPS:
        L = sorted(por_cap[cap], key=lambda x: rot_sort(x[0]))
        if not L:
            C.ausente(cap, G, f'Suma: nenhuma peça cita «II Reg. {cap}» para 2 Sm {cap} (as pistas por nome, se houver, estão em _pistas-mod-suma.md).')
            continue
        vistos, partes = set(), []
        for rot, pg, t in L:
            if rot in vistos:
                continue
            vistos.add(rot)
            partes.append(f'**[{rot}]**\n\n{t}')
        C.gravar(cap, 'tomas-suma-pecas-que-citam-2samuel', f'Santo Tomás de Aquino, Suma teológica: peças que citam 2 Sm {cap}',
                 {'Autor': 'Santo Tomás de Aquino (1225–1274)', 'Obra': 'Summa theologiae (todas as partes)',
                  'Passagem': f'2 Sm {cap}: {len(partes)} peça(s) (objeção, «sed contra», corpo ou resposta) que citam «II Reg. {cap}» (capítulo da Vulgata, convertido à NV)',
                  'Edição': 'texto latino do Corpus Thomisticum (https://www.corpusthomisticum.org/); conferir os direitos da edição antes de levar ao site',
                  'Fonte': URL.format('sth' + L[0][1]) + ' (e as outras páginas dos rótulos)',
                  'Cobre': f'2 Sm {cap}: só as peças que citam o capítulo; a peça inteira (cita também outros capítulos e livros)',
                  'Oriental': 'não', 'Língua': 'la'}, '\n\n'.join(partes),
                 nota='Corte por peça: cada peça traz o capítulo citado («II Reg. XXIV»); a numeração da Vulgata difere da NV só em 18,33 (= hebr. 19,1); versículo a conferir. A Suma cita II Samuel também sem referência (p. ex. Oza e a arca, o recenseamento, Davi e Urias): ver as pistas por nome.')
        n += 1
    C.gravar_extras(G)
    C.finalizar()
    print('capítulos com peças:', n)


if __name__ == '__main__':
    main()
