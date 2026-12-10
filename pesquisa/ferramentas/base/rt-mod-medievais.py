"""Latinos medievais (séc. VIII–XII), passagens que citam Rute fora de comentários contínuos (PL, Corpus Corporum). Grupo `modernos-medievais`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-mod-medievais.py

Obras já no cache de outros livros (idno do Corpus Corporum), cortadas como em `_rute_mod_passagens.py`: Alcuíno 8681, Haymo (Isaías) 9072, Pascásio Radberto (Mateus) 9114,
Pedro Damião 10045/10066, Bruno de Segni 10809/21403, Ruperto (Mateus, profetas menores, De div. officiis) 10879/10877/10897, Hugo de S. Vítor 11082/11087, Hugo de Fouilloy 11070,
Honório 10990, Gerhoh 11485/11474/11469, Pedro Venerável 11411, Pedro de Celle 11625, Pedro de Blois 11723, Hervé 11181. Os comentários contínuos a Rute (Rábano, Ruperto, Hugo, Comestor…) são do grupo latinos.
Arquivo: medievais-passagens-sobre-rute.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_mod_passagens as P

OBRAS = {
    8681: ('Alcuíno, Interpretationes nominum Hebraicorum', 100), 9072: ('Haymo de Halberstadt, Commentaria in Isaiam', 116),
    9114: ('Pascásio Radberto, Expositio in Matthaeum', 120), 10045: ('São Pedro Damião, Epistolae', 144), 10066: ('São Pedro Damião, Collectanea in Vetus Testamentum', 145),
    10809: ('Bruno de Segni, Commentaria in Lucam', 165), 21403: ('Bruno de Segni, Expositio in Pentateuchum', 164),
    10879: ('Ruperto de Deutz, Commentarius in Matthaeum', 168), 10877: ('Ruperto de Deutz, Commentaria in XII prophetas minores', 168), 10897: ('Ruperto de Deutz, De divinis officiis', 170),
    11082: ('Hugo de São Vítor, De sacramentis', 176), 11087: ('Hugo de São Vítor, Eruditio didascalica', 176), 11070: ('Hugo de Fouilloy, De claustro animae', 176),
    10990: ('Honório de Autun, Gemma animae', 172), 11485: ('Gerhoh de Reichersberg, Liber de aedificio Dei', 194), 11474: ('Gerhoh de Reichersberg, Commentarius aureus in Psalmos', 193),
    11469: ('Gerhoh de Reichersberg, Commentarius aureus in Psalmos (2)', 193), 11411: ('Pedro, o Venerável, Adversus Petrobrusianos', 189),
    11625: ('Pedro de Celle, Sermones', 202), 11723: ('Pedro de Blois, Sermones', 207), 11181: ('Hervé de Bourg-Dieu, Commentaria in Isaiam', 181),
}
if __name__ == '__main__':
    P.rodar('modernos-medievais', 'medievais-passagens-sobre-rute', 'Latinos medievais, passagens sobre Rute (Alcuíno a Pedro de Blois)',
            'Vários autores latinos medievais (Alcuíno, Haymo, Pascásio, Pedro Damião, Bruno de Segni, Ruperto, Hugo de São Vítor, Honório, Gerhoh, Pedro Venerável, Pedro de Celle, Pedro de Blois)',
            'Medievais', OBRAS, por_obra=2,
            nota_extra='Autor e obra de cada trecho estão no rótulo; os volumes da PL vão de 100 a 207. Interpretationes nominum Hebraicorum (Alcuíno) traz as etimologias de Noemi, Rute, Booz etc.')
