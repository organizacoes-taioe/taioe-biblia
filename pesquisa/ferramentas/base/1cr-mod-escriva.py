"""São Josemaria Escrivá (escriva.org, original espanhol): pontos que citam I Crônicas. Grupo `mod`.

    python3 -I -X utf8 pesquisa/ferramentas/base/1cr-mod-escriva.py

Usa o índice já montado por `mod-escriva.py` (cache/base/escriva/citacoes.json e pontos.json) e grava `1cronicas/<ccc>/base/_pistas-escriva.md` nos capítulos citados:
só 1 Cr 16 (2 pontos) e 1 Cr 29 (1 ponto) citados no escriva.org (índice do site, notas e texto). Só pistas (o Gere tem a autorização do Opus Dei para usar os textos, com o link do escriva.org).
Capítulos sem ponto: ausente.
"""
import importlib.util, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _1cronicas_comum as C

spec = importlib.util.spec_from_file_location('mod_escriva', os.path.join(AQUI, 'mod-escriva.py'))
E = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)
E.PASTA['1cr'] = '1cronicas'
E.ABREV['1cr'] = '1 Cr'

if __name__ == '__main__':
    pontos, cits = E.carrega()
    caps = sorted({g['cap'] for g in E.juntar(cits) if g['livro'] == '1cr'})
    print('capítulos de 1 Cr citados por Escrivá:', caps)
    E.pistas([('1cronicas', c) for c in caps])
    for c in C.CAPS:
        if c not in caps:
            C.ausente(c, 'mod', 'São Josemaria Escrivá: nenhum ponto do escriva.org cita este capítulo de I Crônicas.')
    C.gravar_extras('mod-escriva')
