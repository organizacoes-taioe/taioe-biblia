"""Padres latinos (Tertuliano, Cipriano, Hilário, Cassiano, Leão, Crisólogo, Fulgêncio, Cassiodoro, Isidoro…), passagens sobre Jó (PL, Corpus Corporum).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jo-mod-padres.py

Corte por citação de Migne «(Job. N, v)» e frase da Nova Vulgata (APROXIMADO; jo-mod-comum.py). Grupo `mod`.
"""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_sp = importlib.util.spec_from_file_location("M", os.path.join(os.path.dirname(os.path.abspath(__file__)), "jo-mod-comum.py"))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)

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
    7816: ('São Fulgêncio de Ruspe, Sermones', 65), 7718: ('São Paulino de Nola, Epistolae', 61), 7557: ('Cassiano, De incarnatione Christi', 50),
    7651: ('São Máximo de Turim, Expositiones de capitulis evangeliorum', 57), 8212: ('Santo Isidoro, Epistolae', 83), 8213: ('Santo Isidoro, Historia de regibus', 83), 8214: ('Santo Isidoro, Liber numerorum', 83),
    8209: ('Santo Isidoro, De ortu et obitu Patrum', 83), 8210: ('Santo Isidoro, De viris illustribus', 83), 8216: ('Santo Isidoro, Quaestiones de Veteri et Novo Testamento', 83),
    8178: ('Santo Isidoro, Etymologiae', 82), 21433: ('Santo Isidoro, Quaestiones in Veterum Testamentum', 83), 6871: ('Santo Hilário, De Trinitate', 10), 6894: ('São Zeno de Verona, Tractatus', 11),
    # Tertuliano (PL 1-2): a viuvez e a castidade (De cultu feminarum, Ad uxorem, De virginibus velandis, De fuga in persecutione, Adversus Marcionem, De anima)
    42: ('Tertuliano, Ad uxorem', 1), 45: ('Tertuliano, De cultu feminarum', 1), 76: ('Tertuliano, De virginibus velandis', 2), 70: ('Tertuliano, De fuga in persecutione', 2),
    66: ('Tertuliano, De anima', 2), 67: ('Tertuliano, De carne Christi', 2), 75: ('Tertuliano, De resurrectione carnis', 2), 46: ('Tertuliano, De idololatria', 1), 68: ('Tertuliano, De corona militis', 2),
    # Fulgêncio de Ruspe (PL 65): Epistolae (Ep. 2 a Gala, a viúva), Sermones, Instrumenta fidei, Libri ad Monimum e ad Trasimundum
    7809: ('São Fulgêncio de Ruspe, Epistolae', 65), 7815: ('São Fulgêncio de Ruspe, Sermones inediti', 65), 7810: ('São Fulgêncio de Ruspe, Instrumenta fidei', 65), 7811: ('São Fulgêncio de Ruspe, Libri ad Monimum', 65),
    7812: ('São Fulgêncio de Ruspe, Libri ad Trasimundum', 65), 7807: ('São Fulgêncio de Ruspe, De remissione peccatorum', 65), 7808: ('São Fulgêncio de Ruspe, De veritate praedestinationis', 65),
    # Cipriano (PL 4): De habitu virginum, De mortalitate, Epistolae, etc.; Rufino de Aquileia (PL 21): Commentarius in Symbolum (o cânon); Ênodio (PL 63)
    94: ('São Cipriano, Epistola', 4), 95: ('São Cipriano, Epistolae 1', 4), 96: ('São Cipriano, Epistolae de baptismate haereticorum', 4), 117: ('São Cipriano, Ad Demetrianum', 4), 119: ('São Cipriano, De habitu virginum', 4),
    120: ('São Cipriano, De idolorum vanitate', 4), 122: ('São Cipriano, De laude martyrii', 4), 123: ('São Cipriano, De mortalitate', 4), 126: ('São Cipriano, De spectaculis', 4), 127: ('São Cipriano, De unitate ecclesiae', 4), 129: ('São Cipriano, Epistola de exhortatione martyrii', 4),
    7117: ('Rufino de Aquileia, Apologia ad Anastasium', 21), 7118: ('Rufino de Aquileia, Apologia in Sanctum Hieronymum', 21), 7119: ('Rufino de Aquileia, Commentarius in Symbolum apostolorum', 21), 7120: ('Rufino de Aquileia, Historia ecclesiastica', 21),
    7121: ('Rufino de Aquileia, Historia monachorum', 21), 21363: ('Rufino de Aquileia, De benedictionibus patriarcharum', 21),
    7754: ('Santo Ênodio de Pavia, Dictiones', 63), 7755: ('Santo Ênodio de Pavia, Epistolae', 63), 7759: ('Santo Ênodio de Pavia, Paraenesis didascalia', 63), 7763: ('Santo Ênodio de Pavia, Vita B. Epiphanii', 63),
    # Isidoro de Sevilha (PL 82-83)
    8202: ('Santo Isidoro, Allegoriae sacrae Scripturae', 83), 8215: ('Santo Isidoro, Prooemia in libros Veteris ac Novi Testamenti', 83), 8211: ('Santo Isidoro, Differentiae', 83),
    8214: ('Santo Isidoro, Liber numerorum', 83), 8203: ('Santo Isidoro, Appendix ad libros Regum', 83), 8204: ('Santo Isidoro, Chronicon', 83), 8217: ('Santo Isidoro, Regula monachorum', 83),
    8219: ('Santo Isidoro, Synonyma', 83), 8216: ('Santo Isidoro, Quaestiones de Veteri et Novo Testamento', 83), 8207: ('Santo Isidoro, De natura rerum', 83),
}

OBRAS.update({14783: ('São Cipriano, Ad Fortunatum [CSEL 3,1]', 'CSEL 3,1'), 7567: ('[Prósper?] De promissionibus et praedictionibus Dei', 51), 7648: ('[pseudo-Máximo de Turim] Sermones', 57), 6930: ('Lucífer de Cagliari, De non conveniendo cum haereticis', 13), 6931: ('Lucífer de Cagliari, De non parcendo in Deum delinquentibus', 13), 7736: ('Vigílio de Tapso, Contra Marivadum Arianum', 62), 7422: ('Severo de Menorca, Epistola', 41), 7917: ('Cassiodoro, Complexiones', 70), 7923: ('Cassiodoro, Praefatio', 70), 7684: ('[Auctor incertus] De genealogiis patriarcharum', ''), 7897: ('Primásio, Commentaria in epistolas S. Pauli', 68)})


if __name__ == "__main__":
    M.rodar('mod-padres', 'padres-passagens-sobre-iob', 'Padres latinos, passagens sobre Jó (Tertuliano a Isidoro)', 'Vários Padres latinos (Tertuliano, Cipriano, Hilário, Cassiano, Leão, Crisólogo, Fulgêncio, Cassiodoro, Isidoro, Zenão, Máximo de Turim)', 'Padres', OBRAS, por_obra=6,
            nota_extra='O autor e a obra de cada trecho estão no rótulo. Esperados: Tertuliano (De patientia; De resurrectione carnis, Jó 19,25-27), Cipriano (De bono patientiae, Ad Quirinum), Hilário (Tractatus super psalmos), Cassiano, Leão, Crisólogo, Fulgêncio, Cassiodoro (Expositio in Psalterium), Isidoro (Allegoriae; Sententiae; De ortu et obitu Patrum), Zenão de Verona (Tractatus: sobre a paciência de Jó), Máximo de Turim.')
