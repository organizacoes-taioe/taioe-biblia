"""Catecismo, liturgia e São Josemaria sobre o Eclesiastes (tudo do cache).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ec-mod-igreja.py
"""
import glob, html, importlib.util, json, os, re, sys, collections
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _eclesiastes_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'ec-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
CA = os.path.join(C.RAIZ, 'cache')


def limpo(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'(?i)<br\s*/?>', ' ', h)))).strip()


# ---------- Catecismo (pt-PT)
CIC = 'https://www.vatican.va/archive/cathechism_po/index_new/'
QOH = re.compile(r'\b(?:Ecl|Qo|Coe|Qoh)\s+(\d{1,2})\s*[,.]\s*(\d+(?:\s*[-–]\s*\d+)?)')
txt = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(CA, '1reis', 'cic', '*_po.html'))):
    b = open(f, 'rb').read()
    for p in re.findall(r'<p[^>]*>(.*?)</p>', b.decode('latin-1'), re.S | re.I):
        t = limpo(p)
        for m in QOH.finditer(t):
            c = int(m.group(1))
            if 1 <= c <= 12:
                txt[c].append((t[:170] if len(t) > 400 else t, m.group(0), os.path.basename(f)))
for c in C.CAPS:
    if not txt[c]:
        C.ausente(c, 'mod-catecismo', f'Catecismo: nenhuma citação «Ecl {c}» nas páginas pt (texto ou notas).')
    for t, ref, pg in dict.fromkeys(txt[c]):
        C.pista(c, 'mod-catecismo', f'Catecismo da Igreja Católica cita {ref} («{t[:200]}…») — {CIC}{pg}')
C.gravar_extras('mod-catecismo')
M.registrar('ec-mod-igreja:catecismo', 'Catecismo', [c for c in C.CAPS if txt[c]], 'só pistas (número/nota)', arquivos=0)

# ---------- Liturgia
L_DIR = os.path.join(CA, 'neemias', 'modernos', 'liturgia')
S_DIR = os.path.join(CA, '1reis', 'modernos', 'liturgia')
REFQ = re.compile(r'^(?:Eccl|Eccles|Qo|Qoh)\b\.?\s*(.*)$')
V = C.vulgata()


def versos(ref):
    cap, out = None, []
    for seg in re.split(r'[;,+]', ref):
        seg = seg.strip()
        m = re.match(r'^(?:(\d+):)?(\d+)[a-z]*(?:\s*[—–-]+\s*(?:(\d+):)?(\d+)[a-z]*)?$', seg)
        if not m:
            continue
        cap = int(m.group(1)) if m.group(1) else cap
        a = int(m.group(2))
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


fontes = []
for nome in ('Index-Weekdays.htm', 'Index-Sundays.htm'):
    p = next(x for x in (os.path.join(L_DIR, nome), os.path.join(S_DIR, nome)) if os.path.exists(x))
    for r in tabela(p):
        if r and REFQ.match(r[0]):
            por(r[0], 'Lecionário da Missa (1981): ' + ' | '.join(r[1:]))
p = os.path.join(L_DIR, 'OfficeOfReadings-Biblical-Index.html')
Ls = [l.strip() for l in html.unescape(re.sub(r'<[^>]+>', '\n', C.ler(p))).split('\n') if l.strip()]
for i, l in enumerate(Ls):
    if REFQ.match(l) and re.match(r'^(Eccl|Eccles|Qo)\w*\.? \d', l) and i + 1 < len(Ls):
        por(l, f'Liturgia das Horas, Ofício das Leituras (tabela: {Ls[i - 1]} | {Ls[i + 1]})')
