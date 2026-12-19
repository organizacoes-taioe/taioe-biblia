"""Padres latinos, passagens sobre Tobias (PL, Corpus Corporum), por capítulo (Tb 1–14). Grupo `mod-padres`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/tb-mod-padres.py

Por citação de Migne «(Tob. N, v)» / «Tob. N» e palavra-chave (APROXIMADO; _tobias_mod_passagens.py). Numeração de Migne = Vulgata de Jerônimo (capítulo quase sempre igual ao nosso). Arquivo: padres-passagens-sobre-tobias.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_mod_passagens as P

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
    8178: ('Santo Isidoro, Etymologiae', 82), 21433: ('Santo Isidoro, Quaestiones in Veterum Testamentum', 83), 10085: ('São Pedro Damião, De eleemosyna ad Mainardum', 145), 6871: ('Santo Hilário, De Trinitate', 10), 6894: ('São Zeno de Verona, Tractatus', 11),
}
if __name__ == '__main__':
    P.rodar('mod-padres', 'padres-passagens-sobre-tobias', 'Padres latinos, passagens sobre Tobias (Tertuliano a Isidoro)',
            'Vários Padres latinos (Tertuliano, Cipriano, Hilário, Cassiano, Leão, Crisólogo, Gregório, Cassiodoro, Isidoro)', 'Padres', OBRAS, por_obra=6,
            nota_extra='O autor e a obra de cada trecho estão no rótulo (PL 1–2 Tertuliano; 4 Cipriano; 9 Hilário; 54 Leão; 70 Cassiodoro; 82–83 Isidoro). Esperados: Cipriano, De opere et eleemosynis (cita Tb 4 e 12 longamente) e Testimonia III (Tb 4,7-11.16; 12,8-9); Tertuliano (De oratione, o preceito «Quod tibi non vis fieri»; De patientia); Cassiano; Cassiodoro (Complexiones; Tobias entre os livros).')
