"""São Josemaria Escrivá (escriva.org, original espanhol): pontos que citam II Reis. Grupo `mod`.

    python3 -I -X utf8 pesquisa/ferramentas/base/2rs-mod-escriva.py

Usa o índice já montado por `mod-escriva.py` (cache/base/escriva/citacoes.json e pontos.json) e grava `2reis/<ccc>/base/_pistas-escriva.md` nos capítulos citados:
só 2 Rs 5,10 (Naamã: «vai e lava-te sete vezes no Jordão»; 1 ponto). Só pistas (o Gere tem a autorização do Opus Dei para usar os textos, com o link do escriva.org).
Capítulos sem ponto: ausente.
"""
import importlib.util, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _2reis_comum as C

spec = importlib.util.spec_from_file_location('mod_escriva', os.path.join(AQUI, 'mod-escriva.py'))
E = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)
E.PASTA['2rs'] = '2reis'
E.ABREV['2rs'] = '2 Rs'

if __name__ == '__main__':
    pontos, cits = E.carrega()
    caps = sorted({g['cap'] for g in E.juntar(cits) if g['livro'] == '2rs'})
    print('capítulos de 2 Rs citados por Escrivá:', caps)
    E.pistas([('2reis', c) for c in caps])
    for c in C.CAPS:
        if c not in caps:
            C.ausente(c, 'mod', 'São Josemaria Escrivá: nenhum ponto do escriva.org cita este capítulo de II Reis.')
    C.gravar_extras('mod-escriva')
