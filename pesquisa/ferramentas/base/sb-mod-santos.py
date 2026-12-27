"""Santos e autores modernos sobre a Sabedoria: Montfort (L'Amour de la Sagesse éternelle, por capítulo), Suso (Horologium), São João da
Cruz, Santa Teresa, São Francisco de Sales, Santa Teresinha, Santo Afonso, Bossuet (sermões).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/sb-mod-santos.py

Precisa de cache/sabedoria/modernos/santos/{montfort-ase.txt,suso-strange.txt} = pdftotext de
https://www.montfort.org/content/uploads/pdf/PDF_FR_25_1.pdf e
https://archive.org/download/HorologiumSapientiaeStrange/Horologium_sapientiae_Strange_djvu.txt. O resto já está no cache.
Corte: Montfort por parágrafos numerados; os outros, janela em volta da citação ou da frase (APROXIMADO; OCR não corrigido).
"""
import collections, glob, html, importlib.util, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _sabedoria_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'sb-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
CA = os.path.join(C.RAIZ, 'cache')
D = os.path.join(C.CACHE, 'modernos', 'santos')

# ---------- Montfort
URL_M = 'https://www.montfort.org/content/uploads/pdf/PDF_FR_25_1.pdf'
L = [x.replace('\f', '').rstrip() for x in C.ler(os.path.join(D, 'montfort-ase.txt')).split('\n')]
L = [x for x in L if not re.fullmatch(r'\s*\d{1,3}\s*', x)]


def par(n, de=0):
    return next(i for i in range(de, len(L)) if L[i].startswith(f'[{n}]'))


def linha(rx, de=0):
    return next(i for i in range(de, len(L)) if re.search(rx, L[i]))


def seg(a, b):
    return '\n'.join(L[a:b]).strip()


a3 = linha(r'^2- Avis que la Divine Sagesse')
cap1 = linha(r'^CHAPITRE I\s*$', a3)
# §90–103 (cap. VIII): cada parágrafo num capítulo só, pelo versículo que cita
def pars(*ns):
    return '\n\n'.join(seg(par(n), par(n + 1) if n < 103 else linha(r'^CHAPITRE IX\s*$', par(103))) for n in ns)


M_CORTES = {
    6: [('Prólogo, [3]–[7]: o aviso da Sabedoria aos príncipes (Sb 6 traduzido e anotado)', seg(a3, cap1)),
        ('Cap. XV, [181]–[182]: o desejo da Sabedoria (cita Sb 6)', seg(par(181), par(183)))],
    7: [('Cap. II, [16]–[19]: a origem da Sabedoria (Sb 7,25-26)', seg(par(16), par(20))), ('Cap. V, [62]–[63]: Sb 7', seg(par(62), linha(r'^CHAPITRE VI\s*$'))),
        ('Cap. VIII, [90]–[92], [94], [96]–[97], [100]: os efeitos da Sabedoria na alma (Sb 7)', pars(90, 91, 92, 94, 96, 97, 100))],
    8: [('Cap. V, [52]–[61]: a excelência da Sabedoria (Sb 8, comentado versículo por versículo)', seg(linha(r'^CHAPITRE V\s*$'), par(62))),
        ('Cap. VIII, [93], [98]–[99]: ciência, doçura e virtudes (Sb 8)', pars(93, 98, 99)), ('Cap. XV, [183]: Salomão desejou a Sabedoria (Sb 8)', seg(par(183), par(184)))],
    9: [('Cap. III, [35]–[36]: a criação do homem (Sb 9,2)', seg(par(35), par(37))), ('Cap. XV–XVI, [184]–[193]: a oração contínua e a oração de Salomão (Sb 9)', seg(par(184), par(194)))],
    10: [('Cap. IV, [47]–[51]: a Sabedoria na história (Sb 10 traduzido)', seg(par(47), linha(r'^CHAPITRE V\s*$'))), ('Cap. VI, [72]: os que desprezam a Sabedoria (Sb 10,8)', seg(par(72), par(73))),
         ('Cap. VIII, [95]: a Sabedoria abre a boca dos mudos (Sb 10,21)', pars(95))],
    11: [('Cap. VIII, [101]–[103]: Suso e a cruz, dada com número, peso e medida (Sb 11,21)', pars(101, 102, 103))],
}
for c, ps in M_CORTES.items():
    corpo = '\n\n'.join(f'**[{r}]**\n\n{t}' for r, t in ps)
    C.gravar(c, 'montfort-amour-de-la-sagesse-eternelle', f'São Luís Maria Grignion de Montfort: L’Amour de la Sagesse éternelle sobre Sabedoria {c}',
             {'Autor': 'São Luís Maria Grignion de Montfort (1673–1716)', 'Obra': 'L’Amour de la Sagesse éternelle', 'Passagem': '; '.join(r for r, _ in ps), 'Edição': 'PDF francês de montfort.org (Œuvres complètes)',
              'Fonte': URL_M, 'Cobre': f'os parágrafos sobre Sb {c} (atribuição dos parágrafos ao capítulo bíblico feita por nós)', 'Oriental': 'não', 'Língua': 'fr'}, corpo,
             nota='Texto extraído do PDF (notas e quebras de linha como estão).')
    print('montfort', c, len(corpo), C.cap_vg(corpo, palavras=None))
