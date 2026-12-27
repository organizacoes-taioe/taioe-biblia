"""Santos e autores modernos sobre o Cântico: São João da Cruz, Santa Teresa (Conceptos inteiro e passagens), São Francisco de Sales, Santa Teresinha,
São Luís de Montfort, Santo Afonso, Bossuet (sermões).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ct-mod-santos.py

Precisa de cache/cantico/modernos/santos/{conceptos.txt,ter-msb.html,ter-msc.html} (archive.org e archives.carmeldelisieux.fr). Os demais textos já estão no cache.
Corte: janela em volta da citação «Cant./Cantares/Cantique N, v» (numeração da Vulgata antiga, convertida) ou de frase célebre: APROXIMADO; OCR não corrigido.
"""
import collections, glob, html, importlib.util, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _cantico_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'ct-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
CA = os.path.join(C.RAIZ, 'cache')
D = os.path.join(C.CACHE, 'modernos', 'santos')

VERN = [(1, 1, r'[Bb]és[ea]me|[Qq]u.il me baise'), (1, 3, r'[Aa]ttirez[- ]moi|[Tt]ira[- ]?me (en|tras)|[Ll]lévame (en pos|tras)'), (1, 4, r'[Ss]oy negra|[Jj]e suis noire'), (2, 3, r'[Ss]ent[ée]me (debajo|a la sombra)|à l.ombre de (mon|celui)'),
        (2, 4, r'[Oo]rdenó en mí la caridad|ordonné en moi la charité'), (4, 12, r'[Jj]ardin (fermé|clos)|[Hh]uerto cerrado'), (5, 2, r'[Jj]e dors,? (et|mais) mon c[œoe]+ur veille|[Yy]o duermo y mi coraz'), (8, 6, r'fort comme la mort|fuerte como la muerte|forte come la morte')]
VERN += [(2, 4, r'[Bb]odega (del vino|de los vinos)|[Cc]elliers?|[Mm]et(ió|ido|erme)[^.]{0,30}bodega'), (2, 11, r'[Ll].hiver est passé|[Yy]a es pasado el invierno'), (2, 2, r'[Ll]is (entre|au milieu) (les |des )épines'),
         (2, 16, r'[Mm]on [Bb]ien[- ]?[Aa]imé est à moi|[Mm]i [Aa]mado (es )?para m[ií]'), (1, 3, r'odeur de (vos|tes) parfums|olor de (tus|los) ung[üu]entos'), (5, 1, r'[Cc]omed y bebed')]
VERN = [(c, v, re.compile(r.replace(' ', r'\s+'))) for c, v, r in VERN]
achados = collections.defaultdict(list)  # (autor, cap) -> (pri, obra, fonte, citação, texto)


def janela(t, i, j, antes=1100, depois=1300):
    a = max(0, i - antes); b = min(len(t), j + depois)
    k = t.find('\n', a, i); a = k + 1 if k >= 0 else a
    k = t.rfind('\n', j, b); b = k if k > j else b
    return a, b


def varrer(autor, obra, fonte, t, rotulo=None):
    t = re.sub(r'[ \t]+', ' ', t)
    hits = [(0, c, i, j, cit) for c, v, i, j, cit in M.citacoes(t)]
    low = t.lower()
    for c, v, r in M.RFRASES:
        hits += [(1, c, m.start(), m.end(), m.group(0)) for m in r.finditer(low)]
    for c, v, r in VERN:
        hits += [(1, c, m.start(), m.end(), m.group(0)) for m in r.finditer(t)]
    vistos = collections.defaultdict(list)
    for pri, c, i, j, cit in sorted(hits):
        a, b = janela(t, i, j)
        if any(not (b < x or a > y) for x, y in vistos[c]):
            continue
        vistos[c].append((a, b))
        o = obra + (rotulo(t, i) if rotulo else '')
        achados[(autor, c)].append((pri, o, fonte, ' '.join(cit.split()), t[a:b].strip()))


def ht(p):
    b = C.ler(p)
    if '"content_one"' in b:  # archives de Lisieux: o texto vai em JSON dentro da página
        partes = []
        for m in re.finditer(r'"(page_title|content_one|content_two)"\s*:\s*"((?:[^"\\]|\\.)*)"', b, re.S):
            try:
                x = json.loads(f'"{m.group(2)}"', strict=False)
            except ValueError:
                x = m.group(2)
            partes.append(f'[{x}]' if m.group(1) == 'page_title' else x)
        b = '\n'.join(partes)
    else:
        b = re.sub(r'(?is)<(script|style|head)\b.*?</\1>', ' ', b)
    b = re.sub(r'(?i)<(br|/p|p|/h\d|h\d)\b[^>]*>', '\n', b)
    b = html.unescape(re.sub(r'<[^>]+>', ' ', b))
    return re.sub(r'\n\s*\n+', '\n\n', re.sub(r'[\xa0 \t]+', ' ', b))


