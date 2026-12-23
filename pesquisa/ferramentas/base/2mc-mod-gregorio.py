"""São Gregório Magno, passagens sobre II Macabeus (PL, Corpus Corporum), por capítulo (2 Mc 1–15). Grupo `mod-gregorio`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2mc-mod-gregorio.py

Por citação de Migne «(I Machab. N, v)» e palavra-chave (APROXIMADO; _2macabeus_mod_passagens.py). Numeração de Migne = Vulgata (capítulos iguais aos nossos). Arquivo: gregorio-passagens-sobre-2macabeus.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_mod_passagens as P

OBRAS = {
    8054: ('Moralia in Job (parte 2, PL 76)', 76), 21427: ('Moralia in Job (parte 1, PL 75)', 75), 8053: ('Homiliae in Evangelia', 76), 21412: ('Homiliae in Ezechielem', 76),
    21435: ('Regula pastoralis', 77), 8063: ('Dialogi', 77), 8064: ('Epistolae', 77), 8104: ('Expositio in psalmos poenitentiales', 79), 8105: ('Expositio super Cantica canticorum', 79),
}
OBRAS.update({7835: ('Prolegomena', 75), 8103: ('Concordia testimoniorum S. Scripturae', 79), 8093: ('Liber responsalis', 78), 21352: ('Commentarii in librum I Regum', 79)})

if __name__ == '__main__':
    P.rodar('mod-gregorio', 'gregorio-passagens-sobre-2macabeus', 'São Gregório Magno, passagens sobre II Macabeus (outras obras)',
            'São Gregório Magno (c. 540–604)', 'Gregório', OBRAS, por_obra=8,
            nota_extra='Gregório não comentou II Macabeus; esperados: Moralia (2 Mc 7, 12, 14), Homiliae in Ezechielem, Dialogi IV (a oração pelos mortos), Epistolae.')
