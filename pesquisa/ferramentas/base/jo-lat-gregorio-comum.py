"""Registro do grupo lat-a de Jó (módulo comum dos scripts jo-lat-gregorio*.py; não se roda sozinho).

    import importlib.util; spec = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jo-lat-gregorio-comum.py'))
    G = importlib.util.module_from_spec(spec); spec.loader.exec_module(G)

registrar(C, script, obra, arquivos, problemas): acrescenta ao pesquisa/cache/jo/relatorios/achados-lat-a.json (lista; um objeto por script, regravado)
e uma linha em progresso-lat-a.md.
"""
import json, os, time


def registrar(C, script, obra, arquivos, problemas=''):
    pasta = os.path.join(C.CACHE, 'relatorios')
    os.makedirs(pasta, exist_ok=True)
    caminho = os.path.join(pasta, 'achados-lat-a.json')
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
    with open(os.path.join(pasta, 'progresso-lat-a.md'), 'a', encoding='utf-8') as f:
        f.write(f"- {time.strftime('%H:%M')} {script}: {obra}; caps {todos}; {problemas}\n")
