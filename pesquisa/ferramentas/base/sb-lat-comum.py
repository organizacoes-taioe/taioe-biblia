"""Funções dos scripts sb-lat-*.py (comentários latinos da Sabedoria). Não se roda sozinho."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _sabedoria_comum as C

REL = os.path.join(C.CACHE, 'relatorios')


def achar(nome):
    return next(os.path.join(d, nome) for d in [C.CACHE] + C.CACHES_OUTROS if os.path.exists(os.path.join(d, nome)))


def linhas(nome):
    return C.ler(achar(nome)).split('\n')


def medir(texto):
    """(capítulo dominante, {cap: pontos}) pela Vulgata antiga; aceita o ſ lido como f pelo OCR."""
    p = dict(C.cap_vg(texto, palavras=None))
    for c, n in C.cap_vg(texto.replace('ſ', 's'), palavras=None).items():
        p[c] = max(p.get(c, 0), n)
    q = {}
    for c, t in C.vulgata_antiga().items():
        q[c] = len(_grams(t) & _grams(texto))
    return max(q, key=q.get), q


_G = {}


def _grams(t):
    k = hash(t)
    if k not in _G:
        w = [x.replace('f', 's') for x in C.norm(t.replace('ſ', 's'))]
        _G[k] = {tuple(w[i:i + 3]) for i in range(len(w) - 2)}
    return _G[k]


def registrar(obra, autor, caps, arqs, problemas):
    script = os.path.basename(sys.argv[0])
    os.makedirs(REL, exist_ok=True)
    pj = os.path.join(REL, 'achados-lat.json')
    d = json.load(open(pj, encoding='utf-8')) if os.path.exists(pj) else []
    d = [x for x in d if x['script'] != script]
    d.append({'script': script, 'obra': f'{autor}, {obra}', 'caps': sorted(set(caps)), 'arquivos': arqs, 'problemas': problemas})
    json.dump(d, open(pj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(os.path.join(REL, 'progresso-lat.md'), 'a', encoding='utf-8') as f:
        f.write(f'- {script}: {autor}, caps {sorted(set(caps))}, {len(arqs)} arquivos' + (f'; {"; ".join(problemas)}' if problemas else '') + '\n')
    print(script, sorted(set(caps)), *arqs, *problemas, sep='\n  ')


def gravar(slug, autor, obra, partes, edicao, fonte, nota=None, cobre=None, lingua='la', problemas=()):
    """partes: [(cap, corpo, cobre)]. Mede o miolo de cada corte e anota quando o dominante é outro."""
    arqs, caps, probs = [], [], list(problemas)
    for cap, corpo, cob in partes:
        corpo = re.sub(r'\n{3,}', '\n\n', corpo)
        dom, q = medir(corpo)
        if q[dom] and dom != cap:
            probs.append(f'cap {cap}: dominante medido {dom} ({q[dom]} × {q.get(cap, 0)} trigramas)')
        C.gravar(cap, slug, f'{autor}, {obra}', {
            'Autor': autor, 'Obra': obra, 'Passagem': f'Sb {cap} (nossa numeração)', 'Edição': edicao, 'Fonte': fonte,
            'Cobre': cob or cobre or 'o capítulo', 'Oriental': 'não', 'Língua': lingua}, corpo,
            nota=C.NUMERACAO + (('\n' + nota) if nota else ''))
        arqs.append(f'{cap:03d}/base/{slug}.md ({len(corpo)}; {q.get(cap, 0)} trigramas)')
        caps.append(cap)
    C.finalizar()
    registrar(obra, autor, caps, arqs, probs)


def ocr(nome, slug, autor, obra, ini, fim, edicao, fonte, nota, folga=0, problemas=()):
    """ini: {cap: linha 1-based do começo}; o capítulo vai até o começo do seguinte (+folga linhas)."""
    L = linhas(nome)
    partes, ks = [], sorted(ini)
    for n, c in enumerate(ks):
        a = ini[c] - 1
        b = (ini[ks[n + 1]] - 1 + folga) if n + 1 < len(ks) else fim
        a2 = max(0, a - folga)
        partes.append((c, '\n'.join(L[a2:b]), f'o capítulo (linhas {a2 + 1}–{b} do OCR; fronteiras aproximadas)'))
    gravar(slug, autor, obra, partes, edicao, fonte, 'OCR sem correção. ' + nota, problemas=problemas)
