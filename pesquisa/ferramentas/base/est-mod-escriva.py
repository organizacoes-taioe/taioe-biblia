"""São Josemaria Escrivá (escriva.org, original espanhol): pontos que citam Ester. Grupo `mod`.

    python3 -I -X utf8 pesquisa/ferramentas/base/est-mod-escriva.py

Usa o índice já montado por `mod-escriva.py` (cache/base/escriva/citacoes.json e pontos.json). Só uma citação, «Ester 14,13» (Cartas II, Carta nº 6, n. 69; índice do site): numeração da Vulgata
antiga de Jerônimo, = Vg 14,13 «Da sermonem compositum in ore meo» (oração de Ester), NOSSO cap. 4 (4,17gg). O arquivo `_pistas-escriva.md` é gravado em `ester/004/base/`
(o `mod-escriva.py pistas` o grava na pasta do capítulo da Vulgata, 014, que aqui se descarta). Mais uma varredura por nome (Ester, Mardoqueo, Asuero, Amán, Vasti) em pontos.json: pistas
por nome no grupo `mod-escriva` (cap. 2). Só pistas (o Gere tem a autorização do Opus Dei para usar os textos, com o link do escriva.org).
"""
import importlib.util, json, os, re, shutil, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _ester_comum as C
import _ester_mod_passagens as P

spec = importlib.util.spec_from_file_location('mod_escriva', os.path.join(AQUI, 'mod-escriva.py'))
E = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)
E.PASTA['est'] = 'ester'
E.ABREV['est'] = 'Est (Vg)'
RX = re.compile(r'\bEster\b|\bMardoqueo\b|\bAsuero\b|\bAm[aá]n\b|\bVasti\b')

if __name__ == '__main__':
    pontos, cits = E.carrega()
    vg = sorted({(g['cap'], tuple(g['versos'])) for g in E.juntar(cits) if g['livro'] == 'est'})
    caps = sorted({C.cap_vg(c, (v[0] if v else 1)) for c, v in vg})
    print('citações de Ester por Escrivá (Vg):', vg, '-> nossos caps', caps)
    for c in sorted({c for c, v in vg}):
        E.pistas([('ester', c)])
        nosso = C.cap_vg(c, 14 and ([v for cc, v in vg if cc == c][0] or (1,))[0])
        orig = os.path.join(C.JOS, f'{c:03d}', 'base', '_pistas-escriva.md')
        dest = os.path.join(C.JOS, f'{nosso:03d}', 'base', '_pistas-escriva.md')
        if c != nosso and os.path.exists(orig):
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            t = open(orig, encoding='utf-8').read()
            t = t.replace(f'# Pistas de São Josemaria Escrivá: Est (Vg) {c}', f'# Pistas de São Josemaria Escrivá: Est (Vg) {c} = nosso cap. {nosso} (numeração da Vulgata antiga de Jerônimo, 16 capítulos)', 1)
            open(dest, 'w', encoding='utf-8').write(t)
            shutil.rmtree(os.path.dirname(os.path.dirname(orig)))
    nomes = []
    for p in pontos:
        t = ' '.join(p.get('paragrafos', []))
        m = RX.search(t)
        if m:
            nomes.append((p, t[max(0, m.start() - 120):m.end() + 160].replace('\n', ' ')))
    for p, ctx in nomes:
        C.pista(2, 'mod-escriva', f"São Josemaria Escrivá, {p['obra']} {p['rotulo'] or ''} ({p['url']}): menciona Ester/Mardoqueu/Assuero/Amã/Vasti sem citar o capítulo («…{ctx}…»); SÓ INDÍCIO, original espanhol, conferir")
    for c in C.CAPS:
        if c not in caps:
            C.ausente(c, 'mod-escriva', 'São Josemaria Escrivá: nenhum ponto do escriva.org cita este capítulo de Ester (índice do site, notas e texto).')
    C.gravar_extras('mod-escriva')
    P.registrar('mod-escriva', 'São Josemaria Escrivá (escriva.org)', caps, f'só pistas; Est 14,13 Vg (nosso cap. 4) em Cartas II, nº 6; {len(nomes)} menções por nome')
