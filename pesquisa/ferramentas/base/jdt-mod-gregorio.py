"""São Gregório Magno, passagens sobre Judite (PL, Corpus Corporum), por capítulo (Jdt 1–16). Grupo `mod-gregorio`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jdt-mod-gregorio.py

Por citação de Migne «(Judith. N, v)» / «Judith N» e palavra-chave (APROXIMADO; _judite_mod_passagens.py). Numeração de Migne = Vulgata de Jerônimo (capítulo quase sempre igual ao nosso). Arquivo: gregorio-passagens-sobre-judite.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _judite_mod_passagens as P

OBRAS = {
    8054: ('Moralia in Job (parte 2, PL 76)', 76), 21427: ('Moralia in Job (parte 1, PL 75)', 75), 8053: ('Homiliae in Evangelia', 76), 21412: ('Homiliae in Ezechielem', 76),
    21435: ('Regula pastoralis', 77), 8063: ('Dialogi', 77), 8064: ('Epistolae', 77), 8104: ('Expositio in psalmos poenitentiales', 79), 8105: ('Expositio super Cantica canticorum', 79),
}
if __name__ == '__main__':
    P.rodar('mod-gregorio', 'gregorio-passagens-sobre-judite', 'São Gregório Magno, passagens sobre Judite (outras obras)',
            'São Gregório Magno (c. 540–604)', 'Gregório', OBRAS, por_obra=8,
            nota_extra='Gregório não comentou Judite. Esperados: Moralia in Job, Homiliae in Ezechielem, Regula pastoralis e Epistolae (Judite e Holofernes como a alma e o diabo; a viúva forte).')
