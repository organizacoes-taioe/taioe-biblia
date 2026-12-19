"""São Gregório Magno, passagens sobre Neemias (PL, Corpus Corporum), por capítulo (Ne 1–13). Grupo `mod-gregorio`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ne-mod-gregorio.py

Por citação de Migne «(I Esdr. N, v)» / «Esdr. N» e palavra-chave (APROXIMADO; _neemias_mod_passagens.py). «III Esdr.» (apócrifo) só como pista; «I Esdr.» (Esdras) fora. Numeração Vulgata convertida para NV/hebraico. Arquivo: gregorio-passagens-sobre-neemias.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_mod_passagens as P

OBRAS = {
    8054: ('Moralia in Job (parte 2, PL 76)', 76), 21427: ('Moralia in Job (parte 1, PL 75)', 75), 8053: ('Homiliae in Evangelia', 76), 21412: ('Homiliae in Ezechielem', 76),
    21435: ('Regula pastoralis', 77), 8063: ('Dialogi', 77), 8064: ('Epistolae', 77), 8104: ('Expositio in psalmos poenitentiales', 79), 8105: ('Expositio super Cantica canticorum', 79),
}
if __name__ == '__main__':
    P.rodar('mod-gregorio', 'gregorio-passagens-sobre-neemias', 'São Gregório Magno, passagens sobre Neemias (outras obras)',
            'São Gregório Magno (c. 540–604)', 'Gregório', OBRAS, por_obra=8,
            nota_extra='Gregório não comentou Neemias. Moralia in Job, Homiliae in Ezechielem, Regula pastoralis e Epistolae citam «II Esdr.» ou nomeiam Neemias (muros, obra e espada, usura).')
