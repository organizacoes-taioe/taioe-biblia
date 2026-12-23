"""Tomás de Aquino, *Suma teológica*: o que cita II Macabeus («Machab N»). Grupo `mod-suma`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2mc-mod-suma.py

Fonte: Corpus Thomisticum (https://www.corpusthomisticum.org/sthNNNN.html; Suma em latim; as páginas já em cache de outros livros são reaproveitadas pelo `C.baixar`).
Cada peça (objeção, sed contra, corpo, resposta) tem rótulo «II-II q. 110 a. 3 ad 3». Procura «Machab N» (capítulo da Vulgata de Jerônimo; em geral igual ao nosso)
em TODA a Suma, e também nomes e frases distintivos (Holofernes, «Machab... mentita est», a viúva), que a Suma cita sem referência:
  - peças com «Machab N»: cortadas por capítulo em `tomas-suma-pecas-que-citam-2macabeus.md` (latim; conferir direitos antes do site);
  - peças só com o nome: pista por capítulo (rótulo + link) em `_pistas-mod-suma.md` (APROXIMADO). Inclui II-II q. 110 (a mentira de II Macabeus a Holofernes).
"""
import glob, html, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_comum as C
import _2macabeus_mod_passagens as P

G = 'mod-suma'
APOCS = []
URL = 'https://www.corpusthomisticum.org/{}.html'
ORIG = os.path.join(C.RAIZ, 'cache', '2reis', 'modernos', 'santos')
PECA = re.compile(r'<P TITLE="([^"]+)"><A NAME="(\d+)"><SPAN CLASS="ref">\[\d+\][^<]*</SPAN></A>(.*?)</P>', re.S)
REF = re.compile(r'(?<![\w])(?:II|2|Secundo)\s*\.?\s*(?:Machabaeorum|Machab|Mach|Macch|Macc|Mac)\.?\s*,?\s*(?:cap\.\s*)?([IVXL]+|\d+)\b(?:\s*,\s*(\d+))?')
APOC = re.compile(r'(?!x)x')
NOMES = [(6, r'Eleazar\w*'), (14, r'Razias|Razis|Razi\w+'), (7, r'septem fratr\w+ Machab\w+|mater Machab\w+|Machabaeor\w+ mater|septem Machab\w+'), (3, r'Heliodor\w+'),
         (12, r'sancta et salubris|pro defunctis exorare|exorare pro defunctis|pro mortuis exorare|duodecim milia drachmas'), (15, r'Ieremias[^.]{0,200}Onias|Onias[^.]{0,200}Ieremias|orat pro populo'), (9, r'Antiochus[^.]{0,120}vermib\w+|vermib\w+[^.]{0,120}Antiochus'),
         (7, r'ex nihilo[^.]{0,120}Machab|Machab\w+[^.]{0,120}ex nihilo|coelum et terram[^.]{0,100}ex nihilo|Aspice coelum')]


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
                c0 = int(mm.group(1)) if mm.group(1).isdigit() else C.romano(mm.group(1)); c = c0 if 1 <= c0 <= 15 else 0
                if 1 <= c <= 15 and c not in ref:
                    ref.append(c)
            for c, rx in NOMES:
                if re.search(rx, t) and c not in nom and c not in ref:
                    nom.append(c)
            apoc = False
            if ref or nom:
                out.append((m.group(1).strip(), pg, t, ref, nom))
    return out


def rot_sort(r):
    m = re.match(r'(\S+) q\. (\d+)(?: a\. (\d+))?', r)
    return ({'I': 1, 'I-II': 2, 'II-II': 3, 'III': 4}.get(m.group(1), 9), int(m.group(2)), int(m.group(3) or 0)) if m else (9, 0, 0)


