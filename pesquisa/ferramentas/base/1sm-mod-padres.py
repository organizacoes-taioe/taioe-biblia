"""Outros Padres latinos, passagens sobre I Samuel (PL, Corpus Corporum), por capítulo. Grupo `mod-padres`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-mod-padres.py

Não-comentários contínuos (estes são do grupo dos latinos; ficam de fora: Gregório Magno In primum Regum 21352, Beda, Rábano, Glosa, Isidoro Quaestiones in Vetus Testamentum 21433).
Obras (idno do Corpus Corporum): Tertuliano (De anima: Samuel e a pitonisa), Cipriano (De oratione dominica 125: a oração de Ana; Testimonia), Hilário, Zeno, Cromácio, Gaudêncio,
Cassiano (Collationes, Institutiones), Leão Magno, Crisólogo, Salviano, Máximo de Turim, Cesário de Arles, Fulgêncio, Paulino de Nola, Prudêncio, Cassiodoro (Expositio in Psalterium 21404: títulos),
Ambrosiaster, Gregório Magno (Moralia 8054 e 21427, Hom. Evang. 8053, Hom. Ez. 21412, Regra pastoral 21435, Dialogi 8063, Cartas 8064), Isidoro (Sententiae, Etymologiae, De ortu et obitu Patrum).
O rótulo de cada trecho traz o autor e a obra. Arquivo: padres-passagens-sobre-1samuel.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_mod_passagens as P

OBRAS = {
    63: ('Tertuliano, Adversus Marcionem', 2), 74: ('Tertuliano, De pudicitia', 2), 72: ('Tertuliano, De monogamia', 2), 62: ('Tertuliano, Adversus Iudaeos', 2),
    71: ('Tertuliano, De ieiunio', 2), 44: ('Tertuliano, De baptismo', 1), 69: ('Tertuliano, De exhortatione castitatis', 2),
    21445: ('São Cipriano, Testimonia adversus Iudaeos', 4), 121: ('São Cipriano, De lapsis', 4), 128: ('São Cipriano, De zelo et livore', 4),
    21450: ('Santo Hilário, Tractatus super psalmos', 9), 6863: ('Santo Hilário, Commentarius in Matthaeum', 9),
    7084: ('São Cromácio, Tractatus in Matthaeum', 20), 7088: ('São Gaudêncio de Bréscia, Sermones', 20),
    7530: ('Cassiano, Collationes', 49), 7531: ('Cassiano, De coenobiorum institutis', 49), 7630: ('São Leão Magno, Epistolae', 54),
    7631: ('São Leão Magno, Sermones', 54), 7597: ('São Pedro Crisólogo, Sermones', 52), 7622: ('Salviano, De gubernatione Dei', 53),
        8205: ('Santo Isidoro, De ecclesiasticis officiis', 83), 8206: ('Santo Isidoro, De fide catholica contra Iudaeos', 83), 8218: ('Santo Isidoro, Sententiae', 83),
    8679: ('Alcuíno, Epistolae', 100), 8680: ('Alcuíno, In Evangelium Ioannis', 100),
    125: ('São Cipriano, De oratione dominica', 4), 15040: ('São Cipriano, Testimonia ad Quirinum [CSEL]', 4), 118: ('São Cipriano, De bono patientiae', 4), 124: ('São Cipriano, De opere et eleemosynis', 4),
    130: ('São Cipriano, Epistolae', 4),
    21404: ('Cassiodoro, Expositio in Psalterium', 70), 6864: ('Santo Hilário, Commentarius in psalmos', 9), 15029: ('Ambrosiaster, Quaestiones veteris et novi testamenti [CSEL]', 35), 6984: ('Ambrosiaster, Commentaria in I Corinthios', 17),
    6990: ('Ambrosiaster, Commentaria in Romanos', 17), 7652: ('São Máximo de Turim, Homiliae', 57), 7653: ('São Máximo de Turim, Sermones', 57), 7852: ('São Cesário de Arles, Sermones', 67),
    7816: ('São Fulgêncio de Ruspe, Sermones', 65), 7718: ('São Paulino de Nola, Epistolae', 61), 7700: ('Prudêncio, Carmina', 59), 7557: ('Cassiano, De incarnatione Christi', 50),
    7651: ('São Máximo de Turim, Expositiones de capitulis evangeliorum', 57), 8212: ('Santo Isidoro, Epistolae', 83), 8213: ('Santo Isidoro, Historia de regibus', 83), 8214: ('Santo Isidoro, Liber numerorum', 83),
    8209: ('Santo Isidoro, De ortu et obitu Patrum', 83), 8210: ('Santo Isidoro, De viris illustribus', 83), 8216: ('Santo Isidoro, Quaestiones de Veteri et Novo Testamento', 83),
    8178: ('Santo Isidoro, Etymologiae', 82), 6871: ('Santo Hilário, De Trinitate', 10), 6894: ('São Zeno de Verona, Tractatus', 11),
}
if __name__ == '__main__':
    P.rodar('mod-padres', 'padres-passagens-sobre-1samuel', 'Padres latinos, passagens sobre I Samuel (Tertuliano a Isidoro)',
            'Vários Padres latinos (Tertuliano, Cipriano, Hilário, Cassiano, Leão, Crisólogo, Gregório, Cassiodoro, Isidoro)', 'Padres', OBRAS, por_obra=3,
            nota_extra='O autor e a obra de cada trecho estão no rótulo (volumes da PL no rótulo: Tertuliano PL 1–2; Cipriano PL 4; Hilário PL 9; Leão PL 54; Gregório PL 75–77; Cassiodoro PL 70; Isidoro PL 82–83).')
