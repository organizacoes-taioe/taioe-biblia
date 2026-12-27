"""Papas e Magistério (citação curta), Catecismo, liturgia e São Josemaria sobre a Sabedoria.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/sb-mod-igreja.py

Baixa só a catequese de 29-1-2003 (Sb 9), se faltar; o resto é do cache (Dei Filius, Fides et ratio, Spe salvi e demais
documentos, cic/, tabelas de Felix Just, escriva/).
"""
import collections, glob, html, importlib.util, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _sabedoria_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'sb-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
CA = os.path.join(C.RAIZ, 'cache')


def limpo(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'(?i)<br\s*/?>', ' ', h)))).strip()


def decod(p):
    b = open(p, 'rb').read()
    h = b.decode('utf-8', 'replace')
    return b.decode('latin-1') if h.count('\ufffd') > 30 else h


# ---------- Papas e Magistério
JP = 'https://www.vatican.va/content/john-paul-ii/pt/audiences/2003/documents/hf_jp-ii_aud_20030129.html'
pjp = C.baixar(JP, 'modernos/papas/jp2_20030129.html', minimo=5000, tentativas=2, timeout=40)
REF = r'(?<![\wÀ-ÿ])(?:Sb|Sab|Sap|Sg|Wis|Sabedoria|Sapienza|Sagesse)\.?\s*(\d{1,2})\s*[,.:]\s*(\d{1,2}(?:\s*[-–]\s*\d{1,2})?)'
REF = re.compile(REF)
B16 = 'https://www.vatican.va/content/benedict-xvi/pt/audiences/2010/documents/hf_ben-xvi_aud_20100324.html'
C.baixar(B16, 'modernos/papas/b16_20100324.html', minimo=5000, tentativas=2, timeout=40)
achados = collections.defaultdict(list)
vistos = set()


def por_par(c, tit, u, p, chave=None):
    k = (c, chave or p[:150])
    if k not in vistos:
        vistos.add(k)
        achados[c].append((tit, u, p[:1600]))


# Vaticano I: Sb 8,1 é citado em latim; Sb 13 não é citado (DF 2 argumenta com Rm 1,20), mas é o lugar clássico junto
T = C.ler(os.path.join(CA, 'genesis', 'modernos', 'vat', 'dei-filius.txt')).split('\n')
U_DF = 'https://www.vatican.va/content/pius-ix/la/documents/constitutio-dogmatica-dei-filius-24-aprilis-1870.html'
for p in T:
    if 'attingens a fine' in p:
        por_par(8, 'Concílio Vaticano I, Dei Filius 1 (cita Sb 8,1)', U_DF, p)
    if 'humanae rationis lumine e rebus creatis' in p:
        por_par(13, 'Concílio Vaticano I, Dei Filius 2 (conhecimento natural de Deus; o texto cita Rm 1,20, não Sb 13,1-9: paralelo doutrinal)', U_DF, p)
fontes = [pjp] + sorted(glob.glob(os.path.join(CA, '*', 'modernos', 'papas', '*'))) + sorted(glob.glob(os.path.join(CA, '*', 'modernos*', 'vat', '**', '*.htm*'), recursive=True))
fontes = list(dict.fromkeys(fontes))
lidos = 0
for f in fontes:
    if os.path.isdir(f) or 'html' not in f or 'dei-filius' in f or re.search(r'(^|/)cic-', f) or (f != pjp and os.path.basename(f) == os.path.basename(pjp)):
        continue
    h = re.sub(r'(?is)<(script|style|head|nav|header|footer)\b(?![^>]*/>).*?</\1>', ' ', decod(f)) if f == pjp else decod(f)
    if not REF.search(html.unescape(re.sub(r'<[^>]+>', '', h))):
        continue
    lidos += 1
    tit = limpo(' '.join(re.findall(r'(?is)<title>(.*?)</title>', h)[:1])) or os.path.basename(f)
    m = re.search(r'<link rel="canonical" href="([^"]+)"', h)
    u = JP if f == pjp else m.group(1) if m else 'cache/' + os.path.relpath(f, CA)
    ps = [limpo(p) for p in re.findall(r'(?is)<p[^>]*>(.*?)</p>', h)]
    notas = {}
    for p in ps:
        m = re.match(r'^\[?\(?(\d+)\)?\]?', p)
        if m and len(p) < 400 and REF.search(p):
            notas[m.group(1)] = p
    if f == pjp:
        corpo = '\n\n'.join(p for p in ps if len(p) > 60 and not re.search(r'openMenu|Santa Sé Magisterium|const ', p))
        achados[9].insert(0, ('São João Paulo II, audiência geral de 29-1-2003 (cântico Sb 9,1-6.9-11)', JP, corpo[:4500]))
        continue
    for p in ps:
        if len(p) < 60 or re.match(r'^\[\d+\]', p):
            continue
        refs = [(int(m.group(1)), m.group(0)) for m in REF.finditer(p)]
        for k in re.findall(r'\[(\d+)\]', p):
            if k in notas:
                refs += [(int(m.group(1)), m.group(0) + ' [nota]') for m in REF.finditer(notas[k])]
        for c, r in refs:
            if 1 <= c <= 19:
                por_par(c, f'{tit} ({r})', u, p)
