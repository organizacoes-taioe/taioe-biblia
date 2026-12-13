"""Tomás de Aquino, *Suma teológica*: o que cita I Reis (I Regum). Grupo `mod-suma`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1rs-mod-suma.py

Fonte: Corpus Thomisticum (https://www.corpusthomisticum.org/sthNNNN.html; Suma em latim; cache em cache/1reis/modernos/santos/, copiado do cache de I Samuel).
Cada peça (objeção, sed contra, corpo, resposta) tem rótulo «II-II q. 95 a. 3 ad 2». Procura «III Reg. N» (capítulo da Vulgata; Vg 4,21-34 = hebr. 5,1-14 convertido; as peças com «IV Reg. ult.» e sem número ficam de fora)
em TODA a Suma, e também os nomes (Nabot, Sarepta, Carmelo, Horeb, Salomão, a rainha de Sabá…), que a Suma cita sem referência:
  - peças com «III Reg. N»: cortadas por capítulo em `tomas-suma-pecas-que-citam-1reis.md` (latim; texto do Corpus Thomisticum: conferir direitos antes do site);
  - peças só com o nome: pista por capítulo (rótulo + link) em `_pistas-mod-suma.md`.
"""
import glob, html, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C
import _1reis_mod_passagens as P

G = 'mod-suma'
URL = 'https://www.corpusthomisticum.org/{}.html'
ORIG = os.path.expanduser('~/Geremias/Software MEU/taioe/biblia/pesquisa/cache/1samuel/modernos/santos')
PECA = re.compile(r'<P TITLE="([^"]+)"><A NAME="(\d+)"><SPAN CLASS="ref">\[\d+\][^<]*</SPAN></A>(.*?)</P>', re.S)
REF = re.compile(r'(?<![IVXivx])III\s+Reg\.?\s+([IVXL]+)\b(?:\s*,\s*(\d+))?')
NOMES = [(21, r'\bNaboth\b'), (17, r'\bSarepta\b|\bSareptan\w*|viduam? .{0,40}Elia|Elia\w* .{0,60}(?:corv|vidu)'), (18, r'Elias .{0,80}(?:Baal|ignem|ignis|Carmel)|\bCarmel\w*|prophetas Baal'),
         (19, r'\bHoreb\b|Elias .{0,80}(?:quadraginta|montem Dei)'), (3, r'iudicium Salomonis|duae mulieres|duabus mulieribus|Salomon .{0,60}(?:petiit|petivit|sapientiam|somn)'),
         (10, r'regina Saba|regina Austri|regina Meridiei|regina Sabae'), (11, r'Salomon .{0,80}(?:mulieres|uxor\w*|idol\w*|peccav\w*|poenitu\w+)|(?:uxor\w*|mulieres) .{0,60}Salomon|\bIeroboam\b.{0,60}\bAhias\b'),
         (8, r'dedicatio templi|dedicatione templi|Salomon .{0,60}orat\w*|oratio Salomonis|non te capiunt'), (6, r'templum .{0,40}Salomon|Salomon .{0,60}templ\w+ .{0,30}aedific'), (12, r'\bRoboam\b|vitulos aureos|\bIeroboam\b'),
         (13, r'vir Dei .{0,40}Iuda|propheta .{0,40}(?:leo|leonem)|prophet\w+ .{0,40}Bethel'), (22, r'\bMicha?e?as\b|spiritus mendax|spiritus mendacii'), (14, r'\bAhias\b'), (16, r'\bAchab\b'),
         (1, r'\bAbisag\b|\bAdonias\b'), (2, r'\bSemei\b|\bIoab\b.{0,40}altar'), (5, r'\bHiram\b'), (4, r'Salomon .{0,60}(?:parabol|sapientia)'), (15, r'\bAsa\b')]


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
                if 1 <= c <= 22 and c not in ref:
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
    print(len(ps), 'peças citam I Reis (referência ou nome)')
    por_cap = {c: [] for c in C.CAPS}
    for rot, pg, t, ref, nom in ps:
        for c in ref:
            por_cap[c].append((rot, pg, t))
        for c in nom:
            C.pista(c, G, f'Santo Tomás de Aquino, *Suma teológica* {rot}: nomeia a personagem deste capítulo, sem «III Reg.» (atribuição por nome; conferir) — {URL.format("sth" + pg)}')
    n = 0
    for cap in C.CAPS:
        L = sorted(por_cap[cap], key=lambda x: rot_sort(x[0]))
        if not L:
            C.ausente(cap, G, f'Suma: nenhuma peça cita «III Reg. {cap}» para 1 Rs {cap} (as pistas por nome, se houver, estão em _pistas-mod-suma.md).')
            continue
        vistos, partes = set(), []
        for rot, pg, t in L:
            if rot in vistos:
                continue
            vistos.add(rot)
            partes.append(f'**[{rot}]**\n\n{t}')
        C.gravar(cap, 'tomas-suma-pecas-que-citam-1reis', f'Santo Tomás de Aquino, Suma teológica: peças que citam 1 Rs {cap}',
                 {'Autor': 'Santo Tomás de Aquino (1225–1274)', 'Obra': 'Summa theologiae (todas as partes)',
                  'Passagem': f'1 Rs {cap}: {len(partes)} peça(s) (objeção, «sed contra», corpo ou resposta) que citam «III Reg. {cap}» (capítulo da Vulgata, convertido à NV)',
                  'Edição': 'texto latino do Corpus Thomisticum (https://www.corpusthomisticum.org/); conferir os direitos da edição antes de levar ao site',
                  'Fonte': URL.format('sth' + L[0][1]) + ' (e as outras páginas dos rótulos)',
                  'Cobre': f'1 Rs {cap}: só as peças que citam o capítulo; a peça inteira (cita também outros capítulos e livros)',
                  'Oriental': 'não', 'Língua': 'la'}, '\n\n'.join(partes),
                 nota='Corte por peça: cada peça traz o capítulo citado («III Reg. XVII»); a numeração da Vulgata difere da NV só em 4,21-34 (= hebr. 5,1-14); versículo a conferir. A Suma cita I Reis também sem referência (p. ex. Elias, Salomão, Nabot): ver as pistas por nome.')
        n += 1
    C.gravar_extras(G)
    C.finalizar()
    print('capítulos com peças:', n)


if __name__ == '__main__':
    main()