EXTRA = {1: '18.º domingo do Tempo Comum, ano C: Ecl 1,2; 2,21-23 (com Lc 12,13-21)', 2: '18.º domingo do Tempo Comum, ano C: Ecl 1,2; 2,21-23'}
for c in C.CAPS:
    if not reg[c]:
        C.ausente(c, 'mod-liturgia', f'Liturgia: Ecl {c} não aparece nas tabelas do Lecionário de 1981 nem do Ofício (Felix Just, em cache).')
        continue
    corpo = '\n\n'.join(f'**{rot}: {ref}**\n\n' + '\n'.join(t) for rot, ref, t in reg[c])
    if c in EXTRA:
        corpo += f'\n\n**Indicação (conferir): {EXTRA[c]}**'
    C.gravar(c, 'liturgia', f'Liturgia: onde Ecl {c} é lido (Missa e Ofício das Leituras)',
             {'Autor': 'Liturgia da Igreja', 'Obra': 'Lecionário da Missa (1981) e Ofício das Leituras', 'Passagem': f'Ecl {c}: {len(reg[c])} leitura(s)', 'Edição': 'tabelas de Felix Just, S.J.; texto latino: Nova Vulgata',
              'Fonte': 'https://catholic-resources.org/Lectionary/Index-Weekdays.htm ; …/Index-Sundays.htm ; …/OfficeOfReadings-Biblical-Index.html ; ' + C.URL_NV, 'Cobre': 'os versículos lidos (sub-versículos inteiros)', 'Oriental': 'não', 'Língua': 'la'},
             corpo, uso='só base litúrgica')
C.gravar_extras('mod-liturgia')
M.registrar('ec-mod-igreja:liturgia', 'Liturgia', [c for c in C.CAPS if reg[c]], 'Lecionário 1981 e Ofício (tabelas de Felix Just); salmos responsoriais e Missal antigo não vistos')

# ---------- São Josemaria
base = os.path.join(CA, 'base', 'escriva')
P = json.load(open(os.path.join(base, 'pontos.json'), encoding='utf-8'))
cit = [x for x in json.load(open(os.path.join(base, 'citacoes.json'), encoding='utf-8')) if x['livro'] in ('ecl', 'ec', 'qo')]
achou = collections.defaultdict(dict)
for x in cit:
    achou[x['cap']].setdefault(x['p'], set()).update(x['versos'])
for i, pt in enumerate(P):
    t = ' '.join(pt.get('paragrafos', []))
    for m in re.finditer(r'(?<![\w])(?:Qo|Eccle|Eccl|Ecclesiast[eé]s)\.?\s+([IVX]+|\d{1,2})\s*,\s*(\d+)', t):
        c = int(m.group(1)) if m.group(1).isdigit() else C.romano(m.group(1))
        if 1 <= c <= 12:
            achou[c].setdefault(i, set()).add(int(m.group(2)))
for c in C.CAPS:
    if not achou[c]:
        C.ausente(c, 'mod-escriva', f'São Josemaria: nenhum ponto do índice bíblico (escriva.org) cita Ecl {c}.')
        continue
    partes = []
    for i, vs in sorted(achou[c].items()):
        pt = P[i]
        ps = pt.get('paragrafos', [])
        partes.append(f'**{pt.get("rotulo")} (Ecl {c},{",".join(map(str, sorted(vs)))}) — {pt["url"]}**\n\n' + '\n\n'.join(ps))
    C.gravar(c, 'escriva-pontos-que-citam-eclesiastes', f'São Josemaria: pontos que citam Eclesiastes {c}',
             {'Autor': 'São Josemaria Escrivá (1902–1975)', 'Obra': 'obras no escriva.org', 'Passagem': f'Ecl {c}; {len(partes)} ponto(s)', 'Edição': 'escriva.org (espanhol)', 'Fonte': ' ; '.join(P[i]['url'] for i in sorted(achou[c])),
              'Cobre': 'pontos inteiros que citam o capítulo (direitos autorais: citação curta)', 'Oriental': 'não', 'Língua': 'es'},
             '\n\n'.join(partes), nota='Edição moderna com direitos autorais: citação curta.')
C.gravar_extras('mod-escriva')
M.registrar('ec-mod-igreja:escriva', 'São Josemaria', [c for c in C.CAPS if achou[c]], 'índice bíblico do escriva.org; «p» é o índice em pontos.json')
C.finalizar() if False else None
print('cic', {c: len(txt[c]) for c in C.CAPS}); print('lit', {c: len(reg[c]) for c in C.CAPS}); print('jm', {c: list(achou[c]) for c in C.CAPS})
print([P[x['p']]['url'] for x in cit][:8])
