"""Papas (citação curta), Catecismo, liturgia e São Josemaria sobre o Cântico.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ct-mod-igreja.py

Baixa de vatican.va (uma vez) as três catequeses de 1984, Deus caritas est, Mulieris dignitatem e Amoris laetitia; o resto é do cache.
"""
import collections, glob, html, importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _cantico_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'ct-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
CA = os.path.join(C.RAIZ, 'cache')


def limpo(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'(?i)<br\s*/?>', ' ', h)))).strip()


def paragrafos(p, enc='utf-8'):
    b = open(p, 'rb').read().decode(enc, 'replace')
    return [limpo(x) for x in re.findall(r'<p\b[^>]*>(.*?)</p>', b, re.S | re.I)]


# «Ct 2, 8-14», «Cant 8,6»: numeração hebraica/NV nos documentos modernos
REF = re.compile(r'(?<![\wÀ-ÿ])(?:Ct|Cant|Cânt)\.?\s+([1-8])\s*[,:]\s*(\d{1,2})((?:\s*[-–]\s*\d{1,2})?)')

# ---------- Papas
V = 'https://www.vatican.va/content/'
DOCS = [('joao-paulo-ii-audiencia-19840523', 'São João Paulo II', 'Audiência geral de 23/05/1984 (teologia do corpo: o Cântico)', V + 'john-paul-ii/it/audiences/1984/documents/hf_jp-ii_aud_19840523.html', 'it', None),
        ('joao-paulo-ii-audiencia-19840530', 'São João Paulo II', 'Audiência geral de 30/05/1984 («irmã minha, esposa»)', V + 'john-paul-ii/it/audiences/1984/documents/hf_jp-ii_aud_19840530.html', 'it', None),
        ('joao-paulo-ii-audiencia-19840606', 'São João Paulo II', 'Audiência geral de 06/06/1984 (eros e ágape no Cântico)', V + 'john-paul-ii/it/audiences/1984/documents/hf_jp-ii_aud_19840606.html', 'it', None),
        ('bento-xvi-deus-caritas-est', 'Bento XVI', 'Deus caritas est (2005), nn. 6, 10, 17', V + 'benedict-xvi/pt/encyclicals/documents/hf_ben-xvi_enc_20051225_deus-caritas-est.html', 'pt', r'Cântico'),
        ('joao-paulo-ii-mulieris-dignitatem', 'São João Paulo II', 'Mulieris dignitatem (1988)', V + 'john-paul-ii/pt/apost_letters/1988/documents/hf_jp-ii_apl_19880815_mulieris-dignitatem.html', 'pt', r'Cântico'),
        ('francisco-amoris-laetitia', 'Francisco', 'Amoris laetitia (2016)', V + 'francesco/pt/apost_exhortations/documents/papa-francesco_esortazione-ap_20160319_amoris-laetitia.html', 'pt', r'Cântico dos')]
papas = collections.defaultdict(list)
falhas = []
for arq, autor, obra, url, ling, chave in DOCS:
    try:
        p = C.baixar(url, f'modernos/papas/{arq}.html', minimo=5000, tentativas=2, timeout=40)
    except Exception as e:  # noqa
        falhas.append(f'{obra}: {e}'); continue
    P = paragrafos(p)
    notas = {}  # nota de rodapé → referências ao Cântico
    for x in P:
        m = re.match(r'^\(?\[?(\d{1,3})[\])]\)?\.?\s', x)
        if m and REF.search(x) and len(x) < 600:
            notas[m.group(1)] = [(int(r.group(1)), r.group(0)) for r in REF.finditer(x)]
    for x in P:
        if len(x) < 80:
            continue
        refs = [(int(r.group(1)), r.group(0)) for r in REF.finditer(x)]
        for n in re.findall(r'\[(\d{1,3})\]|\((\d{1,3})\)', x):
            refs += notas.get(n[0] or n[1], [])
        if not refs and chave and re.search(chave, x):
            refs = [(None, 'menciona o Cântico')]
        if not refs:
            continue
        caps = collections.Counter(c for c, _ in refs if c)
        alvo = sorted(caps) or [1]
        corte = x if len(x) <= 500 else x[:500].rsplit(' ', 1)[0] + ' […]'
        for c in alvo:
            papas[(c, arq, autor, obra, url, ling)].append(f'«{corte}» ({", ".join(dict.fromkeys(r for k, r in refs if k in (c, None)))})')
for (c, arq, autor, obra, url, ling), L in sorted(papas.items()):
    C.gravar(c, arq, f'{autor}: {obra} (Ct {c})', {'Autor': autor, 'Obra': obra, 'Passagem': f'Ct {c}; {len(L)} trecho(s)', 'Edição': 'vatican.va (© Libreria Editrice Vaticana): citação curta', 'Fonte': url,
             'Cobre': f'só o começo (até 500 caracteres) dos parágrafos que citam Ct {c}', 'Oriental': 'não', 'Língua': ling}, '\n\n'.join(L[:8]),
             nota='Edição moderna: citação curta, com o endereço. Ler o texto inteiro no site.')
    for x in L[8:]:
        C.pista(c, 'mod-papas', f'{autor}, {obra}: {x[:200]}… — {url}')
