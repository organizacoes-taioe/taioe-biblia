"""Auxiliar dos scripts lm-gregos-*, br-gregos-* e *-ori-* (Lamentações e Baruc): reúne o módulo do livro (C) e os ajudantes
de jr-gregos-comum (G). Importar com importlib; não se roda sozinho. Uso: H = importlib.import_module('lm-gregos-comum'); C, G = H.livro('lm')"""
import importlib, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
G = importlib.import_module('jr-gregos-comum')
RELAT = os.path.join(G.C.RAIZ, 'cache', 'lamentacoes', 'relatorios')
NOMES = {'lm': 'Lm', 'br': 'Br'}


def livro(k):
    C = importlib.import_module('_lamentacoes_comum' if k == 'lm' else '_baruc_comum')
    return C, G


def campos(autor, obra, k, cap, edicao, fonte, cobre, lingua='grc'):
    return G.campos(autor, obra, f'{NOMES[k]} {cap}', edicao, fonte, cobre, lingua)


def registrar(script, obra, k, caps, arquivos, problemas=''):
    os.makedirs(RELAT, exist_ok=True)
    p = os.path.join(RELAT, 'achados-gregos.json')
    d = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []
    d = [x for x in d if x['script'] != script]
    d.append({'script': script, 'obra': obra, 'livro': k, 'caps': sorted(set(caps)), 'arquivos': arquivos, 'problemas': problemas})
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(os.path.join(RELAT, 'progresso-gregos.md'), 'a', encoding='utf-8') as f:
        f.write(f'- {script}: {obra}; caps {sorted(set(caps))}; {arquivos} arquivos. {problemas}\n')


def gregas(linhas):
    """Só as linhas gregas de um trecho de OCR da PG."""
    out = []
    for x in linhas:
        a = [c for c in x if c.isalpha()]
        if len(a) > 3 and sum('\u0370' <= c <= '\u03ff' or '\u1f00' <= c <= '\u1fff' for c in a) / len(a) > 0.7:
            out.append(x.strip())
    return '\n'.join(out)
