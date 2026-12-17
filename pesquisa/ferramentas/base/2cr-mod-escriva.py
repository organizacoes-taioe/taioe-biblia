"""São Josemaria Escrivá (escriva.org, original espanhol): pontos que citam II Crônicas. Grupo `mod`.

    python3 -I -X utf8 pesquisa/ferramentas/base/2cr-mod-escriva.py

Usa o índice já montado por `mod-escriva.py` (cache/base/escriva/citacoes.json e pontos.json) e grava `2cronicas/<ccc>/base/_pistas-escriva.md` nos capítulos citados:
os capítulos de 2 Cr citados no escriva.org (índice do site, notas e texto). Só pistas (o Gere tem a autorização do Opus Dei para usar os textos, com o link do escriva.org).
Capítulos sem ponto: ausente.
"""
import importlib.util, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _2cronicas_comum as C

spec = importlib.util.spec_from_file_location('mod_escriva', os.path.join(AQUI, 'mod-escriva.py'))
E = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)
E.PASTA['2cr'] = '2cronicas'
E.ABREV['2cr'] = '2 Cr'

if __name__ == '__main__':
    pontos, cits = E.carrega()
    caps = sorted({g['cap'] for g in E.juntar(cits) if g['livro'] == '2cr'})
    print('capítulos de 2 Cr citados por Escrivá:', caps)
    E.pistas([('2cronicas', c) for c in caps])
    for c in C.CAPS:
        if c not in caps:
            C.ausente(c, 'mod', 'São Josemaria Escrivá: nenhum ponto do escriva.org cita este capítulo de II Crônicas.')
    C.gravar_extras('mod-escriva')