M.registrar('sb-mod-santos:montfort', 'Montfort, L’Amour de la Sagesse éternelle', M_CORTES, 'cortado por parágrafos; capítulos VII, IX–XIV e XVI–XVII (Sabedoria encarnada, cruz, Maria) só citam versículos soltos e não foram repartidos')

# ---------- os demais
FR = [(6, r'[Ss]i (quelqu.un|une âme) est tout petit|miséricorde est accordée aux petits|aux petits (que la|la) miséricorde|al pequeño se (le )?concede misericordia|al piccolo (si )?concede misericordia'),
      (4, r'[Ee]nlevé de peur que la malice|[Cc]onsommé en peu de temps|[Aa]rrebatado para que la malicia'), (3, r'comme l.or dans la fournaise|como (el )?oro en el crisol'),
      (8, r'atteint (d.une|depuis une) extrémité|[Aa]lcanza (con fortaleza )?de (un )?fin a (otro )?fin|arriva da un.estremità'), (11, r'[Vv]ous (n.avez|ne haïssez) rien (haï )?de (tout )?ce que vous avez (fait|créé)')]
FR = [(c, re.compile(r.replace(' ', r'\s+'), re.I)) for c, r in FR]
achados = collections.defaultdict(list)


def janela(t, i, j, antes=1100, depois=1200):
    a = max(0, i - antes); b = min(len(t), j + depois)
    k = t.find('\n', a, i); a = k + 1 if k >= 0 else a
    k = t.rfind('\n', j, b); b = k if k > j else b
    return a, b


def varrer(autor, obra, fonte, t):
    t = re.sub(r'[ \t]+', ' ', t)
    hits = [(0, c, i, j, cit) for c, v, i, j, cit in M.citacoes(t)]
    low = t.lower()
    for c, v, r in M.FRASES:
        hits += [(1, c, m.start(), m.end(), m.group(0)) for m in r.finditer(low)]
    for c, r in FR:
        hits += [(1, c, m.start(), m.end(), m.group(0)) for m in r.finditer(t)]
    vistos = collections.defaultdict(list)
    for pri, c, i, j, cit in sorted(hits):
        a, b = janela(t, i, j)
        if any(not (b < x or a > y) for x, y in vistos[c]):
            continue
        vistos[c].append((a, b))
        achados[(autor, c)].append((pri, obra, fonte, ' '.join(cit.split()), t[a:b].strip()))


def ht(p):
    b = C.ler(p)
    if '"content_one"' in b:
        out = []
        for m in re.finditer(r'"(content_one|content_two)"\s*:\s*"((?:[^"\\]|\\.)*)"', b, re.S):
            try:
                out.append(json.loads(f'"{m.group(2)}"', strict=False))
            except ValueError:
                out.append(m.group(2))
        b = '\n'.join(out)
    else:
        m = re.search(r'(?is)<main\b.*?</main>|<article\b.*?</article>', b)
        b = re.sub(r'(?is)<(script|style|nav|footer|header|head)\b.*?</\1>', ' ', m.group(0) if m else b)
    b = re.sub(r'(?i)<(br|/p|p|/h\d|h\d)\b[^>]*>', '\n', b)
    b = html.unescape(re.sub(r'<[^>]+>', ' ', b))
    return re.sub(r'\n\s*\n+', '\n\n', re.sub(r'[\xa0 \t]+', ' ', b)).strip()