fer = os.path.join(CA, 'proverbios', 'modernos', 'papas', 'yclicals-documents-hf-jp-ii-enc-14091998-fides-et-ratio-html')
ps = [limpo(p) for p in re.findall(r'(?is)<p[^>]*>(.*?)</p>', decod(fer))]
ini = {n: next((i for i, p in enumerate(ps) if re.match(rf'^{n}\.\s', p) and len(p) > 200), None) for n in (16, 17, 18, 19, 20)}
if all(v is not None for v in ini.values()):
    for c, ns in ((9, (16,)), (7, (16, 17, 18, 19)), (13, (19,))):
        corpo = '\n\n'.join('\n\n'.join(p for p in ps[ini[n]:ini[n + 1]] if p) for n in ns)
        C.gravar(c, 'papas-fides-et-ratio-16-19', f'São João Paulo II, Fides et ratio {ns[0]}' + (f'–{ns[-1]}' if len(ns) > 1 else '') + f' (Sabedoria {c})',
                 {'Autor': 'São João Paulo II', 'Obra': 'Fides et ratio (1998)', 'Passagem': 'n. ' + ', '.join(map(str, ns)), 'Edição': 'vatican.va (português europeu)',
                  'Fonte': 'https://www.vatican.va/content/john-paul-ii/pt/encyclicals/documents/hf_jp-ii_enc_14091998_fides-et-ratio.html', 'Cobre': 'os números inteiros (direitos da LEV: citação curta)', 'Oriental': 'não', 'Língua': 'pt'},
                 corpo, nota='Direitos autorais (LEV): só citação curta.')
else:
    print('FeR não recortada', ini)
for c in C.CAPS:
    if not achados[c]:
        C.ausente(c, 'mod-papas', f'Papas: nenhum parágrafo sobre Sb {c} nos documentos em cache (não é varredura completa do magistério).')
        continue
    por, partes, us = collections.Counter(), [], set()
    ordem = sorted(achados[c], key=lambda x: (not re.search(r'Vaticano I|29-1-2003|[Ff]ides|Spe|Fé e', x[0]), '/pt/' not in x[1], x[1]))
    for tit, u, p in ordem:
        por[u] += 1
        if por[u] <= 4 and len(partes) < 12:
            partes.append(f'**{tit}** — {u}\n\n«{p}»'); us.add(u)
        else:
            C.pista(c, 'mod-papas', f'{tit} — {u}')
    C.gravar(c, 'papas-sobre-sabedoria', f'Papas e Magistério: parágrafos sobre Sabedoria {c}',
             {'Autor': 'Concílio Vaticano I e Papas (ver cada trecho)', 'Obra': 'constituição, encíclicas, audiências', 'Passagem': f'Sb {c}; {len(partes)} trecho(s)', 'Edição': 'vatican.va',
              'Fonte': ' ; '.join(sorted(us))[:1500], 'Cobre': 'só parágrafos que citam o livro (citação curta)', 'Oriental': 'não', 'Língua': 'pt / la (Dei Filius) / outras'},
             '\n\n'.join(partes), nota='Direitos autorais (LEV): só citação curta.')
