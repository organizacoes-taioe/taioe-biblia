"""São Gregório Magno, passagens sobre I Crônicas (PL, Corpus Corporum), por capítulo. Grupo `mod-gregorio`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1cr-mod-gregorio.py

Por citação de Migne «(I Par. N, v)» / «I Paral. N» e palavra-chave (APROXIMADO; _1cronicas_mod_passagens.py), nas mesmas obras do script de II Reis. Numeração da Nova Vulgata (Vg 6,1-15 = hebr. 5,27-41). Arquivo: gregorio-passagens-sobre-1cronicas.md.
1 Cr 10–21 é em boa parte paralelo de 1 Sm 31 e 2 Sm 5–24: só entra o que cita I Par. ou o texto próprio de Crônicas.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1cronicas_mod_passagens as P

OBRAS = {
    8054: ('Moralia in Job (parte 2, PL 76)', 76), 21427: ('Moralia in Job (parte 1, PL 75)', 75), 8053: ('Homiliae in Evangelia', 76), 21412: ('Homiliae in Ezechielem', 76),
    21435: ('Regula pastoralis', 77), 8063: ('Dialogi', 77), 8064: ('Epistolae', 77), 8104: ('Expositio in psalmos poenitentiales', 79), 8105: ('Expositio super Cantica canticorum', 79),
}
if __name__ == '__main__':
    P.rodar('mod-gregorio', 'gregorio-passagens-sobre-1cronicas', 'São Gregório Magno, passagens sobre I Crônicas (outras obras)',
            'São Gregório Magno (c. 540–604)', 'Gregório', OBRAS, por_obra=8,
            nota_extra='Gregório não comentou I Crônicas. Aqui as citações «I Par.» nas outras obras: Moralia in Job, Homiliae in Ezechielem (o Templo de Salomão), Regula pastoralis (Davi e o recenseamento: a soberba do pastor) e Epistolae.')