falta = []
# São João da Cruz
p = os.path.join(CA, 'eclesiastes', 'modernos', 'santos', 'cruz.doc')
t = open(p, 'rb').read().decode('cp1252', 'replace').replace('\r', '\n').replace('\xad', '')


def canc(t, i):
    ms = list(re.finditer(r'CANCI[ÓO]N\s+(\d+)', t[max(0, i - 25000):i]))
    return f' (perto da Canción {ms[-1].group(1)})' if ms else ''


varrer('joao-da-cruz', 'Obras completas (ES)', 'https://documentacatholicaomnia.eu/03d/1542-1591,_Ioannes_a_Cruce,_Opera_Omnia,_ES.doc', t, canc)
# Santa Teresa: Conceptos inteiro
p = os.path.join(D, 'conceptos.txt')
URL_T = 'https://archive.org/details/conceptos-del-amor-de-dios-santa-teresa-de-jesus'
if os.path.exists(p) and os.path.getsize(p) > 10000:
    L = C.ler(p).split('\n')
    ini = [i for i, x in enumerate(L) if re.match(r'\s*CAPÍTULO \d+\s*$', x)]
    ini = ini[-7:]
    prol = [i for i, x in enumerate(L) if x.strip() == 'PRÓLOGO'][-1]
    for cap, a, b, cobre in ((1, prol, ini[4], 'prólogo e capítulos 1–4 (Ct 1,1-2)'), (2, ini[4], len(L), 'capítulos 5–7 (Ct 2,3-5)')):
        C.gravar(cap, 'teresa-conceptos-del-amor-de-dios', f'Santa Teresa de Jesus: Conceptos del amor de Dios (Meditaciones sobre los Cantares), {cobre}',
                 {'Autor': 'Santa Teresa de Jesus (1515–1582)', 'Obra': 'Conceptos del amor de Dios', 'Passagem': f'Ct {cap}', 'Edição': 'texto digital em archive.org (OCR/PDF, não conferido com edição crítica)', 'Fonte': URL_T,
                  'Cobre': cobre, 'Oriental': 'não', 'Língua': 'es'}, '\n'.join(L[a:b]), nota='Capítulos INTEIROS; OCR/extração não corrigidos.')
    M.registrar('ct-mod-santos:teresa-conceptos', 'Santa Teresa, Conceptos del amor de Dios (inteiro)', [1, 2], 'caps 1–4 → Ct 1; 5–7 → Ct 2')
else:
    falta.append('Conceptos')
for f in sorted(glob.glob(os.path.join(CA, 'numeros20-modernos', 'teresa', '*.txt'))):
    t = C.ler(f)
    if t.count('\ufffd') > 50:
        t = C.ler(f, 'cp1252')
    varrer('teresa', os.path.basename(f).replace("'Avila,_", '').replace('_', ' ')[:-4], 'https://documentacatholicaomnia.eu/03d/ (Santa Teresa, ES)', t)
for f in sorted(glob.glob(os.path.join(CA, 'levitico26-27', 'modernos', 'sales', '*.txt'))):
    n = re.search(r'fr(\d\d)fran', f).group(1)
    t = C.ler(f)
    if 'Internet Archive: Error' in t[:600]:
        falta.append(f'Sales, Annecy t. {int(n)} (arquivo de erro no cache)'); continue
    tit = 'Traité de l’amour de Dieu' if n in ('04', '05') else 'Œuvres'
    varrer('sales', f'{tit}, éd. d’Annecy t. {int(n)}', f'https://archive.org/details/oeuvresdesaintfr{n}fran', t)
for nome, f in (('A', os.path.join(CA, 'genesis', 'modernos', 'teresinha', 'msa.html')), ('B', os.path.join(D, 'ter-msb.html')), ('C', os.path.join(D, 'ter-msc.html'))):
    if os.path.exists(f):
        varrer('teresinha', f'Manuscrito {nome}', f'https://archives.carmeldelisieux.fr/archive/manuscrit-{nome.lower()}/', ht(f))
    else:
        falta.append(f'Ms {nome}')
