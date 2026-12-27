"""Funções dos scripts ct-lat-*.py (comentários latinos do Cântico, textos do Corpus Corporum já no cache). Não se roda sozinho."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _cantico_comum as C

REL = os.path.join(C.CACHE, 'relatorios')
ORD = {'II': 2, 'III': 3, 'IV': 4, 'V': 5, 'VI': 6, 'VII': 7, 'VIII': 8, 'SECUNDUM': 2, 'TERTIUM': 3, 'QUARTUM': 4,
       'QUINTUM': 5, 'SEXTUM': 6, 'SEPTIMUM': 7, 'OCTAVUM': 8}
CAB = re.compile(r'^\s*CAP(?:UT|\.)\s+([IVX]+|[A-Z]+UM)\b')
QUO = re.compile(r'Quo abiit', re.I)
REV = re.compile(r'(revertere|convertere)\W+(revertere|convertere)|^\W*(VERS\. 1[23]\.\W*)?Revertere\b', re.I)
VENI = re.compile(r'Veni in hortum|messui myrrh', re.I)


def por_cabecalhos(L, ini=0, fim=None):
    """[(cap nosso, a, b)] a partir dos cabeçalhos CAPUT (capítulos da Vulgata antiga), com os ajustes:
    Vg 5,1a «Veniat dilectus» = nosso 4,16; Vg 5,17 «Quo abiit» = nosso 6,1; Vg 6,12 «Revertere» = nosso 7,1."""
    fim = len(L) if fim is None else fim
    ini_vg, avisos = {1: ini}, []
    for i in range(ini, fim):
        m = CAB.match(L[i])
        if m and ORD.get(m.group(1)):
            ini_vg.setdefault(ORD[m.group(1)], i)
    ks = sorted(ini_vg)
    b = {k: ini_vg[k] for k in ks}
    def lim(k):
        prox = [x for x in ks if x > k]
        return ini_vg[prox[0]] if prox else fim
    if 5 in ini_vg:
        a, z = ini_vg[5], lim(5)
        v = next((i for i in range(a + 1, a + max(2, (z - a) // 4)) if VENI.search(L[i])), None)
        if v:
            b[5] = v
        else:
            avisos.append('começo do cap. 5: sem «Veni in hortum»; o trecho sobre Ct 4,16b («Veniat dilectus») ficou no 5')
        q = next((i for i in range(a + (z - a) // 2, z) if QUO.search(L[i])), None)
        if q and 6 in b:
            b[6] = q
    if 6 in ini_vg:
        a, z = ini_vg[6], lim(6)
        r = next((i for i in range(a + (z - a) // 2, z) if REV.search(L[i])), None)
        if r and 7 in b:
            b[7] = r
        else:
            avisos.append('não achei o começo de «Revertere» (nosso 7,1): conferir o fim do cap. 6')
    ordem = sorted(b, key=lambda k: b[k])
    return [(k, b[k], b[ordem[n + 1]] if n + 1 < len(ordem) else fim) for n, k in enumerate(ordem)], avisos


def gravar(idno, slug, autor, obra, trechos, vol, notas=None, pl='PL', avisos=(), sufixo=None, cobre=None):
    """trechos: [(cap, a, b)] em linhas de C.cc_linhas(idno). notas: str ou função(cap)->str."""
    L = C.cc_linhas(idno)
    arqs, caps = [], []
    for cap, a, b in trechos:
        corpo = C.cortar(L, a, b)
        if len(corpo) < 80:
            continue
        nome = slug + (f'-{sufixo}' if sufixo else '')
        nota = notas(cap) if callable(notas) else notas
        cob = cobre(cap) if callable(cobre) else (cobre or 'o que a obra traz sobre o capítulo (corte pelos cabeçalhos e lemas)')
        C.gravar(cap, nome, f'{autor}, {obra}', {
            'Autor': autor, 'Obra': obra, 'Passagem': f'Ct {cap} (nossa numeração)', 'Edição': C.edicao_pl(vol, corpo, pl),
            'Fonte': C.cc_url(idno), 'Cobre': cob, 'Oriental': 'não', 'Língua': 'la'}, corpo,
            nota=C.NUMERACAO + ('\n' + nota if nota else ''))
        arqs.append(f'{cap:03d}/base/{nome}.md ({len(corpo)})')
        caps.append(cap)
    registrar(obra, autor, caps, arqs, list(avisos))


def registrar(obra, autor, caps, arqs, problemas):
    script = os.path.basename(sys.argv[0])
    os.makedirs(REL, exist_ok=True)
    pj = os.path.join(REL, 'achados-lat.json')
    d = json.load(open(pj, encoding='utf-8')) if os.path.exists(pj) else []
    velho = next((x for x in d if x['script'] == script and x.get('pid') == os.getpid()), None)
    d = [x for x in d if x['script'] != script]
    if velho:
        caps, arqs, problemas = velho['caps'] + caps, velho['arquivos'] + arqs, velho['problemas'] + problemas
        obra = velho['obra'].split(', ', 1)[1].split(', sermões')[0]
    d.append({'pid': os.getpid(), 'script': script, 'obra': f'{autor}, {obra}', 'caps': sorted(set(caps)), 'arquivos': arqs, 'problemas': problemas})
    json.dump(d, open(pj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(os.path.join(REL, 'progresso-lat.md'), 'a', encoding='utf-8') as f:
        f.write(f'- {script}: {autor}, caps {sorted(set(caps))}, {len(arqs)} arquivos' + (f'; {"; ".join(problemas)}' if problemas else '') + '\n')
    print(script, sorted(set(caps)), *arqs, *problemas, sep='\n  ')


def ocr(nome, slug, autor, obra, cortes, edicao, fonte, nota):
    """Volume em OCR já no cache: cortes = [(cap, a, b)] em linhas do _djvu.txt (índice 0)."""
    p = next(os.path.join(d, nome) for d in [C.CACHE] + C.CACHES_OUTROS if os.path.exists(os.path.join(d, nome)))
    L = C.ler(p).split('\n')
    arqs, caps = [], []
    for cap, a, b in cortes:
        corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]))
        C.gravar(cap, slug, f'{autor}, {obra}', {
            'Autor': autor, 'Obra': obra, 'Passagem': f'Ct {cap} (nossa numeração)', 'Edição': edicao, 'Fonte': fonte,
            'Cobre': f'o capítulo (linhas {a + 1}–{b} do OCR; fronteiras aproximadas)', 'Oriental': 'não', 'Língua': 'la'}, corpo,
            nota=C.NUMERACAO + '\nOCR sem correção. ' + nota)
        arqs.append(f'{cap:03d}/base/{slug}.md ({len(corpo)})')
        caps.append(cap)
    registrar(obra, autor, caps, arqs, ['OCR: fronteiras de capítulo aproximadas'])
