"""Santos e autores modernos sobre o Eclesiastes: Imitação de Cristo, São Francisco de Sales, São João da Cruz, Santa Teresa, Santo Afonso, Bossuet (sermões).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ec-mod-santos.py

Corte: janela em volta da citação «Eccle./Eccl./Eclesiastés N» ou da frase célebre (aproximado; OCR não corrigido).
Textos: os já em cache (Annecy, 26 tomos; Lebarq; DCO) e os baixados em eclesiastes/modernos/santos/.
"""
import collections, glob, html, importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _eclesiastes_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'ec-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
CA = os.path.join(C.RAIZ, 'cache')
D = os.path.join(C.CACHE, 'modernos', 'santos')

CIT = re.compile(r'(?<![\wÀ-ÿ])(?:Eccle|Eccles|Eccies|EccL|Eccl|Ecclés|Ecclesiast(?:es|e|en)|Eclesiast[eé]s|Ecclesiaste)(?![a-zà-ÿ])\.?\s*[\*\d]{0,2}[\s,(]*\b([IVXLivxl]{1,4}|\d{1,2})\b(?:[\s,.:]*(\d{1,2}|[ivxl]+))?')
FRASES = [(1, r'[Vv]anit[éaà] (?:des|de|delle) vanit|[Vv]anitas vanitatum|[Vv]anidad de vanidades'), (1, r'[Rr]ien (?:de )?nou?veau (?:sous|soub[sz]|sou[sz]) le [Ss]oleil|[Nn]ihil sub sole novum|[Nn]iente di nuovo sotto il sole'),
          (3, r'[Oo]mnia tempus habent|[Tt]empus tacendi|[Tt]oute[sz]? choses? (?:ont|a) (?:leur|son) temps|[Tt]utte le cose hanno il (?:suo|lor) tempo'), (4, r'[Vv]ae soli|[Ff]uniculus triplex|[Mm]alheur à (?:celui qui est )?(?:le )?seul'),
          (9, r'amore an odio|digne d.amour ou de haine|degno di amore o di odio'), (11, r'si ceciderit lignum|ubicumque ceciderit lignum'), (12, r'[Mm]emento Creatoris|[Dd]eum time,? et mandata')]
FRASES = [(c, re.compile(r.replace(' ', r'\s+'))) for c, r in FRASES]


def num(s):
    return int(s) if s.isdigit() else C.romano(s)


def janela(t, i, j, antes=900, depois=900):
    a = max(0, i - antes); b = min(len(t), j + depois)
    k = t.find('\n', a, i); a = k + 1 if k >= 0 else a
    k = t.rfind('\n', j, b); b = k if k > j else b
    return a, b


achados = collections.defaultdict(list)  # (autor, cap) -> (pri, obra, fonte, texto)


def varrer(autor, obra, fonte, t):
    t = re.sub(r'[ \t]+', ' ', t)
    vistos = collections.defaultdict(list)
    hits = []
    for m in CIT.finditer(t):
        try:
            c = num(m.group(1))
        except (KeyError, ValueError):
            continue
        if 1 <= c <= 12:
            hits.append((0, c, m.start(), m.end(), m.group(0)))
    for c, r in FRASES:
        hits += [(1, c, m.start(), m.end(), m.group(0)) for m in r.finditer(t)]
    for pri, c, i, j, cit in sorted(hits):
        a, b = janela(t, i, j)
        if any(not (b < x or a > y) for x, y in vistos[c]):
            continue
        vistos[c].append((a, b))
        achados[(autor, c)].append((pri, obra, fonte, ' '.join(cit.split()), t[a:b].strip()))


def ht(p):
    b = open(p, 'rb').read().decode('utf-8', 'replace')
    b = re.sub(r'(?is)<(script|style|head).*?</\1>', '', b)
    b = re.sub(r'(?i)<(br|/p|p|/h\d|h\d)[^>]*>', '\n', b)
    return re.sub(r'\n\s*\n+', '\n\n', html.unescape(re.sub(r'<[^>]+>', '', b)))


falta = []
# Imitação: capítulos inteiros
imit = {}
for n in (1, 2, 3, 4):
    p = os.path.join(D, f'imit{n}.html')
    if not os.path.exists(p):
        falta.append(f'Imitação l. {n}'); continue
    varrer('imitacao', f'Imitação de Cristo, livro {n}', f'https://www.thelatinlibrary.com/kempis/kempis{n}.shtml', ht(p))
sd = os.path.join(CA, 'levitico26-27', 'modernos', 'sales')
for f in sorted(glob.glob(os.path.join(sd, '*.txt'))):
    n = re.search(r'fr(\d\d)fran', f).group(1)
    varrer('sales', f'Œuvres, éd. d’Annecy, t. {int(n)}', f'https://archive.org/details/oeuvresdesaintfr{n}fran', C.ler(f))
for f in sorted(glob.glob(os.path.join(CA, 'numeros20-modernos', 'bossuet', '*.txt'))):
    idn = os.path.basename(f).replace('_djvu.txt', '')
    varrer('bossuet', f'Œuvres oratoires (Lebarq), {idn[-6:-4]}', f'https://archive.org/details/{idn}', C.ler(f))