falta = []
# Suso: notas «Sapient. N, v» no pé da página; volta à chamada (n) no texto
S = C.ler(os.path.join(D, 'suso-strange.txt'))
URL_S = 'https://archive.org/details/HorologiumSapientiaeStrange'
vist = collections.defaultdict(int)
for c, v, i, j, cit in M.citacoes(S):
    nums = re.findall(r'\((\d{1,2})\)', S[max(0, i - 300):i])
    k = S.rfind(f'({nums[-1]})', max(0, i - 4500), i - 310) if nums else -1
    p = k if k >= 0 else max(0, i - 1000)
    a, b = max(0, p - 1100), min(len(S), p + 900)
    if a < vist[c]:
        continue
    vist[c] = b
    nota = ' '.join(S[max(0, i - 60):j + 20].split())
    achados[('suso', c)].append((0, 'Horologium Sapientiae (ed. J. Strange)', URL_S, cit, f'[…] {S[a:b].strip()} […]\n\n(nota: {nota})'))
p = os.path.join(CA, 'eclesiastes', 'modernos', 'santos', 'cruz.doc')
varrer('joao-da-cruz', 'Obras completas (ES)', 'https://documentacatholicaomnia.eu/03d/1542-1591,_Ioannes_a_Cruce,_Opera_Omnia,_ES.doc', open(p, 'rb').read().decode('cp1252', 'replace').replace('\r', '\n').replace('\xad', ''))
for f in sorted(glob.glob(os.path.join(CA, 'numeros20-modernos', 'teresa', '*.txt'))):
    t = C.ler(f)
    if t.count('\ufffd') > 50:
        t = C.ler(f, 'cp1252')
    varrer('teresa', os.path.basename(f).replace("'Avila,_", '').replace('_', ' ')[:-4], 'https://documentacatholicaomnia.eu/03d/ (Santa Teresa, ES)', t)
for f in sorted(glob.glob(os.path.join(CA, 'levitico26-27', 'modernos', 'sales', '*.txt'))):
    n = re.search(r'fr(\d\d)fran', f).group(1)
    t = C.ler(f)
    if 'Internet Archive: Error' in t[:600]:
        falta.append(f'Sales, Annecy t. {int(n)}'); continue
    varrer('sales', ('Traité de l’amour de Dieu' if n in ('04', '05') else 'Œuvres') + f', éd. d’Annecy t. {int(n)}', f'https://archive.org/details/oeuvresdesaintfr{n}fran', t)
ts = [('Manuscrito A', 'https://archives.carmeldelisieux.fr/archive/manuscrit-a/', os.path.join(CA, 'genesis', 'modernos', 'teresinha', 'msa.html')),
      ('Manuscrito B', 'https://archives.carmeldelisieux.fr/archive/manuscrit-b/', os.path.join(CA, 'cantico', 'modernos', 'santos', 'ter-msb.html')),
      ('Manuscrito C', 'https://archives.carmeldelisieux.fr/archive/manuscrit-c/', os.path.join(CA, 'cantico', 'modernos', 'santos', 'ter-msc.html'))]
urls = {}
for f in glob.glob(os.path.join(CA, 'cantico', 'modernos', 'santos', 'ter-idx-*.html')):
    for u in re.findall(r'href="(https://archives\.carmeldelisieux\.fr/(?:archive|correspondance)/[^"#?]*)"', C.ler(f)):
        urls[u.rstrip('/').rsplit('/', 1)[1][:90]] = u
for f in sorted(glob.glob(os.path.join(CA, 'cantico', 'modernos', 'santos', 'teresinha', '*.html'))):
    n = os.path.basename(f)[:-5]
    ts.append((n, urls.get(n, 'https://archives.carmeldelisieux.fr/'), f))
