"""Funções dos scripts eo-lat-*.py (comentários latinos do Eclesiástico). Não se roda sozinho.

Também serve de sonda: eo-lat-sonda.py mostra títulos e fronteiras pelo lema (cap_vg) antes de fixar os cortes."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastico_comum as C

REL = os.path.join(C.CACHE, 'relatorios')


def achar(nome):
    return next(os.path.join(d, nome) for d in [C.CACHE] + C.CACHES_OUTROS if os.path.exists(os.path.join(d, nome)))


_L = {}


def linhas(nome):
    if nome not in _L:
        _L[nome] = C.ler(achar(nome)).split('\n')
    return _L[nome]


def _pal(t):
    t = re.sub(r'[-¬]\s*\n\s*', '', t).replace('ſ', 's')
    return [x.replace('f', 's') for x in C.norm(re.sub(r'[()]', ' ', t))]


_VG = {}


def vg_grams():
    """{3-grama: [caps]} da Vulgata antiga (f = s, por causa do ſ); 3-gramas de mais de 2 capítulos fora."""
    if not _VG:
        d = {}
        for c, t in C.vulgata_antiga().items():
            w = _pal(t)
            for i in range(len(w) - 2):
                d.setdefault(tuple(w[i:i + 3]), set()).add(c)
        _VG.update({g: s for g, s in d.items() if len(s) <= 2})
    return _VG


def pontos(texto):
    """{cap: n.º de 3-gramas distintos da Vulgata antiga desse capítulo presentes no texto}."""
    d, w, p = vg_grams(), _pal(texto), {}
    for g in {tuple(w[i:i + 3]) for i in range(len(w) - 2)}:
        for c in d.get(g, ()):
            p[c] = p.get(c, 0) + 1
    return p


def medir(texto, cap):
    """(dominante, pontos do dominante, pontos do capítulo)."""
    p = pontos(texto)
    if not p:
        return None, 0, 0
    dom = max(p, key=lambda c: (p[c], c == cap))
    return dom, p[dom], p.get(cap, 0)


def segmentar(L, a, b, passo, caps):
    """{cap: linha 1-based do 1.º bloco} por programação dinâmica: o capítulo nunca recua e a soma dos pontos é máxima."""
    ini = list(range(a - 1, b, passo))
    S = [pontos('\n'.join(L[i:min(i + passo, b)])) for i in ini]
    n, m = len(S), len(caps)
    dp = [S[0].get(c, 0) for c in caps]
    bp = []
    for k in range(1, n):
        novo, volta, best, arg = [], [], -1e9, 0
        for j, c in enumerate(caps):
            if dp[j] > best:
                best, arg = dp[j], j
            novo.append(best + min(S[k].get(c, 0), 15))
            volta.append(arg)
        dp = novo
        bp.append(volta)
    j = max(range(m), key=lambda x: dp[x])
    cad = [j]
    for volta in reversed(bp):
        j = volta[j]
        cad.append(j)
    cad.reverse()
    r = {}
    for k, j in enumerate(cad):
        r.setdefault(caps[j], ini[k] + 1)
    return r


def registrar(obra, autor, caps, arqs, problemas):
    script = os.path.basename(sys.argv[0])
    os.makedirs(REL, exist_ok=True)
    pj = os.path.join(REL, 'achados-lat.json')
    d = json.load(open(pj, encoding='utf-8')) if os.path.exists(pj) else []
    d = [x for x in d if x['script'] != script]
    d.append({'script': script, 'obra': f'{autor}, {obra}', 'caps': sorted(set(caps)), 'arquivos': arqs, 'problemas': problemas})
    json.dump(d, open(pj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(os.path.join(REL, 'progresso-lat.md'), 'a', encoding='utf-8') as f:
        f.write(f'- {script}: {autor}, {len(set(caps))} caps, {len(arqs)} arquivos' + (f'; {"; ".join(problemas)}' if problemas else '') + '\n')
    print(script, f'{len(set(caps))} caps', *problemas, sep='\n  ')


def gravar(slug, autor, obra, partes, edicao, fonte, nota=None, problemas=()):
    """partes: [(cap, corpo, cobre)]. Mede o miolo de cada corte e anota quando o dominante é outro ou não há medida."""
    arqs, caps, probs = [], [], list(problemas)
    for cap, corpo, cob in partes:
        corpo = re.sub(r'\n{3,}', '\n\n', corpo)
        dom, qd, qc = medir(corpo, cap)
        if qc < 3:
            probs.append(f'cap {cap}: sem medida ({qc} trigramas; dominante {dom} com {qd})')
        elif dom != cap:
            probs.append(f'cap {cap}: dominante medido {dom} ({qd} × {qc})')
        C.gravar(cap, slug, f'{autor}, {obra}', {
            'Autor': autor, 'Obra': obra, 'Passagem': f'Eclo {cap} (nossa numeração)', 'Edição': edicao, 'Fonte': fonte,
            'Cobre': cob, 'Oriental': 'não', 'Língua': 'la'}, corpo, nota=C.NUMERACAO + (('\n' + nota) if nota else ''))
        arqs.append(f'{cap:03d}/base/{slug}.md ({len(corpo)}; {qc} trigramas)')
        caps.append(cap)
    C.finalizar()
    registrar(obra, autor, caps, arqs, probs)


def ocr(nome, slug, autor, obra, trechos, edicao, fonte, nota, folga=0, problemas=(), justos=(), aprox=()):
    """trechos: {cap: (ini, fim)} em linhas 1-based do OCR `nome` (ou (arquivo, ini, fim)).
    justos: capítulos cujo começo foi conferido no OCR (folga de 3 linhas nessa borda); aprox: capítulos a marcar «aproximado» na nota."""
    partes = []
    for c in sorted(trechos):
        t = trechos[c]
        arq, a, b = t if len(t) == 3 else (nome,) + tuple(t)
        L = linhas(arq)
        a2, b2 = max(0, a - 1 - (3 if c in justos else folga)), min(len(L), b + (3 if c + 1 in justos else folga))
        extra = '; APROXIMADO: ver o relatório' if c in aprox else ''
        partes.append((c, '\n'.join(L[a2:b2]), f'o capítulo (linhas {a2 + 1}–{b2} de {arq}; fronteiras aproximadas{extra})'))
    gravar(slug, autor, obra, partes, edicao, fonte, 'OCR sem correção. ' + nota, problemas=problemas)
