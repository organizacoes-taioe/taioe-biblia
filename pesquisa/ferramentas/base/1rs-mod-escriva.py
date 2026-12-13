"""São Josemaria Escrivá (escriva.org, original espanhol): pontos que citam I Reis. Grupo `mod`.

    python3 -I -X utf8 pesquisa/ferramentas/base/1rs-mod-escriva.py

Usa o índice já montado por `mod-escriva.py` (cache/base/escriva/citacoes.json e pontos.json) e grava `1reis/<ccc>/base/_pistas-escriva.md` nos capítulos citados:
1 Rs 2,2, 3,6-9 (o coração dócil de Salomão; vários pontos), 5,10, 19,6-8 (o pão de Elias), 22,2. Só pistas (o Gere tem a autorização do Opus Dei para usar os textos, com o link do escriva.org).
Capítulos sem ponto: ausente.
"""
import importlib.util, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _1reis_comum as C

spec = importlib.util.spec_from_file_location('mod_escriva', os.path.join(AQUI, 'mod-escriva.py'))
E = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)
E.PASTA['1rs'] = '1reis'
E.ABREV['1rs'] = '1 Rs'

if __name__ == '__main__':
    pontos, cits = E.carrega()
    caps = sorted({g['cap'] for g in E.juntar(cits) if g['livro'] == '1rs'})
    print('capítulos de 1 Rs citados por Escrivá:', caps)
    E.pistas([('1reis', c) for c in caps])
    for c in C.CAPS:
        if c not in caps:
            C.ausente(c, 'mod', 'São Josemaria Escrivá: nenhum ponto do escriva.org cita este capítulo de I Reis.')
    C.gravar_extras('mod-escriva')
