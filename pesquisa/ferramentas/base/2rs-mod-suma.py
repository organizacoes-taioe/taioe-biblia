"""Tomás de Aquino, *Suma teológica*: o que cita II Reis (IV Regum). Grupo `mod-suma`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2rs-mod-suma.py

Fonte: Corpus Thomisticum (https://www.corpusthomisticum.org/sthNNNN.html; Suma em latim; as páginas já estão no cache de I Reis e I Samuel, que o `C.baixar` reaproveita).
Cada peça (objeção, sed contra, corpo, resposta) tem rótulo «II-II q. 95 a. 3 ad 2». Procura «IV Reg. N» (capítulo da Vulgata; Vg 11,21 = hebr. 12,1 convertido; as peças com «IV Reg. ult.» e sem número ficam de fora)
em TODA a Suma, e também os nomes (Naamã, Giezi, Eliseu, Ezequias, Josias…), que a Suma cita sem referência:
  - peças com «IV Reg. N»: cortadas por capítulo em `tomas-suma-pecas-que-citam-2reis.md` (latim; texto do Corpus Thomisticum: conferir direitos antes do site);
  - peças só com o nome: pista por capítulo (rótulo + link) em `_pistas-mod-suma.md`.
"""
import glob, html, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_comum as C
import _2reis_mod_passagens as P

G = 'mod-suma'
URL = 'https://www.corpusthomisticum.org/{}.html'
ORIG = os.path.join(C.RAIZ, 'cache', '1reis', 'modernos', 'santos')
PECA = re.compile(r'<P TITLE="([^"]+)"><A NAME="(\d+)"><SPAN CLASS="ref">\[\d+\][^<]*</SPAN></A>(.*?)</P>', re.S)
REF = re.compile(r'(?<![IVXivx])IV\s+Reg\.?\s+([IVXL]+)\b(?:\s*,\s*(\d+))?')
NOMES = [(5, r'\bNaaman\b|\bGiezi\b'), (1, r'\bAccaron\b|\bOchozias\b|quinquagenari\w+'), (2, r'Elias .{0,80}(?:raptus|currus|curru igneo|in coelum assumptus)|duplex spiritus|duplicem spiritum|ascende calve|duo ursi'),
         (4, r'\bSunamit\w+|Eliseus .{0,60}(?:suscitav\w+|mortuum)|Elisaeus .{0,60}(?:suscitav\w+|mortuum)|vidua .{0,40}(?:Elis\w+) .{0,40}oleum'), (6, r'ferrum natavit|ferrum .{0,20}securis|securis .{0,30}ferrum'),
         (9, r'\bIehu\b|Iezabel .{0,60}(?:canes|fenestr\w+)'), (10, r'\bIonadab\b|\bRechab\b'), (11, r'\bAthalia\b|\bIoiada\b'), (13, r'ossa Elis\w+|Elis\w+ .{0,60}ossa'),
         (15, r'Ozias .{0,60}lepr\w+|lepr\w+ .{0,40}\bOzias\b|Azarias .{0,40}lepr\w+'), (16, r'\bAchaz\b'), (17, r'\bSalmanasar\b|\bSamaritan\w+ .{0,60}(?:leon\w+|Cutha)|captivit\w+ .{0,40}decem tribuum'),
         (18, r'\bEzechias\b.{0,80}(?:serpent\w+|Sennacherib)|serpent\w+ aene\w+|\bSennacherib\b'), (19, r'angelus .{0,60}(?:Assyri\w+|castra)|centum octoginta quinque'),
         (20, r'Ezechias .{0,80}(?:aegrot\w+|infirm\w+|quindecim|umbr\w+|sol\b)|(?:sol|umbra) .{0,60}retrocess\w+|retrocess\w+ .{0,40}\bsol\b|Ezechias .{0,80}\bBabylon'),
         (21, r'\bManasses\b.{0,60}(?:rex|poenitentiam|idol\w+)|rex Manasses|\bManasses\b.{0,30}poenitent\w+'), (22, r'\bIosias\b|\bHelcias\b|librum legis|libr\w+ legis'), (23, r'\bIosias\b.{0,100}(?:Pascha|excelsa|ossa)'),
         (24, r'\bIechonias\b|\bIoachin\b|Nabuchodonosor .{0,60}(?:Hierusalem|Iuda)'), (25, r'\bSedecias\b.{0,60}(?:oculos|caecat\w+|excaecat\w+)|\bGodolias\b|\bNabuzardan\b|\bEvilmerodach\b')]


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
                if 1 <= c <= 25 and c not in ref:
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
    print(len(ps), 'peças citam II Reis (referência ou nome)')
    por_cap = {c: [] for c in C.CAPS}
    for rot, pg, t, ref, nom in ps:
        for c in ref:
            por_cap[c].append((rot, pg, t))
        for c in nom:
            C.pista(c, G, f'Santo Tomás de Aquino, *Suma teológica* {rot}: nomeia a personagem deste capítulo, sem «IV Reg.» (atribuição por nome; conferir) — {URL.format("sth" + pg)}')
    n = 0
    for cap in C.CAPS:
        L = sorted(por_cap[cap], key=lambda x: rot_sort(x[0]))
        if not L:
            C.ausente(cap, G, f'Suma: nenhuma peça cita «IV Reg. {cap}» para 2 Rs {cap} (as pistas por nome, se houver, estão em _pistas-mod-suma.md).')
            continue
        vistos, partes = set(), []
        for rot, pg, t in L:
            if rot in vistos:
                continue
            vistos.add(rot)
            partes.append(f'**[{rot}]**\n\n{t}')
        C.gravar(cap, 'tomas-suma-pecas-que-citam-2reis', f'Santo Tomás de Aquino, Suma teológica: peças que citam 2 Rs {cap}',
                 {'Autor': 'Santo Tomás de Aquino (1225–1274)', 'Obra': 'Summa theologiae (todas as partes)',
                  'Passagem': f'2 Rs {cap}: {len(partes)} peça(s) (objeção, «sed contra», corpo ou resposta) que citam «IV Reg. {cap}» (capítulo da Vulgata, convertido à NV)',
                  'Edição': 'texto latino do Corpus Thomisticum (https://www.corpusthomisticum.org/); conferir os direitos da edição antes de levar ao site',
                  'Fonte': URL.format('sth' + L[0][1]) + ' (e as outras páginas dos rótulos)',
                  'Cobre': f'2 Rs {cap}: só as peças que citam o capítulo; a peça inteira (cita também outros capítulos e livros)',
                  'Oriental': 'não', 'Língua': 'la'}, '\n\n'.join(partes),
                 nota='Corte por peça: cada peça traz o capítulo citado («IV Reg. XVII»); a numeração da Vulgata difere da NV só em 11,21–12,21 (hebr. 12,1–22); versículo a conferir. A Suma cita II Reis também sem referência (p. ex. Elias, Salomão, Nabot): ver as pistas por nome.')
        n += 1
    C.gravar_extras(G)
    C.finalizar()
    print('capítulos com peças:', n)


if __name__ == '__main__':
    main()