C.gravar_extras('mod-papas')
M.registrar('sb-mod-igreja:papas', 'Magistério e Papas', [c for c in C.CAPS if achados[c]], f'{lidos} documentos em cache citam o livro; catequeses de Bento XVI e Francisco não varridas em geral')
print('papas', {c: len(achados[c]) for c in C.CAPS})

# ---------- Catecismo (pt-PT)
CIC = 'https://www.vatican.va/archive/cathechism_po/index_new/'
txt = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(CA, '1reis', 'cic', '*_po.html'))):
    for p in re.findall(r'<p[^>]*>(.*?)</p>', open(f, 'rb').read().decode('latin-1'), re.S | re.I):
        t = limpo(p)
        for m in REF.finditer(t):
            c = int(m.group(1))
            if 1 <= c <= 19:
                num = re.match(r'^(\d{1,4})\.', t)
                txt[c].append((t[:220], m.group(0), os.path.basename(f), num.group(1) if num else None))
for c in C.CAPS:
    if not txt[c]:
        C.ausente(c, 'mod-catecismo', f'Catecismo: nenhuma citação «Sb {c}» nas páginas pt em cache (texto ou notas).')
    for t, ref, pg, num in dict.fromkeys(txt[c]):
        C.pista(c, 'mod-catecismo', f'Catecismo{" n.º " + num if num else ""} cita {ref} («{t}…») — {CIC}{pg}')
C.gravar_extras('mod-catecismo')
M.registrar('sb-mod-igreja:catecismo', 'Catecismo', [c for c in C.CAPS if txt[c]], 'só pistas (número ou nota)', arquivos=0)
print('cic', {c: len(txt[c]) for c in C.CAPS})

# ---------- Liturgia
L_DIR = os.path.join(CA, 'neemias', 'modernos', 'liturgia')
S_DIR = os.path.join(CA, '1reis', 'modernos', 'liturgia')
REFQ = re.compile(r'^(?:Wis|Wisdom|Sap)\b\.?\s*(\d.*)$')
V = C.vulgata()


def versos(ref):
    cap, out = None, []
    for seg in re.split(r'[;,+]|\band\b', ref):
        seg = seg.strip()
        m = re.match(r'^(?:(\d+):)?(\d+)[a-z]*(?:\s*[—–-]+\s*(?:(\d+):)?(\d+)[a-z]*)?', seg)
        if not m:
            continue
        cap = int(m.group(1)) if m.group(1) else cap
        a = int(m.group(2))
        if cap not in V:
            continue
        if m.group(3):
            c2 = int(m.group(3))
            out += [(cap, v) for v in sorted(V[cap]) if v >= a] + [(c2, v) for v in range(1, int(m.group(4)) + 1)]
            cap = c2
        else:
            out += [(cap, v) for v in range(a, int(m.group(4) or a) + 1)]
    return out