def main():
    ps = pecas()
    print(len(ps), 'peças citam II Macabeus (referência ou nome)')
    por_cap = {c: [] for c in C.CAPS}
    for rot, pg, t, ref, nom in ps:
        for c in ref:
            por_cap[c].append((rot, pg, t))
        for c in nom:
            C.pista(c, G, f'Santo Tomás de Aquino, *Suma teológica* {rot}: nomeia a personagem deste capítulo, sem «Machab N» (atribuição por nome; conferir) — {URL.format("sth" + pg)}')
    n = 0
    for cap in C.CAPS:
        L = sorted(por_cap[cap], key=lambda x: rot_sort(x[0]))
        if not L:
            C.ausente(cap, G, f'Suma: nenhuma peça cita «Machab {cap}» para 2 Mc {cap} (as pistas por nome, se houver, estão em _pistas-mod-suma.md).')
            continue
        vistos, partes = set(), []
        for rot, pg, t in L:
            if rot in vistos:
                continue
            vistos.add(rot)
            partes.append(f'**[{rot}]**\n\n{t}')
        C.gravar(cap, 'tomas-suma-pecas-que-citam-2macabeus', f'Santo Tomás de Aquino, Suma teológica: peças que citam 2 Mc {cap}',
                 {'Autor': 'Santo Tomás de Aquino (1225–1274)', 'Obra': 'Summa theologiae (todas as partes)',
                  'Passagem': f'2 Mc {cap}: {len(partes)} peça(s) (objeção, «sed contra», corpo ou resposta) que citam «Machab {cap}» (capítulo da Vulgata, convertido à NV)',
                  'Edição': 'texto latino do Corpus Thomisticum (https://www.corpusthomisticum.org/); conferir os direitos da edição antes de levar ao site',
                  'Fonte': URL.format('sth' + L[0][1]) + ' (e as outras páginas dos rótulos)',
                  'Cobre': f'2 Mc {cap}: só as peças que citam o capítulo; a peça inteira (cita também outros capítulos e livros)',
                  'Oriental': 'não', 'Língua': 'la'}, '\n\n'.join(partes),
                 nota='Corte por peça: cada peça traz o capítulo citado («Machab VI»); numeração da Vulgata convertida à NV quando há versículo. A Suma cita II Macabeus também sem referência (p. ex. o preceito de 2 Mc 4,16, Rafael): ver as pistas por nome.')
        n += 1
    C.gravar_extras(G)
    C.finalizar()
    P.registrar(G, 'Suma teológica (Tomás)', [c for c in C.CAPS if por_cap[c]], f'{n} arquivos; {len(ps)} peças; pistas por nome em _pistas-mod-suma.md (APROXIMADO)')
    print('capítulos com peças:', n)


# ---------------------------------------------------------------- artigos dirigidos (Suma e Supplementum)
ARTIGOS = [(7, r'I q\. 45 a\. 1\b', 'I q. 45 a. 1 (a criação do nada: cf. 2 Mc 7,28)'),
           (7, r'II-II q\. 124 a\. [1-5]\b', 'II-II q. 124 (o martírio; Eleazar e os irmãos, 2 Mc 6-7)'),
           (14, r'II-II q\. 64 a\. 5\b', 'II-II q. 64 a. 5 (matar-se: Razias, 2 Mc 14,37-46)')]
IA = 'https://archive.org/stream/operaomniaiussui12thom'


def todas_pecas():
    out = []
    for pg in paginas():
        try:
            h = C.ler(C.baixar(URL.format('sth' + pg), f'modernos/santos/sth{pg}.html', minimo=5000), 'utf-8')
        except Exception:  # noqa
            continue
        for m in PECA.finditer(h):
            out.append((m.group(1).strip(), pg, texto(m.group(3))))
    return out


def artigos_dirigidos():
    pcs = todas_pecas()
    print(len(pcs), 'peças da Suma lidas')
    for cap, rx, rot in ARTIGOS:
        sel = [x for x in pcs if re.match(rx, x[0])]
        if not sel:
            C.pista(cap, G, f'Suma {rot}: peças não achadas no Corpus Thomisticum')
            continue
        sel.sort(key=lambda x: rot_sort(x[0]) + (x[0],))
        corpo = '\n\n'.join(f'**[{r}]**\n\n{t}' for r, pg, t in sel)
        arq = 'tomas-suma-' + re.sub(r'[^a-z0-9]+', '-', rot.split(' (')[0].lower()).strip('-')
        C.gravar(cap, arq, f'Santo Tomás de Aquino, Suma teológica {rot.split(" (")[0]}',
                 {'Autor': 'Santo Tomás de Aquino (1225–1274)', 'Obra': 'Summa theologiae ' + rot.split(' (')[0], 'Passagem': rot,
                  'Edição': 'texto latino do Corpus Thomisticum; conferir os direitos da edição antes de levar ao site', 'Fonte': URL.format('sth' + sel[0][1]),
                  'Cobre': 'o artigo inteiro (todas as peças: objeções, sed contra, corpo e respostas): corte exato por rótulo', 'Oriental': 'não', 'Língua': 'la'}, corpo,
                 nota='Artigo pedido pelo Gere. Se não cita 2 Mc pelo nome, é a doutrina que depende do texto (conferir).')
        print('artigo', rot, len(sel), 'peças ->', cap)
    supl()


