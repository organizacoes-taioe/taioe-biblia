"""Comentários corridos gregos de Daniel (textos do khazarzar no cache): Teodoreto (PG 81) e a Interpretatio in Danielem atribuída
a Crisóstomo (PG 56), cortados pelos cabeçalhos ΚΕΦΑΛ. Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dn-gregos-corridos.py [ver]"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _daniel_comum as C
G = importlib.import_module('dn-gregos-comum')

OBRAS = [
    ('teod', 'tobias/teodoreto-Interpretatio-in-Danielem.pdf.txt', 'teodoreto-in-danielem', 'Teodoreto de Cirro, Interpretatio in Danielem',
     'Teodoreto de Cirro (c. 393–c. 458)', 'Interpretatio in Danielem', 'PG 81, 1255–1546', G.fonte('Theodoretus of Cyrrhus_PG 80-84', 'Interpretatio in Danielem.pdf'), 81),
    ('cris', 'esdras/crisx-Interpretatio-in-Danielem-prophetam.pdf.txt', 'crisostomo-interpretatio-in-danielem', 'São João Crisóstomo (atribuída), Interpretatio in Danielem prophetam',
     'São João Crisóstomo (atribuída; autenticidade contestada)', 'Interpretatio in Danielem prophetam', 'PG 56, 193–246',
     G.fonte('John Chrysostom_PG 47-64', 'Interpretatio in Danielem prophetam.pdf'), 56)]
for k, rel, arq, tit, autor, obra, ed, font, vol in OBRAS:
    t = '\n'.join(G.do_cache(rel)).replace('ΚΕΦΑL', 'ΚΕΦΑΛ')
    segs = G.cortar_cab(t)
    if k == 'cris' and 13 in segs:  # a seção «ΙΓʹ» é Bel e o dragão = nosso 14
        segs[14] = segs.pop(13)
    if 'ver' in sys.argv:
        for c, s in sorted(segs.items()):
            print(k, c, len(s), G.dominante(c, s), s[:60].replace('\n', ' '))
        continue
    prob = []
    for c, seg in sorted(segs.items()):
        d = G.dominante(c, seg)
        if d is None:
            prob.append(f'{c} sem medida')
        elif d is not True:
            prob.append(f'{c}: mede mais {d[0]} ({d[1]}×{d[2]})')
        cs = G.colunas(seg, t, vol)
        nota = 'Corte pelos cabeçalhos ΚΕΦΑΛ. da edição, por script.' + (' Abre com o prólogo.' if c == 1 else '')
        C.gravar(c, arq, tit, G.campos(autor, obra, G.passagem(c), f'PG {vol}, ~col. {cs}' if cs else ed, font, 'o que a obra traz sobre o capítulo, inteiro'), seg, nota)
    faltam = [c for c in C.CAPS if c not in segs]
    for c in faltam:
        C.pista(c, f'gregos-corridos-{k}', f'{autor.split(" (")[0]}, {obra}: não há seção para o cap. {c} no texto digital.')
    if faltam:
        prob.append(f'sem seção: {G.faixa(faltam)}')
    C.gravar_extras(f'gregos-corridos-{k}')
    C.finalizar()
    G.registrar(f'dn-gregos-corridos.py {k}', tit, list(segs), len(segs), '; '.join(prob))
    print(k, len(segs), prob)