for f in sorted(glob.glob(os.path.join(CA, 'genesis', 'modernos', 'gn3', 'montfort', '*.txt'))):
    varrer('montfort', 'Traité de la vraie dévotion' if os.path.basename(f).startswith('pg') else os.path.basename(f), 'https://fr.wikisource.org/wiki/Traité_de_la_vraie_dévotion_à_la_Sainte_Vierge', re.sub(r'<[^>]+>', ' ', C.ler(f)))
for f in sorted(glob.glob(os.path.join(CA, 'numeros20-modernos', 'bossuet', '*.txt'))):
    idn = os.path.basename(f).replace('_djvu.txt', '')
    varrer('bossuet', f'Œuvres oratoires (Lebarq), {idn[-6:-4]}', f'https://archive.org/details/{idn}', C.ler(f))
for f, obra, fonte in (('eclesiastes/modernos/santos/afonso-apparecchio.txt', 'Apparecchio alla morte (OCR ruim)', 'https://archive.org/details/bub_gb_mkFRgUqNnToC'), ('2cr16-20/modernos/afonso-it.txt', 'Del gran mezzo della preghiera', 'cache 2cr16-20 (IntraText)'),
                       ('2samuel16-20/modernos/afonso-unif.txt', 'Uniformità alla volontà di Dio', 'cache 2samuel16-20')):
    p = os.path.join(CA, f)
    if os.path.exists(p):
        varrer('afonso', obra, fonte, C.ler(p))

AUT = {'joao-da-cruz': ('São João da Cruz (1542–1591)', 'es', 24), 'teresa': ('Santa Teresa de Jesus (1515–1582)', 'es', 10), 'sales': ('São Francisco de Sales (1567–1622)', 'fr', 20), 'teresinha': ('Santa Teresa do Menino Jesus (1873–1897)', 'fr', 8),
       'montfort': ('São Luís Maria Grignion de Montfort (1673–1716)', 'fr', 8), 'afonso': ('Santo Afonso Maria de Ligório (1696–1787)', 'it', 10), 'bossuet': ('Jacques-Bénigne Bossuet (1627–1704; não é santo)', 'fr', 8)}
for aut, (nome, ling, teto) in AUT.items():
    caps = {}
    for c in C.CAPS:
        todos = sorted(achados.get((aut, c), []), key=lambda x: x[0])
        if not todos:
            C.ausente(c, 'mod-santos', f'{nome}: nada sobre Ct {c} nos textos varridos (só parte das obras; citação ou frase célebre).')
            continue
        por, it, resto = collections.Counter(), [], []
        for x in todos:
            obra = x[1].split(' (perto')[0]
            if len(it) < teto and por[obra] < max(5, teto // 2 if aut != 'joao-da-cruz' else teto):
                it.append(x); por[obra] += 1
            else:
                resto.append(x)
        caps[c] = len(it)
        partes = [f'**[{o}; achado por «{cit}»] — {fo}**\n\n{tx}' for _, o, fo, cit, tx in it]
        C.gravar(c, f'{aut}-passagens-sobre-cantico', f'{nome}: passagens sobre o Cântico {c}',
                 {'Autor': nome, 'Obra': '; '.join(sorted({x[1].split(' (perto')[0] for x in it})), 'Passagem': f'Ct {c}; {len(it)} trecho(s)', 'Edição': 'ver o rótulo de cada trecho (OCR ou texto digital)',
                  'Fonte': ' ; '.join(sorted({x[2] for x in it})), 'Cobre': f'só as janelas em volta das citações de Ct {c} (corte APROXIMADO)', 'Oriental': 'não', 'Língua': ling},
                 '\n\n'.join(partes), nota='Corte APROXIMADO por janela; OCR não corrigido; a numeração citada na obra é a da Vulgata antiga (o arquivo já está no capítulo nosso). Conferir o versículo.')
        for x in resto[:8]:
            C.pista(c, 'mod-santos', f'{nome}, {x[1]}: «{x[3]}» — {x[2]}')
        if len(resto) > 8:
            C.pista(c, 'mod-santos', f'{nome}: mais {len(resto) - 8} trecho(s) sobre Ct {c} fora do teto (rodar o script com teto maior).')
    M.registrar(f'ct-mod-santos:{aut}', nome, caps, f'trechos por cap {caps}; janelas, corte aproximado')
    print(aut, caps)
for c in C.CAPS:
    C.pista(c, 'mod-santos', 'São Francisco de Sales, Déclaration mystique sur le Cantique des cantiques: não baixada nem localizada no cache (Annecy t. 26 não veio); a buscar.')
C.gravar_extras('mod-santos')
C.finalizar()
print('falta', falta)
