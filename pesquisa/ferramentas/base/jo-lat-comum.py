"""Módulo comum do grupo lat-b de Jó (não se roda sozinho): registrar() grava achados-lat-b.json e progresso-lat-b.md em pesquisa/cache/jo/relatorios/."""
import json, os, time


def registrar(C, script, obra, arquivos, problemas=''):
    caminho = os.path.join(C.CACHE, 'relatorios', 'achados-lat-b.json')
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    try:
        dados = json.load(open(caminho, encoding='utf-8'))
    except Exception:
        dados = []
    caps = {}
    for a in arquivos:
        nome = a if a.endswith('.md') else a + '.md'
        caps[nome] = [c for c in C.CAPS if os.path.exists(os.path.join(C.JOS, f'{c:03d}', 'base', nome))]
    todos = sorted({c for v in caps.values() for c in v})
    obj = {'script': script, 'obra': obra, 'caps': todos, 'arquivos': caps, 'problemas': problemas}
    dados = [d for d in dados if d.get('script') != script] + [obj]
    with open(caminho, 'w', encoding='utf-8') as f:
        json.dump(dados, f, ensure_ascii=False, indent=1)
    with open(os.path.join(os.path.dirname(caminho), 'progresso-lat-b.md'), 'a', encoding='utf-8') as f:
        f.write(f"- {time.strftime('%H:%M')} {script}: {obra}; caps {todos}; {problemas}\n")


def cortar_vocab(C, L, a0, a1, N=42, tam=40, folds=True, maxcaps=2, minlen=5, extra=None, lo=1):
    """Corte por vocabulário (OCR ruim, tradução que não repete 4-gramas da NV): cada palavra (≥ minlen letras, s longo dobrado) que aparece em
    no máximo `maxcaps` capítulos da NV de Jó pontua o capítulo; blocos de `tam` linhas; o capítulo nunca recua (programação dinâmica).
    `extra`: {cap: [palavras-chave]} somadas (peso 3). Devolve (cadeia, blocos)."""
    cc = {}
    for cap, vs in C.vulgata().items():
        for v, txt in vs.items():
            for w in C.norm(txt):
                w = w.replace('f', 's') if folds else w
                if len(w) >= minlen:
                    cc.setdefault(w, set()).add(cap)
    util = {w: caps for w, caps in cc.items() if len(caps) <= maxcaps}
    blocos = [(a, min(a + tam, a1)) for a in range(a0, a1, tam)]
    S = []
    for a, b in blocos:
        ws = [w.replace('f', 's') if folds else w for w in C.norm('\n'.join(L[a:b]))]
        sc = [0] * (N + 1)
        cont = {}
        for w in ws:
            if w in util:
                cont[w] = cont.get(w, 0) + 1
        for w, n in cont.items():
            for c in util[w]:
                if c <= N:
                    sc[c] += min(n, 3) * (2 if len(util[w]) == 1 else 1)
        if extra:
            nt = C.norm_lat('\n'.join(L[a:b]), True)
            for c, ks in extra.items():
                sc[c] += sum(3 * min(nt.count(C.norm_lat(k, True)), 3) for k in ks)
        S.append(sc)
    NEG, NB = -10 ** 9, len(blocos)
    dp = [[NEG] * (N + 1) for _ in range(NB)]
    bp = [[0] * (N + 1) for _ in range(NB)]
    for c in range(lo, N + 1):
        dp[0][c] = S[0][c]
    for b in range(1, NB):
        melhor, arg = NEG, 0
        for c in range(lo, N + 1):
            if dp[b - 1][c] > melhor:
                melhor, arg = dp[b - 1][c], c
            dp[b][c] = melhor + S[b][c]
            bp[b][c] = arg
    c = max(range(lo, N + 1), key=lambda x: dp[NB - 1][x])
    cadeia = [0] * NB
    for b in range(NB - 1, -1, -1):
        cadeia[b] = c
        c = bp[b][c]
    return cadeia, blocos


def por_capitulo(blocos, cadeia):
    por = {}
    for (a, b), c in zip(blocos, cadeia):
        por[c] = (a, b) if c not in por else (por[c][0], b)
    return por
