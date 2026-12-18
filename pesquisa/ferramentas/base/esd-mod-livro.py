"""Os Padres latinos sobre Esdras como livro e como autor/restaurador da Lei (título do livro, «I Esdrae», Esdras escriba, a restauração dos livros sagrados, o cânon). Grupo `mod-livro`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/esd-mod-livro.py

Varre as mesmas obras dos scripts esd-mod-{agostinho,gregorio,ambrosio,jeronimo,padres,medievais} atrás de parágrafos que falam de Esdras (a pessoa ou o livro) como escriba/restaurador da Lei e dos livros, ou do livro («liber Esdrae», «libri Esdrae»),
SEM citação de capítulo (as citações «I Esdr. N» já estão nos arquivos de cada capítulo). APROXIMADO: Esdras também é nome de outros livros (III e IV Esdras; Neemias = II Esdras). Grava `padres-sobre-esdras-o-livro-e-o-escriba.md` só no cap. 7
(o escriba), com pista no cap. 1 para o livro.
"""
import importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _esdras_comum as C
import _esdras_mod_passagens as P

G = 'mod-livro'
RX = r'Esdras .{0,100}(?:scriba|restaur\w+|instaur\w+|reparav\w+|reformav\w+|libros .{0,40}(?:amissos|combust\w+|incens\w+))|(?:libros|Scripturas|legem) .{0,100}(?:restaur\w+|instaur\w+|reparav\w+) .{0,60}Esdras|liber Esdrae|libri Esdrae|libro Esdrae|Esdrae liber|\bEzras\b|in libro Esdrae|Esdram .{0,60}(?:scribam|legis doctorem)'


def obras():
    out = {}
    for k in ('agostinho', 'gregorio', 'ambrosio', 'jeronimo', 'padres', 'medievais'):
        sp = importlib.util.spec_from_file_location('m' + k, os.path.join(AQUI, f'esd-mod-{k}.py'))
        m = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(m)
        for i, v in m.OBRAS.items():
            out.setdefault(i, v)
    return out


if __name__ == '__main__':
    O = obras()
    res = P.achar(O, [(7, RX)], por_obra=2)
    tr = [(i, a, b, via) for cap, lst in res.items() for (i, a, b, via) in lst if via == 'palavra-chave']
    # só os achados por palavra-chave (as citações com capítulo já estão nos arquivos dos capítulos)
    if tr:
        P.gravar_cap(7, 'padres-sobre-esdras-o-livro-e-o-escriba', 'Os Padres e medievais sobre Esdras, o escriba e restaurador da Lei, e sobre o livro', 'Vários Padres e autores medievais latinos', O, tr, curto='Padres',
                     extra_cob=' (Esdras como escriba, restaurador da Lei e dos livros, «liber Esdrae»; sem citação de capítulo)',
                     nota_extra='Aqui só os parágrafos achados por palavra-chave que falam de Esdras como pessoa ou do livro; as citações «I Esdr. N» estão nos arquivos de cada capítulo.')
        n = len({t[0] for t in tr})
        print(len(tr), 'trechos de', n, 'obras')
    C.pista(1, G, 'Os Padres sobre o livro de Esdras como um todo e sobre Esdras escriba e restaurador da Lei (a tradição de que reescreveu os livros queimados; Esdras = autor de Crônicas): ' + ('ver `padres-sobre-esdras-o-livro-e-o-escriba.md` no cap. 7 (APROXIMADO).' if tr else 'nada achado.'))
    for cap in C.CAPS:
        if cap != 7 or not tr:
            C.ausente(cap, G, 'Menções ao livro e a Esdras como escriba (sem citação de capítulo): ver a pista do cap. 1 e o arquivo do cap. 7.')
    C.gravar_extras(G)
    C.finalizar()
    P.registrar(G, 'Padres sobre o livro e o escriba Esdras (sem capítulo)', [7] if tr else [], f'{len(tr)} trechos no cap. 7; palavra-chave APROXIMADA')