SUPL = [(12, 'tomas-supplementum-q71-a2-a5', 124937 - 81, 'x')]


def supl():
    """Supplementum q. 71 (os sufrágios pelos mortos), OCR do Leonine t. XII (archive.org), arts. 2 e 5 (2 Mc 12,43-46) e a q. 72 (2 Mc 15,14)."""
    p = C.baixar('https://archive.org/download/operaomniaiussui12thom/operaomniaiussui12thom_djvu.txt', 'modernos/santos/leonina12_djvu.txt', minimo=1000000, timeout=600)
    L = C.ler(p).split('\n')
    def ach(rx, ini=0):
        return next((i for i in range(ini, len(L)) if re.search(rx, L[i])), None)
    q = ach(r'ART\.\s+I\.\s+UTRUM\s+SUFFRAGIA\s+PER\s+UNUM')
    a2 = ach(r'AD\s+SKCUNDUM\s+sic\s+proceditur\.\s+Vidctur\s+quod\s+mortui\s+non', q or 0)
    a3 = ach(r'ART\.\s+III\.\s+UTRUM\s+suffragia\s+facta\s+per', a2 or 0)
    a5 = ach(r'ART\.\s+V\.\s+utrum\s+suffragia\s+prosint\s+existentibus\s+in\s+inferno', a3 or 0)
    a6 = ach(r'QUAESTIO\s+LXXI,\s+ARTICULUS\s+VI,\s+VII', a5 or 0)
    if None in (q, a2, a3, a5, a6):
        C.pista(12, G, 'Supplementum q. 71 (Leonina XII, archive.org): marcadores do OCR não achados; conferir à mão em ' + IA)
        return
    def lim(a, b):
        return '\n'.join(re.sub(r'\s+', ' ', x).strip() for x in L[a:b] if x.strip())
    corpo = ('**[Supplementum q. 71 a. 1–2 (da pergunta do art. 2 em diante; inclui 2 Mc 12,43-46 no sed contra), OCR da edição Leonina t. XII]**\n\n' + lim(a2 - 5, a3)
             + '\n\n**[Supplementum q. 71 a. 5: os sufrágios e os que estão no inferno (2 Mc 12,39-46: os mortos com os amuletos)]**\n\n' + lim(a5, a6))
    C.gravar(12, 'tomas-supplementum-q71-sufragios', 'Santo Tomás de Aquino (Supplementum, Reginaldo de Piperno), q. 71: os sufrágios pelos mortos',
             {'Autor': 'Santo Tomás de Aquino (1225–1274), Supplementum (compilado por fr. Reginaldo de Piperno)', 'Obra': 'Summa theologiae, Supplementum, q. 71 (De suffragiis)', 'Passagem': 'q. 71 a. 2 (os sufrágios aproveitam aos mortos) e a. 5, com 2 Mc 12,43-46',
              'Edição': 'S. Thomae Aquinatis Opera omnia, ed. Leonina t. XII (Roma, 1906), OCR do archive.org (erros de OCR: conferir à imagem)', 'Fonte': IA, 'Cobre': 'arts. 2 e 5 (corte por marcadores do OCR, ±; o art. 1 e 3–4 ficam de fora)',
              'Oriental': 'não', 'Língua': 'la'}, corpo, nota='Texto de OCR (a «cogitatio pro defunctis exorare» no sed contra do art. 2 é 2 Mc 12,46). O mesmo volume cita 2 Mc 15,14 («Hic est qui multum orat pro populo») na q. 72: ver a pista no cap. 15.')
    C.pista(15, G, 'Supplementum q. 72 (a intercessão dos santos): sed contra com 2 Mc 15,14 («Hic est qui multum orat…»), em ' + IA + ' (Leonina XII, OCR; linha ~127525 do texto): NÃO cortado; conferir.')
    print('Supplementum q. 71 gravado no cap. 12')


if __name__ == '__main__':
    main()
    artigos_dirigidos()
    C.gravar_extras(G)
    C.finalizar()
    caps = [c for c in C.CAPS if any(f.startswith('tomas-') for f in os.listdir(C.pasta_base(c)))]
    P.registrar(G, 'Suma teológica e Supplementum (Tomás)', caps, 'peças que citam «II Machab.»; artigos dirigidos (I q. 45 a. 1; II-II q. 64 a. 5, q. 124); Supplementum q. 71 (OCR da Leonina, archive.org); pistas por nome em _pistas-mod-suma.md (APROXIMADO)')
