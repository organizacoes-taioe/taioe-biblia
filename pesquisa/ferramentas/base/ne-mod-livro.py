"""Os Padres latinos sobre Neemias como livro e como pessoa (o copeiro que reconstrói os muros; «II Esdrae»; o título do livro; Neemias e Esdras como restauradores), sem capítulo. Grupo `mod-livro`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ne-mod-livro.py

Varre as mesmas obras dos scripts ne-mod-{agostinho,gregorio,ambrosio,jeronimo,padres,medievais} atrás de parágrafos que falam de Neemias (a pessoa ou o livro: «Nehemias», «Neemias», «liber Nehemiae», «II Esdrae» no título),
SEM citação de capítulo (as citações «II Esdr. N» já estão nos arquivos de cada capítulo). APROXIMADO: grava `padres-sobre-neemias-o-livro-e-a-pessoa.md` só no cap. 1 (primeira aparição do personagem; ele reconstrói os muros: cap. 2–6).
"""
import importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _neemias_comum as C
import _neemias_mod_passagens as P

G = 'mod-livro'
RX = r'\bNehemi\w+|\bNeemi\w+|liber Nehemiae|libri Nehemiae|libro Nehemiae|Nehemiae liber|(?<![\w.])(?:II|secundus) (?:liber )?Esdr\w+|in libro secundo Esdrae|secundo libro Esdrae'


def obras():
    out = {}
    for k in ('agostinho', 'gregorio', 'ambrosio', 'jeronimo', 'padres', 'medievais'):
        sp = importlib.util.spec_from_file_location('m' + k, os.path.join(AQUI, f'ne-mod-{k}.py'))
        m = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(m)
        for i, v in m.OBRAS.items():
            out.setdefault(i, v)
    return out


if __name__ == '__main__':
    O = obras()
    res = P.achar(O, [(1, RX)], por_obra=2)
    tr = [(i, a, b, via) for cap, lst in res.items() for (i, a, b, via) in lst if via == 'palavra-chave']
    # só os achados por palavra-chave (as citações com capítulo já estão nos arquivos dos capítulos)
    if tr:
        P.gravar_cap(1, 'padres-sobre-neemias-o-livro-e-a-pessoa', 'Os Padres e medievais sobre Neemias, o copeiro e reconstrutor dos muros, e sobre o livro', 'Vários Padres e autores medievais latinos', O, tr, curto='Padres',
                     extra_cob=' (Neemias como pessoa e o livro «II Esdrae»; sem citação de capítulo)',
                     nota_extra='Aqui só os parágrafos achados por palavra-chave que falam de Neemias como pessoa ou do livro; as citações «II Esdr. N» estão nos arquivos de cada capítulo.')
        n = len({t[0] for t in tr})
        print(len(tr), 'trechos de', n, 'obras')
    C.pista(1, G, 'Os Padres sobre Neemias como pessoa (copeiro do rei, reconstrutor dos muros, figura de Cristo ou do bispo que restaura a Igreja) e sobre o livro «II Esdrae»: ' + ('ver `padres-sobre-neemias-o-livro-e-a-pessoa.md` neste capítulo (APROXIMADO).' if tr else 'nada achado.'))
    for cap in C.CAPS:
        if cap != 1 or not tr:
            C.ausente(cap, G, 'Menções a Neemias e ao livro (sem citação de capítulo): ver o arquivo do cap. 1.')
    C.gravar_extras(G)
    C.finalizar()
    P.registrar(G, 'Padres sobre o livro e a pessoa de Neemias (sem capítulo)', [1] if tr else [], f'{len(tr)} trechos no cap. 1; palavra-chave APROXIMADA')
