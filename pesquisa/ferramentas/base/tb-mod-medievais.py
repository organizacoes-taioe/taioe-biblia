"""Latinos medievais, passagens sobre Tobias (PL, Corpus Corporum), por capítulo (Tb 1–14). Grupo `mod-medievais`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/tb-mod-medievais.py

Por citação de Migne «(Tob. N, v)» / «Tob. N» e palavra-chave (APROXIMADO; _tobias_mod_passagens.py). Numeração de Migne = Vulgata de Jerônimo (capítulo quase sempre igual ao nosso). Arquivo: medievais-passagens-sobre-tobias.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_mod_passagens as P

OBRAS = {
    8464: ('São Beda, De templo Salomonis', 91), 8463: ('São Beda, De tabernaculo et vasis eius', 91), 8466: ('São Beda, Hexaemeron', 91), 8469: ('São Beda, In Evangelium S. Ioannis', 92), 8470: ('São Beda, In Evangelium S. Lucae', 92),
    8492: ('São Beda, Super epistolas catholicas', 93), 8509: ('São Beda, Homiliae', 94), 8527: ('São Beda, Historia ecclesiastica', 95),
    8681: ('Alcuíno, Interpretationes nominum Hebraicorum', 100), 9072: ('Haymo de Halberstadt, Commentaria in Isaiam', 116),
    9114: ('Pascásio Radberto, Expositio in Matthaeum', 120), 10045: ('São Pedro Damião, Epistolae', 144), 10066: ('São Pedro Damião, Collectanea in Vetus Testamentum', 145),
    10809: ('Bruno de Segni, Commentaria in Lucam', 165), 21403: ('Bruno de Segni, Expositio in Pentateuchum', 164),
    10879: ('Ruperto de Deutz, Commentarius in Matthaeum', 168), 10877: ('Ruperto de Deutz, Commentaria in XII prophetas minores', 168), 10897: ('Ruperto de Deutz, De divinis officiis', 170),
    11082: ('Hugo de São Vítor, De sacramentis', 176), 11087: ('Hugo de São Vítor, Eruditio didascalica', 176), 11070: ('Hugo de Fouilloy, De claustro animae', 176),
    10990: ('Honório de Autun, Gemma animae', 172), 11485: ('Gerhoh de Reichersberg, Liber de aedificio Dei', 194), 11474: ('Gerhoh de Reichersberg, Commentarius aureus in Psalmos', 193),
    11469: ('Gerhoh de Reichersberg, Commentarius aureus in Psalmos (2)', 193), 11411: ('Pedro, o Venerável, Adversus Petrobrusianos', 189),
    11625: ('Pedro de Celle, Sermones', 202), 11723: ('Pedro de Blois, Sermones', 207), 11181: ('Hervé de Bourg-Dieu, Commentaria in Isaiam', 181),
    10940: ('Hildeberto de Lavardin, Sermones', 171), 10622: ('Santo Anselmo, Homiliae et exhortationes', 158), 11115: ('Pedro Abelardo, Epistolae', 178), 11703: ('Tomás Cisterciense, Commentaria in Cantica canticorum', 206), 10606: ('Santo Anselmo, Cur Deus homo', 158), 10381: ('Rufino, De bono pacis', 21),
}
if __name__ == '__main__':
    P.rodar('mod-medievais', 'medievais-passagens-sobre-tobias', 'Latinos medievais, passagens sobre Tobias (Alcuíno a Pedro de Blois)',
            'Vários autores latinos medievais (Alcuíno, Beda fora do comentário, Haymo, Pascásio, Pedro Damião, Bruno de Segni, Ruperto, Hugo de São Vítor, Honório, Gerhoh, Pedro Venerável, Pedro de Celle, Pedro de Blois)', 'Medievais', OBRAS, por_obra=2,
            nota_extra='Autor e obra de cada trecho estão no rótulo; volumes da PL de 91 a 207. Beda: as homilias e as demais obras, FORA do comentário Super Tobiam (que é do grupo dos latinos). Alcuíno (Interpretationes nominum Hebraicorum traz a etimologia de Tobias), Ruperto, Hugo de São Vítor, Pedro Damião (De eleemosyna) citam Tobias.')
