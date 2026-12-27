"""Módulo comum do grupo `mod` do Eclesiastes (não se roda sozinho): registro de progresso e achados."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastes_comum as C

REL = os.path.join(C.CACHE, 'relatorios')


def registrar(script, obra, caps, problemas, arquivos=None):
    os.makedirs(REL, exist_ok=True)
    p = os.path.join(REL, 'achados-mod.json')
    L = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []
    L = [x for x in L if x.get('script') != script]
    L.append({'script': script, 'obra': obra, 'caps': sorted(caps), 'arquivos': len(caps) if arquivos is None else arquivos, 'problemas': problemas})
    json.dump(L, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    q = os.path.join(REL, 'progresso-mod.md')
    ls = open(q, encoding='utf-8').read().split('\n') if os.path.exists(q) else []
    ls = [x for x in ls if x and not x.startswith(f'- {script}:')]
    ls.append(f'- {script}: caps {sorted(caps)}; {problemas}')
    open(q, 'w', encoding='utf-8').write('\n'.join(ls) + '\n')