for f in sorted(glob.glob(os.path.join(CA, 'numeros20-modernos', 'teresa', '*.txt'))):
    nome = os.path.basename(f)
    enc = 'utf-8'
    t = C.ler(f)
    if t.count('\ufffd') > 50:
        t = C.ler(f, 'cp1252')
    varrer('teresa', nome.replace("'Avila,_", '').replace('_', ' ')[:-4], 'https://documentacatholicaomnia.eu/03d/ (Santa Teresa, ES)', t)
p = os.path.join(D, 'cruz.doc')
if os.path.exists(p):
    t = open(p, 'rb').read().decode('cp1252', 'replace').replace('\r', '\n').replace('\xad', '')
    varrer('joao-da-cruz', 'Obras completas (ES)', 'https://documentacatholicaomnia.eu/03d/1542-1591,_Ioannes_a_Cruce,_Opera_Omnia,_ES.doc', t)
p = os.path.join(D, 'afonso-apparecchio.txt')
if os.path.exists(p):
    varrer('afonso', 'Apparecchio alla morte (ed. Firenze 1757/8, OCR ruim)', 'https://archive.org/details/bub_gb_mkFRgUqNnToC', C.ler(p))
for f, obra, fonte in (('2cr16-20/modernos/afonso-it.txt', 'Del gran mezzo della preghiera', 'cache 2cr16-20 (IntraText/afonso-it.pdf)'), ('2samuel16-20/modernos/afonso-unif.txt', 'Uniformità alla volontà di Dio', 'cache 2samuel16-20 (afonso-unif.pdf)')):
    p = os.path.join(CA, f)
    if os.path.exists(p):
        varrer('afonso', obra, fonte, C.ler(p))

p = os.path.join(D, 'imit1.html')
t = ht(p)
a = t.find('Cap. I.'); b = t.find('Cap. 2.')
if 0 <= a < b:
    achados[('imitacao', 1)] = [(-1, 'Imitação de Cristo I, 1 (capítulo inteiro)', 'https://www.thelatinlibrary.com/kempis/kempis1.shtml', 'Vanitas vanitatum', t[a:b].strip())] + [x for x in achados.get(('imitacao', 1), []) if 'livro 1' not in x[1]]
else:
    print('I,1 não recortado')

AUT = {'imitacao': ('Imitação de Cristo (Tomás de Kempis, atrib.)', 'la', 8), 'sales': ('São Francisco de Sales (1567–1622)', 'fr', 10), 'bossuet': ('Jacques-Bénigne Bossuet (1627–1704; não é santo)', 'fr', 6),
       'teresa': ('Santa Teresa de Jesus (1515–1582)', 'es', 6), 'joao-da-cruz': ('São João da Cruz (1542–1591)', 'es', 8), 'afonso': ('Santo Afonso Maria de Ligório (1696–1787)', 'it', 8)}
for aut, (nome, ling, teto) in AUT.items():
    caps = []
    for c in C.CAPS:
        it = sorted(achados.get((aut, c), []), key=lambda x: x[0])
        if not it:
            C.ausente(c, 'mod-santos', f'{nome}: nada sobre Ecl {c} nos textos varridos (só parte das obras; citação ou frase célebre).')
            continue
        caps.append(c)
        partes = [f'**[{o}; achado por «{cit}»] — {fo}**\n\n{tx}' for _, o, fo, cit, tx in it[:teto]]
        C.gravar(c, f'{aut}-passagens-sobre-eclesiastes', f'{nome}: passagens sobre Eclesiastes {c}',
                 {'Autor': nome, 'Obra': '; '.join(sorted({x[1] for x in it[:teto]})), 'Passagem': f'Ecl {c}; {len(it[:teto])} trecho(s)', 'Edição': 'ver o rótulo de cada trecho (OCR ou texto digital)',
                  'Fonte': ' ; '.join(sorted({x[2] for x in it[:teto]})), 'Cobre': f'só as janelas em volta das citações de Ecl {c} (corte APROXIMADO)', 'Oriental': 'não', 'Língua': ling},
                 '\n\n'.join(partes), nota='Corte APROXIMADO por janela; OCR não corrigido; a numeração da obra antiga é a da Vulgata (conferir o versículo).')
        for x in it[teto:teto + 8]:
            C.pista(c, 'mod-santos', f'{nome}, {x[1]}: «{x[3]}» — {x[2]}')
    M.registrar(f'ec-mod-santos:{aut}', nome, caps, f'{sum(len(achados.get((aut, c), [])) for c in caps)} janelas; corte aproximado')
    print(aut, {c: len(achados.get((aut, c), [])) for c in caps})
C.pista(1, 'mod-santos', 'Santa Teresa do Menino Jesus, Manuscrito A, fl. 32v (citação de memória, conferir): «vanidade das vaidades» (Ecl 1,2; 2,11), ecoando a Imitação I, 1 — https://www.archives-carmel-lisieux.fr')
C.gravar_extras('mod-santos')
print('falta', falta)
