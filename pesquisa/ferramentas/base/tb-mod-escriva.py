"""São Josemaria Escrivá (escriva.org, original espanhol): pontos que citam Tobias. Grupo `mod`.

    python3 -I -X utf8 pesquisa/ferramentas/base/tb-mod-escriva.py

Usa o índice já montado por `mod-escriva.py` (cache/base/escriva/citacoes.json e pontos.json) e grava `tobias/<ccc>/base/_pistas-escriva.md` nos capítulos citados:
os capítulos de Tb citados no escriva.org (índice do site, notas e texto). Só pistas (o Gere tem a autorização do Opus Dei para usar os textos, com o link do escriva.org).
Capítulos sem ponto: ausente.
"""
import importlib.util, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _tobias_comum as C

spec = importlib.util.spec_from_file_location('mod_escriva', os.path.join(AQUI, 'mod-escriva.py'))
E = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)
E.PASTA['tb'] = 'tobias'
E.ABREV['tb'] = 'Tb'

if __name__ == '__main__':
    pontos, cits = E.carrega()
    caps = sorted({g['cap'] for g in E.juntar(cits) if g['livro'] == 'tb'})
    print('capítulos de Tb citados por Escrivá:', caps)
    E.pistas([('tobias', c) for c in caps])
    for c in C.CAPS:
        if c not in caps:
            C.ausente(c, 'mod-escriva', 'São Josemaria Escrivá: nenhum ponto do escriva.org cita este capítulo de Tobias.')
    C.gravar_extras('mod-escriva')
    import _tobias_mod_passagens as P
    P.registrar('mod-escriva', 'São Josemaria Escrivá (escriva.org)', caps, f'só pistas; {len(caps)} cap(s) citado(s) (ver os pontos)')