for nome, u, f in ts:
    if os.path.exists(f):
        varrer('teresinha', nome, u, ht(f))
    else:
        falta.append(nome)
for f in sorted(glob.glob(os.path.join(CA, 'numeros20-modernos', 'bossuet', '*.txt'))):
    idn = os.path.basename(f).replace('_djvu.txt', '')
    varrer('bossuet', f'Œuvres oratoires (Lebarq), {idn[-6:-4]}', f'https://archive.org/details/{idn}', C.ler(f))
for f, obra, fonte in (('eclesiastes/modernos/santos/afonso-apparecchio.txt', 'Apparecchio alla morte (OCR ruim)', 'https://archive.org/details/bub_gb_mkFRgUqNnToC'), ('2cr16-20/modernos/afonso-it.txt', 'Del gran mezzo della preghiera', 'cache 2cr16-20 (IntraText)'),
                       ('2samuel16-20/modernos/afonso-unif.txt', 'Uniformità alla volontà di Dio', 'cache 2samuel16-20'), ('deuteronomio/dt3-modernos/afonso.txt', 'obra em cache dt3 (ver o PDF)', 'cache deuteronomio/dt3-modernos/afonso.pdf')):
    p = os.path.join(CA, f)
    if os.path.exists(p):
        varrer('afonso', obra, fonte, C.ler(p))

AUT = {'suso': ('Beato Henrique Suso (c. 1295–1366)', 'la', 12), 'joao-da-cruz': ('São João da Cruz (1542–1591)', 'es', 12), 'teresa': ('Santa Teresa de Jesus (1515–1582)', 'es', 8), 'sales': ('São Francisco de Sales (1567–1622)', 'fr', 14),
       'teresinha': ('Santa Teresa do Menino Jesus (1873–1897)', 'fr', 8), 'afonso': ('Santo Afonso Maria de Ligório (1696–1787)', 'it', 10), 'bossuet': ('Jacques-Bénigne Bossuet (1627–1704; não é santo)', 'fr', 8)}
for aut, (nome, ling, teto) in AUT.items():
    caps = {}
    for c in C.CAPS:
        todos = sorted(achados.get((aut, c), []), key=lambda x: x[0])
        if not todos:
            C.ausente(c, 'mod-santos', f'{nome}: nada sobre Sb {c} nos textos varridos (só parte das obras; citação ou frase célebre).')
            continue
        por, it, resto = collections.Counter(), [], []
        for x in todos:
            if len(it) < teto and por[x[1]] < (teto if aut in ('suso', 'joao-da-cruz') else max(3, teto // 2)):
                it.append(x); por[x[1]] += 1
            else:
                resto.append(x)
        caps[c] = len(it)
        C.gravar(c, f'{aut}-passagens-sobre-sabedoria', f'{nome}: passagens sobre Sabedoria {c}',
                 {'Autor': nome, 'Obra': '; '.join(sorted({x[1] for x in it})), 'Passagem': f'Sb {c}; {len(it)} trecho(s)', 'Edição': 'ver o rótulo de cada trecho (OCR ou texto digital)',
                  'Fonte': ' ; '.join(sorted({x[2] for x in it})), 'Cobre': f'só as janelas em volta das citações de Sb {c} (corte APROXIMADO)', 'Oriental': 'não', 'Língua': ling},
                 '\n\n'.join(f'**[{o}; achado por «{cit}»] — {fo}**\n\n{tx}' for _, o, fo, cit, tx in it),
                 nota='Corte APROXIMADO por janela; OCR não corrigido. O número citado foi lido da obra: conferir o versículo.' + (' Edição moderna: citação curta.' if aut == 'teresinha' else ''))
        for x in resto[:8]:
            C.pista(c, 'mod-santos', f'{nome}, {x[1]}: «{x[3]}» — {x[2]}')
        if len(resto) > 8:
            C.pista(c, 'mod-santos', f'{nome}: mais {len(resto) - 8} trecho(s) sobre Sb {c} fora do teto.')
    M.registrar(f'sb-mod-santos:{aut}', nome, caps, f'trechos por cap {caps}; janelas, corte aproximado')
    print(aut, caps)
C.gravar_extras('mod-santos')
C.finalizar()
print('falta', falta)