caps = sorted({k[0] for k in papas})
M.registrar('ct-mod-igreja:papas', 'Papas (6 documentos)', caps, f'citações curtas; falhas: {falhas or "nenhuma"}', arquivos=len(papas))
for c in C.CAPS:
    if c not in caps:
        C.ausente(c, 'mod-papas', f'Catequeses de 1984, Deus caritas est, Mulieris dignitatem e Amoris laetitia: nada citando Ct {c}.')
    C.pista(c, 'mod-papas', 'Bento XVI, Verbum Domini e homilias; Francisco, outras falas sobre o Cântico: não varridos.')
C.gravar_extras('mod-papas')

# ---------- Catecismo
CIC = 'https://www.vatican.va/archive/cathechism_po/index_new/'
txt = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(CA, '1reis', 'cic', '*_po.html'))):
    for t in paragrafos(f, 'latin-1'):
        for m in REF.finditer(t):
            txt[int(m.group(1))].append((t[:200], m.group(0), os.path.basename(f)))
for c in C.CAPS:
    if not txt[c]:
        C.ausente(c, 'mod-catecismo', f'Catecismo: nenhuma citação «Ct {c}» nas páginas pt (texto ou notas).')
    for t, ref, pg in dict.fromkeys(txt[c]):
        C.pista(c, 'mod-catecismo', f'Catecismo da Igreja Católica cita {ref} («{t}…») — {CIC}{pg}')
C.gravar_extras('mod-catecismo')
M.registrar('ct-mod-igreja:catecismo', 'Catecismo', [c for c in C.CAPS if txt[c]], f'só pistas; {sum(map(len, txt.values()))} citações', arquivos=0)

# ---------- Liturgia
DO = glob.glob(os.path.join(CA, '*', 'do', 'divinum-officium-master', 'web', 'www'))[0]
antigo = collections.defaultdict(set)
for f in glob.glob(os.path.join(DO, '*', 'Latin', '**', '*.txt'), recursive=True):
    t = C.ler(f)
    if 'Cant' not in t:
        continue
    for m in re.finditer(r'^!\s*(?:Cant(?:ic)?|Cant)\.?\s+([1-8]):(\d+)((?:-\d+(?::\d+)?)?)', t, re.M):
        c, v = M.nosso(int(m.group(1)), int(m.group(2)))
        antigo[c].add((f'Vg {m.group(1)},{m.group(2)}{m.group(3)}', os.path.relpath(f, DO)))
FIXOS = [(2, 'Ct 2,8-14: leitura (alternativa a Sf 3,14-18a) da Missa de 21 de dezembro'), (3, 'Ct 3,1-4a: leitura (alternativa a 2Cor 5,14-17) da memória/festa de Santa Maria Madalena, 22 de julho'),
         (8, 'Ct 8,6-7: leitura do Comum das virgens e do Lecionário do matrimônio'), (2, 'Ct 2,8-10.14.16a; 8,6-7a: leitura do Lecionário do matrimônio')]
for c, x in FIXOS:
    C.pista(c, 'mod-liturgia', f'Lecionário atual (de memória do pedido e do uso corrente; conferir no Ordo lectionum): {x}')
for c in C.CAPS:
    it = sorted(antigo[c], key=lambda x: (x[1], x[0]))
    for ref, f in it[:25]:
        C.pista(c, 'mod-liturgia', f'Liturgia antiga (Divinum Officium): {ref} em web/www/{f} — https://github.com/DivinumOfficium/divinum-officium')
    if len(it) > 25:
        C.pista(c, 'mod-liturgia', f'Divinum Officium: mais {len(it) - 25} usos de Ct {c}.')
    if not it:
        C.ausente(c, 'mod-liturgia', f'Divinum Officium (latim): nenhuma referência «!Cant {c}» (antífonas sem referência não contam).')
C.gravar_extras('mod-liturgia')
M.registrar('ct-mod-igreja:liturgia', 'Liturgia (Divinum Officium + Lecionário)', [c for c in C.CAPS if antigo[c]], f'só pistas; {sum(map(len, antigo.values()))} usos no rito antigo', arquivos=0)

# ---------- São Josemaria
spec = importlib.util.spec_from_file_location('mod_escriva', os.path.join(AQUI, 'mod-escriva.py'))
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
E.PASTA['ct'] = 'cantico'; E.ABREV['ct'] = 'Ct'
_, cits = E.carrega()
caps = sorted({g['cap'] for g in E.juntar(cits) if g['livro'] == 'ct'})
E.pistas([('cantico', c) for c in caps])
for c in C.CAPS:
    if c not in caps:
        C.ausente(c, 'mod-escriva', 'São Josemaria Escrivá: nenhum ponto do escriva.org cita este capítulo.')
C.gravar_extras('mod-escriva')
M.registrar('ct-mod-igreja:escriva', 'São Josemaria Escrivá (escriva.org)', caps, 'pontos inteiros em _pistas-escriva.md', arquivos=len(caps))
print('papas', {c: sum(len(v) for k, v in papas.items() if k[0] == c) for c in caps}, 'cic', {c: len(txt[c]) for c in C.CAPS}, 'lit', {c: len(antigo[c]) for c in C.CAPS}, 'escriva', caps, falhas)
