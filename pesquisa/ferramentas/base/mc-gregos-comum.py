"""Auxiliar dos scripts mc-gregos-* / mc-ori-* (Marcos). Importar com importlib (nome com hífen). Não se roda sozinho."""
import importlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _marcos_comum as C

def limpar(t):
    """Linhas sem rodapé do khazarzar nem número de página."""
    out = []
    for l in t.replace('\f', '\n').split('\n'):
        s = l.replace('\xa0', ' ').strip()
        if not s or any(s.startswith(r) for r in C.RODAPE_KH) or re.fullmatch(r'\d{1,4}', s):
            continue
        out.append(s.replace('∆', 'Δ').replace('µ', 'μ'))
    return out

def do_cache(rel):
    return limpar(C.ler(os.path.join(C.RAIZ, 'cache', rel)))

def kh(pasta, arquivo):
    return C.khazarzar_url(pasta, arquivo)

def campos(autor, obra, passagem, edicao, fonte, cobre, lingua='grc'):
    return {'Autor': autor, 'Obra': obra, 'Passagem': passagem, 'Edição': edicao, 'Fonte': fonte, 'Cobre': cobre,
            'Oriental': 'sim', 'Língua': lingua}

def versiculo(trecho):
    """(cap, v) do primeiro versículo de Marcos reconhecido (4-gramas) num trecho grego, ou None."""
    if not _I:
        for cv, p in C.lxx().items():
            for k in range(len(p) - 3):
                _I.setdefault(tuple(p[k:k + 4]), []).append(cv)
    w = C._norm_gr(re.sub(r'-\s+', '', trecho))
    for k in range(len(w) - 3):
        r = _I.get(tuple(w[k:k + 4]))
        if r:
            return r
    return None
_I = {}

def dominante(c, seg):
    p = C.pontuar(re.sub(r'-\s*\n', '', seg))
    if not p:
        return None
    m = max(p, key=p.get)
    return True if p.get(c, 0) == p[m] else (m, p[m], p.get(c, 0))

def faixa(caps):
    r = []
    for c in sorted(set(caps)):
        if r and r[-1][1] == c - 1:
            r[-1][1] = c
        else:
            r.append([c, c])
    return ', '.join(str(a) if a == b else f'{a}–{b}' for a, b in r)

def registrar(script, obra, caps, arquivos, problemas=''):
    d_ = os.path.join(C.CACHE, 'relatorios')
    p = os.path.join(d_, 'achados-gregos.json')
    d = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []
    d = [x for x in d if x['script'] != script]
    d.append({'script': script, 'obra': obra, 'caps': sorted(set(caps)), 'arquivos': arquivos, 'problemas': problemas})
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(os.path.join(d_, 'progresso-gregos.md'), 'a', encoding='utf-8') as f:
        f.write(f'- {script}: {obra}; {len(set(caps))} caps ({faixa(caps)}); {arquivos} arquivos. {problemas}\n')


def cadeia_lemas(t, min_seq=2):
    """{cap: posição} do primeiro lema de cada capítulo: versículos citados em sequência (>= 5+min_seq-1 palavras), na maior
    cadeia que nunca recua."""
    idx = {}
    for cv, p in C.lxx().items():
        for k in range(len(p) - 4):
            idx.setdefault(tuple(p[k:k + 5]), set()).add(cv)
    P = []
    for m in re.finditer(r'[^\s\d."·;,:«»\'\[\]]+(?:-\s+[^\s\d."·;,:«»]+)*', t):
        for w in C._norm_gr(re.sub(r'-\s+', '', m.group(0))):
            P.append((w, m.start()))
    hits, i = [], 0
    while i < len(P) - 4:
        cvs = idx.get(tuple(w for w, _ in P[i:i + 5]))
        if not cvs or len(cvs) > 2:
            i += 1
            continue
        n = 1
        while i + n < len(P) - 4 and idx.get(tuple(w for w, _ in P[i + n:i + n + 5]), set()) & cvs:
            n += 1
        if n >= min_seq:
            cv = min(cvs)
            hits.append((P[i][1], cv[0] * 100 + cv[1], (n + 4) ** 2))
        i += n
    tot, ant = [], []
    for j, (p, k, w) in enumerate(hits):
        b, a = 0, -1
        for q in range(j):
            if hits[q][1] <= k and tot[q] > b:
                b, a = tot[q], q
        tot.append(b + w)
        ant.append(a)
    j = max(range(len(hits)), key=tot.__getitem__)
    cad = []
    while j >= 0:
        cad.append(hits[j])
        j = ant[j]
    ini = {}
    for p, k, w in reversed(cad):
        ini.setdefault(k // 100, p)
    return ini
