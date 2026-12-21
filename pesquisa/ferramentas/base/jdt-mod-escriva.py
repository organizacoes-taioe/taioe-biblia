"""São Josemaria Escrivá (escriva.org, original espanhol): pontos que citam Judite. Grupo `mod`.

    python3 -I -X utf8 pesquisa/ferramentas/base/jdt-mod-escriva.py

Usa o índice já montado por `mod-escriva.py` (cache/base/escriva/citacoes.json e pontos.json) e grava `judite/<ccc>/base/_pistas-escriva.md` nos capítulos citados
(índice do site, notas e texto): só Jdt 8,9-13 (Carta 29, n. 28, nota). Mais uma varredura por nome (Judit, Holofernes, Betulia) em pontos.json: pistas por nome no grupo `mod-escriva` (cap. 1 ou 8).
Só pistas (o Gere tem a autorização do Opus Dei para usar os textos, com o link do escriva.org). Capítulos sem ponto: ausente.
"""
import importlib.util, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _judite_comum as C

spec = importlib.util.spec_from_file_location('mod_escriva', os.path.join(AQUI, 'mod-escriva.py'))
E = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)
E.PASTA['jt'] = 'judite'
E.ABREV['jt'] = 'Jdt'
RX = re.compile(r'\bJudit\b|Holofernes|Betulia|Betulia')

if __name__ == '__main__':
    pontos, cits = E.carrega()
    caps = sorted({g['cap'] for g in E.juntar(cits) if g['livro'] == 'jt'})
    print('capítulos de Jdt citados por Escrivá:', caps)
    E.pistas([('judite', c) for c in caps])
    nomes = []
    for p in pontos:
        t = ' '.join(p.get('paragrafos', []))
        m = RX.search(t)
        if m:
            nomes.append((p, t[max(0, m.start() - 120):m.end() + 160].replace('\n', ' ')))
    for p, ctx in nomes:
        cap = 8 if 'Betulia' in ctx or 'carta-29' in p['url'] else 1
        C.pista(cap, 'mod-escriva', f"São Josemaria Escrivá, {p['obra']} {p['rotulo'] or ''} ({p['url']}): menciona Judite sem citar o capítulo («…{ctx}…»); SÓ INDÍCIO, original espanhol, conferir")
    for c in C.CAPS:
        if c not in caps:
            C.ausente(c, 'mod-escriva', 'São Josemaria Escrivá: nenhum ponto do escriva.org cita este capítulo de Judite (índice do site, notas e texto).')
    C.gravar_extras('mod-escriva')
    P = __import__('_judite_mod_passagens')
    P.registrar('mod-escriva', 'São Josemaria Escrivá (escriva.org)', caps, f'só pistas; {len(caps)} cap(s) citado(s) (ver os pontos); {len(nomes)} menções por nome')
