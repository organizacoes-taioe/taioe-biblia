"""Papas sobre o Eclesiastes: catequeses e documentos (vatican.va). Citação curta (direitos da LEV).

    python3 -I -X utf8 pesquisa/ferramentas/base/ec-mod-papas.py

Baixa os índices das audiências (Francisco 2022, velhice) e as audiências cujo texto cita o Eclesiastes; varre também os
documentos papais em cache. Guarda só os parágrafos que citam o livro.
"""
import concurrent.futures as F, glob, html, importlib.util, os, re, sys, urllib.request, collections
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _eclesiastes_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'ec-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
D = os.path.join(C.CACHE, 'modernos', 'papas')
os.makedirs(D, exist_ok=True)
B = 'https://www.vatican.va'


def pegar(url, nome):
    p = os.path.join(D, nome)
    if not os.path.exists(p):
        try:
            d = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': C.UA}), timeout=30).read()
            open(p, 'wb').write(d)
        except Exception as e:  # noqa
            return url, None
    return url, p


urls = {}
# Francisco, audiências de 2022 (fev.–ago.: velhice)
for data in ('20220223 20220302 20220316 20220323 20220330 20220420 20220427 20220504 20220511 20220518 20220525 20220601 20220608 20220615 20220622 20220810 20220817 20220824').split():
    urls[f'f{data}.html'] = f'{B}/content/francesco/pt/audiences/2022/documents/{data}-udienza-generale.html'
# outros lugares conhecidos onde o livro é citado
for data in ('20031001',):
    pass
with F.ThreadPoolExecutor(6) as ex:
    res = list(ex.map(lambda x: pegar(x[1], x[0]), urls.items()))
falhou = [u for u, p in res if not p]
arqs = {p: u for u, p in res if p}
for f in glob.glob(os.path.join(C.RAIZ, 'cache', '*', 'modernos', 'papas', '*')) + glob.glob(os.path.join(C.RAIZ, 'cache', 'numeros24-modernos', 'papas', '*')):
    if f.endswith(('.html', '-html')):
        arqs.setdefault(f, 'cache ' + os.path.relpath(f, C.RAIZ))
CIT = re.compile(r'(?<!Storia )(?<!Hist\. )(?<![\wÀ-ÿ])(?:Ecl|Qo|Qoh|Coel|Ecle|Eccle|Eccl)\.?\s+(\d{1,2})(?:\s*[,.:]\s*(\d{1,2}))?')
NOME = re.compile(r'Coélet|Qoél|Qohél|Coelet|Qoèlet|Qohelet|Livro do Eclesiastes|[Vv]aidade das vaidades|[Vv]anità delle vanità')


def limpo(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', h))).strip()


achados = collections.defaultdict(list)
vistos, sem = set(), []
for f, u in sorted(arqs.items()):
    b = open(f, 'rb').read()
    h = b.decode('utf-8', 'replace')
    if h.count('\ufffd') > 30:
        h = b.decode('latin-1')
    tit = limpo(' '.join(re.findall(r'(?is)<title>(.*?)</title>', h)[:1]))
    if u.startswith('cache'):
        c = re.search(r'<link rel="canonical" href="([^"]+)"', h)
        u = c.group(1) if c else u
    ps = [limpo(p) for p in re.findall(r'(?is)<p[^>]*>(.*?)</p>', h)]
    # notas de rodapé: casar «[n]» das citações com o parágrafo do texto
    notas = {}
    for p in ps:
        m = re.match(r'^\[(\d+)\]', p)
        if m and CIT.search(p) and len(p) < 500:
            notas[m.group(1)] = p
    tem = False
    geral = [int(m.group(1)) for p in ps for m in CIT.finditer(p)]
    principal = collections.Counter(c for c in geral if 1 <= c <= 12).most_common(1)
    for p in ps:
        if re.match(r'^\[\d+\]', p) or len(p) < 40:
            continue
        caps = {int(m.group(1)) for m in CIT.finditer(p)}
        for k in re.findall(r'\[(\d+)\]', p):
            if k in notas:
                caps |= {int(m.group(1)) for m in CIT.finditer(notas[k])}
        if not caps and NOME.search(p):
            caps = {principal[0][0] if principal else 1}
        for c in caps:
            if 1 <= c <= 12 and (c, p[:200]) not in vistos:
                vistos.add((c, p[:200])); tem = True
                achados[c].append((tit, u, p[:900]))
    if not tem and f.startswith(D):
        sem.append(u)
for c in C.CAPS:
    if not achados[c]:
        C.ausente(c, 'mod-papas', f'Papas: nenhum parágrafo sobre Ecl {c} nas catequeses de 2022 nem nos documentos em cache (não é varredura completa do magistério).')
        continue
    por, partes = collections.Counter(), []
    for tit, u, p in achados[c]:
        por[u] += 1
        if por[u] <= 5:
            partes.append(f'**{tit}** — {u}\n\n«{p}»')
    C.gravar(c, 'papas-sobre-eclesiastes', f'Papas: catequeses e documentos sobre Eclesiastes {c}',
             {'Autor': 'São João Paulo II, Bento XVI, Francisco, Leão XIV (ver cada trecho)', 'Obra': 'audiências e documentos', 'Passagem': f'Ecl {c}; {len(partes)} parágrafo(s)', 'Edição': 'vatican.va (português; alguns em outra língua)',
              'Fonte': ' ; '.join(sorted(por)), 'Cobre': 'só parágrafos que citam o livro (citação curta)', 'Oriental': 'não', 'Língua': 'pt'},
             '\n\n'.join(partes), nota='Direitos autorais (LEV): só citação curta. Quando o parágrafo só nomeia Coélet, o capítulo é o mais citado na mesma audiência (conferir).')
C.gravar_extras('mod-papas')
M.registrar('ec-mod-papas', 'Papas (catequeses 2022 e documentos em cache)', [c for c in C.CAPS if achados[c]], f'{len(falhou)} audiências não abriram; JPII/Bento XVI audiências não varridas em geral')
print({c: len(achados[c]) for c in C.CAPS}, 'falhou', falhou, 'sem', sem, len(arqs))
