"""Latinos medievais (séc. VIII–XII), passagens que citam II Samuel fora de comentários contínuos (PL, Corpus Corporum). Grupo `mod-medievais`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-mod-medievais.py

Obras (Ruperto In Reg. fica com o grupo latino) (idno do Corpus Corporum), cortadas como em `_2samuel_mod_passagens.py`: Alcuíno 8681, Haymo (Isaías) 9072, Pascásio Radberto (Mateus) 9114,
Pedro Damião 10045/10066, Bruno de Segni 10809/21403, Ruperto (Mateus, profetas menores, De div. officiis) 10879/10877/10897, Hugo de S. Vítor 11082/11087, Hugo de Fouilloy 11070,
Honório 10990, Gerhoh 11485/11474/11469, Pedro Venerável 11411, Pedro de Celle 11625, Pedro de Blois 11723, Hervé 11181. Os comentários contínuos a II Samuel (Rábano, Ruperto, Hugo, Comestor…) são do grupo latinos.
Arquivo: medievais-passagens-sobre-2samuel.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_mod_passagens as P

OBRAS = {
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
    P.rodar('mod-medievais', 'medievais-passagens-sobre-2samuel', 'Latinos medievais, passagens sobre II Samuel (Alcuíno a Pedro de Blois)',
            'Vários autores latinos medievais (Alcuíno, Haymo, Pascásio, Pedro Damião, Bruno de Segni, Ruperto, Hugo de São Vítor, Honório, Gerhoh, Pedro Venerável, Pedro de Celle, Pedro de Blois)',
            'Medievais', OBRAS, por_obra=2,
            nota_extra='Autor e obra de cada trecho estão no rótulo; os volumes da PL vão de 100 a 207. Interpretationes nominum Hebraicorum (Alcuíno) traz as etimologias de Absalão, Betsabé, Urias etc.')
