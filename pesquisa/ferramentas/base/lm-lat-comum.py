"""Funções e tabela de cortes dos scripts lm-lat-*.py e br-lat-*.py (comentários latinos de Lamentações e Baruc). Não se roda sozinho.
Os cortes são por linhas dos arquivos do cache, vistas à mão nos títulos e lemas."""
import html, importlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LIVRO = {'lm': ('_lamentacoes_comum', 'Lm'), 'br': ('_baruc_comum', 'Br')}


def livro(p):
    mod, sig = LIVRO[p]
    C = importlib.import_module(mod)
    return C, sig


def rel(C):
    d = os.path.join(C.RAIZ, 'cache', 'lamentacoes', 'relatorios')
    os.makedirs(d, exist_ok=True)
    return d


def achar(C, nome):
    for d in [C.CACHE, os.path.join(C.RAIZ, 'cache', 'lamentacoes'), os.path.join(C.RAIZ, 'cache', 'jeremias')] + C.CACHES_OUTROS:
        p = os.path.join(d, nome)
        if os.path.exists(p):
            return p
    raise FileNotFoundError(nome)


def linhas(C, nome):
    return C.ler(achar(C, nome)).split('\n')


def medir(C, texto, cap):
    """(dominante, pontos dele, pontos do cap) por 3-gramas da Vulgata (s longo lido como f, hífens reunidos)."""
    t = re.sub(r'[-¬]\s*\n\s*', '', texto).replace('ſ', 's')

    def pal(x):
        return [w.replace('f', 's') for w in C.norm(re.sub(r'[()]', ' ', x))]
    ix = {}
    for c, v in C.vulgata_antiga().items():
        w = pal(v)
        for i in range(len(w) - 2):
            ix.setdefault(tuple(w[i:i + 3]), set()).add(c)
    w = pal(t)
    p = {}
    for g in {tuple(w[i:i + 3]) for i in range(len(w) - 2)}:
        s = ix.get(g)
        if s and len(s) == 1:
            c = next(iter(s))
            p[c] = p.get(c, 0) + 1
    if not p:
        return None, 0, 0
    dom = max(p, key=lambda c: (p[c], c == cap))
    return dom, p[dom], p.get(cap, 0)


def registrar(C, sig, autor, obra, caps, arqs, problemas):
    d_ = rel(C)
    script = os.path.basename(sys.argv[0])
    pj = os.path.join(d_, 'achados-lat.json')
    d = json.load(open(pj, encoding='utf-8')) if os.path.exists(pj) else []
    d = [x for x in d if x['script'] != script]
    d.append({'script': script, 'obra': f'{autor}, {obra}', 'livro': sig, 'caps': sorted(caps), 'arquivos': arqs, 'problemas': problemas})
    json.dump(d, open(pj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(os.path.join(d_, 'progresso-lat.md'), 'a', encoding='utf-8') as f:
        f.write(f'- {script}: {autor}, {sig} {",".join(map(str, sorted(caps)))}' + (f'; {"; ".join(problemas)}' if problemas else '') + '\n')
    print(script, autor, sorted(caps), *problemas, sep='\n  ')


def extras(C, sig):
    pj = os.path.join(rel(C), f'extras-lat-{sig}.json')
    d = json.load(open(pj, encoding='utf-8')) if os.path.exists(pj) else {}
    d[os.path.basename(sys.argv[0])] = [[t, c, l] for (t, c, g), ls in C._extras.items() for l in ls]
    json.dump(d, open(pj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    C._extras.clear()
    for ls in d.values():
        for t, c, l in ls:
            C._extras.setdefault((t, c, 'lat'), []).append(l)
    C.gravar_extras('lat')


def gravar(p, slug, autor, obra, por, edicao, fonte, nota='', cobre='o capítulo inteiro', ausentes=None):
    """por: {cap: texto}. ausentes: {cap: motivo}."""
    C, sig = livro(p)
    arqs, probs = [], []
    for cap in sorted(por):
        corpo = re.sub(r'\n{3,}', '\n\n', por[cap]).strip('\n')
        dom, qd, qc = medir(C, corpo, cap)
        if qc < 3:
            probs.append(f'{sig} {cap}: sem medida ({qc}; dominante {dom} com {qd})')
        elif dom != cap:
            probs.append(f'{sig} {cap}: dominante medido {dom} ({qd} × {qc})')
        cob = cobre.get(cap, 'o capítulo inteiro') if isinstance(cobre, dict) else cobre
        C.gravar(cap, slug, f'{autor}, {obra}', {'Autor': autor, 'Obra': obra, 'Passagem': f'{sig} {cap} (nossa numeração)', 'Edição': edicao,
                 'Fonte': fonte, 'Cobre': cob, 'Oriental': 'não', 'Língua': 'la'}, corpo, nota=C.NUMERACAO + (('\n' + nota) if nota else ''))
        arqs.append(f'{cap:03d}/base/{slug}.md ({len(corpo)}; {qc} trigramas)')
    C.finalizar()
    for c, m in (ausentes or {}).items():
        C.ausente(c, 'lat', m)
    extras(C, sig)
    registrar(C, sig, autor, obra, list(por), arqs, probs)


def faixas(p, nome, fx):
    """{cap: texto} de faixas {cap: (a, b)} de linhas 1-based (a inclusive, b exclusive)."""
    C, _ = livro(p)
    L = linhas(C, nome)
    return {c: f'[linhas {a}–{b - 1} de {nome}]\n' + '\n'.join(L[a - 1:b - 1]) for c, (a, b) in fx.items()}


def faixas_cc(p, idno, fx):
    """Idem para o Corpus Corporum (índices 1-based das linhas do arquivo cru; as marcas de coluna são postas)."""
    C, _ = livro(p)
    bruto = linhas(C, f'cc_{idno}.txt')
    out = {}
    for c, (a, b) in fx.items():
        col = next((m.group(1) for i in range(a - 1, -1, -1) for m in [re.match(r'^-{5,}\[page (\w+)\]', bruto[i])] if m), None)
        seg = '\n'.join(bruto[a - 1:b - 1])
        seg = re.sub(r'^-{5,}\[page (\w+)\]-{5,}\s*$', lambda m: f'[col. {m.group(1)}]', seg, flags=re.M)
        out[c] = (f'[col. {col}]\n' if col else '') + seg.strip('\n')
    return out, C.ler(achar(C, f'cc_{idno}.txt'))


def url_cc(txt, idno):
    m = re.search(r'permalink: (\S+)', txt)
    return m.group(1) if m else f'https://mlat.uzh.ch/browser?text={idno}'


def n_linhas(p, nome):
    C, _ = livro(p)
    return len(linhas(C, nome)) + 1
