"""São Gregório Magno, passagens sobre I Macabeus (PL, Corpus Corporum), por capítulo (1 Mc 1–16). Grupo `mod-gregorio`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1mc-mod-gregorio.py

Por citação de Migne «(I Machab. N, v)» e palavra-chave (APROXIMADO; _1macabeus_mod_passagens.py). Numeração de Migne = Vulgata (capítulos iguais aos nossos). Arquivo: gregorio-passagens-sobre-1macabeus.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1macabeus_mod_passagens as P

OBRAS = {
    8054: ('Moralia in Job (parte 2, PL 76)', 76), 21427: ('Moralia in Job (parte 1, PL 75)', 75), 8053: ('Homiliae in Evangelia', 76), 21412: ('Homiliae in Ezechielem', 76),
    21435: ('Regula pastoralis', 77), 8063: ('Dialogi', 77), 8064: ('Epistolae', 77), 8104: ('Expositio in psalmos poenitentiales', 79), 8105: ('Expositio super Cantica canticorum', 79),
}
OBRAS.update({7835: ('Prolegomena', 75), 8103: ('Concordia testimoniorum S. Scripturae', 79), 8093: ('Liber responsalis', 78), 21352: ('Commentarii in librum I Regum', 79)})

if __name__ == '__main__':
    P.rodar('mod-gregorio', 'gregorio-passagens-sobre-1macabeus', 'São Gregório Magno, passagens sobre I Macabeus (outras obras)',
            'São Gregório Magno (c. 540–604)', 'Gregório', OBRAS, por_obra=8,
            nota_extra='Gregório não comentou I Macabeus; esperados: Moralia, Homiliae in Ezechielem, Regula pastoralis e Epistolae (citações de 1 Mc 2, 3, 6, 9, 12).')