def tabela(p):
    for m in re.finditer(r'<tr[^>]*>(.*?)</tr>', C.ler(p), re.S | re.I):
        yield [limpo(x) for x in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', m.group(1), re.S | re.I)]


reg = collections.defaultdict(list)


def por(ref, rot):
    m = REFQ.match(ref)
    d = collections.OrderedDict()
    for c, v in versos(m.group(1)):
        if c in V and v in V[c]:
            d.setdefault(c, []).append(f'{c},{v} {V[c][v]}')
    for c, t in d.items():
        reg[c].append((rot, ref, t))


nomes = []
for d in (L_DIR, S_DIR):
    nomes += [p for p in glob.glob(os.path.join(d, 'Index*.htm*'))]
feitos = set()
for p in nomes:
    if os.path.basename(p) in feitos:
        continue
    feitos.add(os.path.basename(p))
    for r in tabela(p):
        for k, cel in enumerate(r):
            if REFQ.match(cel):
                por(cel, f'Lecionário ({os.path.basename(p)}): ' + ' | '.join(x for j, x in enumerate(r) if j != k))
                break
p = os.path.join(L_DIR, 'OfficeOfReadings-Biblical-Index.html')
Ls = [l.strip() for l in html.unescape(re.sub(r'<[^>]+>', '\n', C.ler(p))).split('\n') if l.strip()]
for i, l in enumerate(Ls):
    if REFQ.match(l) and i + 1 < len(Ls):
        por(l, f'Liturgia das Horas, Ofício das Leituras (tabela: {Ls[i - 1]} | {Ls[i + 1]})')
EXTRA = {9: 'Laudes do sábado da 3.ª semana do Saltério: cântico Sb 9,1-6.9-11', 18: 'Natal: antífona «Dum medium silentium» (Sb 18,14-15), 2.º domingo depois do Natal (Missal; conferir)', 16: 'Comunhão/Santíssimo Sacramento: «Panem de caelo praestitisti eis» (versículo depois do Tantum ergo, Sb 16,20)'}
for c in C.CAPS:
    if not reg[c] and c not in EXTRA:
        C.ausente(c, 'mod-liturgia', f'Liturgia: Sb {c} não aparece nas tabelas do Lecionário nem do Ofício (Felix Just, em cache).')
        continue
    corpo = '\n\n'.join(f'**{rot}: {ref}**\n\n' + '\n'.join(t) for rot, ref, t in reg[c]) or '(sem leitura nas tabelas)'
    if c in EXTRA:
        corpo += f'\n\n**Indicação (conferir): {EXTRA[c]}**'
    C.gravar(c, 'liturgia', f'Liturgia: onde Sb {c} é lido ou rezado',
             {'Autor': 'Liturgia da Igreja', 'Obra': 'Lecionário da Missa (1981) e Ofício das Leituras', 'Passagem': f'Sb {c}: {len(reg[c])} leitura(s)', 'Edição': 'tabelas de Felix Just, S.J.; texto latino: Nova Vulgata',
              'Fonte': 'https://catholic-resources.org/Lectionary/ (tabelas em cache) ; ' + C.URL_NV, 'Cobre': 'os versículos lidos (sub-versículos inteiros)', 'Oriental': 'não', 'Língua': 'la'},
             corpo, uso='só base litúrgica')
C.gravar_extras('mod-liturgia')
M.registrar('sb-mod-igreja:liturgia', 'Liturgia', [c for c in C.CAPS if reg[c] or c in EXTRA], f'tabelas {sorted(feitos)} + Ofício; Missal antigo e antífonas só indicadas')
print('lit', {c: len(reg[c]) for c in C.CAPS}, feitos)

# ---------- São Josemaria
base = os.path.join(CA, 'base', 'escriva')
P = json.load(open(os.path.join(base, 'pontos.json'), encoding='utf-8'))
cit = [x for x in json.load(open(os.path.join(base, 'citacoes.json'), encoding='utf-8')) if x['livro'] == 'sb']
achou = collections.defaultdict(dict)
for x in cit:
    achou[x['cap']].setdefault(x['p'], set()).update(x['versos'])
for c in C.CAPS:
    if not achou[c]:
        C.ausente(c, 'mod-escriva', f'São Josemaria: nenhum ponto do índice bíblico (escriva.org) cita Sb {c}.')
        continue
    partes = [f'**{P[i].get("rotulo")} (Sb {c},{",".join(map(str, sorted(vs)))}) — {P[i]["url"]}**\n\n' + '\n\n'.join(P[i].get('paragrafos', [])) for i, vs in sorted(achou[c].items())]
    C.gravar(c, 'escriva-pontos-que-citam-sabedoria', f'São Josemaria: pontos que citam Sabedoria {c}',
             {'Autor': 'São Josemaria Escrivá (1902–1975)', 'Obra': 'obras no escriva.org', 'Passagem': f'Sb {c}; {len(partes)} ponto(s)', 'Edição': 'escriva.org (espanhol)', 'Fonte': ' ; '.join(P[i]['url'] for i in sorted(achou[c])),
              'Cobre': 'pontos inteiros que citam o capítulo (direitos autorais: citação curta)', 'Oriental': 'não', 'Língua': 'es'},
             '\n\n'.join(partes), nota='Edição moderna com direitos autorais: citação curta.')
C.gravar_extras('mod-escriva')
M.registrar('sb-mod-igreja:escriva', 'São Josemaria', [c for c in C.CAPS if achou[c]], 'índice bíblico do escriva.org')
print('jm', {c: len(achou[c]) for c in C.CAPS if achou[c]})
C.finalizar()
