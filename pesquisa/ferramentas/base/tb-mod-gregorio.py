"""São Gregório Magno, passagens sobre Tobias (PL, Corpus Corporum), por capítulo (Tb 1–14). Grupo `mod-gregorio`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/tb-mod-gregorio.py

Por citação de Migne «(Tob. N, v)» / «Tob. N» e palavra-chave (APROXIMADO; _tobias_mod_passagens.py). Numeração de Migne = Vulgata de Jerônimo (capítulo quase sempre igual ao nosso). Arquivo: gregorio-passagens-sobre-tobias.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_mod_passagens as P

OBRAS = {
    8054: ('Moralia in Job (parte 2, PL 76)', 76), 21427: ('Moralia in Job (parte 1, PL 75)', 75), 8053: ('Homiliae in Evangelia', 76), 21412: ('Homiliae in Ezechielem', 76),
    21435: ('Regula pastoralis', 77), 8063: ('Dialogi', 77), 8064: ('Epistolae', 77), 8104: ('Expositio in psalmos poenitentiales', 79), 8105: ('Expositio super Cantica canticorum', 79),
}
if __name__ == '__main__':
    P.rodar('mod-gregorio', 'gregorio-passagens-sobre-tobias', 'São Gregório Magno, passagens sobre Tobias (outras obras)',
            'São Gregório Magno (c. 540–604)', 'Gregório', OBRAS, por_obra=8,
            nota_extra='Gregório não comentou Tobias. Esperados: Moralia in Job (o cão de Tobias que festeja; o peixe e o fel; a cegueira de Tobias), Homiliae in Evangelia, Regula pastoralis e Epistolae.')
