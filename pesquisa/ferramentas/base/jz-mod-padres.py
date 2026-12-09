"""Outros Padres latinos, passagens sobre Juízes (PL, Corpus Corporum), por capítulo. Grupo `modernos-padres`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-mod-padres.py

Não-comentários (Juízes comentado está no grupo dos latinos). Obras (idno do Corpus Corporum): Tertuliano, Cipriano, Hilário, Zeno, Cromácio, Gaudêncio,
Cassiano, Leão Magno, Crisólogo, Salviano, Gregório Magno (Moralia 8054 e 21427, Hom. Evang. 8053, Hom. Ez. 21412, Regra pastoral 21435 com Gedeão,
Sansão e o velo; Cartas 8064; Dialogi 8063), Beda, Isidoro, Alcuíno. Arquivo: padres-passagens-sobre-juizes.md.
O rótulo de cada trecho traz o autor e a obra.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_mod_passagens as P

OBRAS = {
    63: ('Tertuliano, Adversus Marcionem', 2), 74: ('Tertuliano, De pudicitia', 2), 72: ('Tertuliano, De monogamia', 2), 62: ('Tertuliano, Adversus Iudaeos', 2),
    71: ('Tertuliano, De ieiunio', 2), 44: ('Tertuliano, De baptismo', 1), 69: ('Tertuliano, De exhortatione castitatis', 2),
    21445: ('São Cipriano, Testimonia adversus Iudaeos', 4), 121: ('São Cipriano, De lapsis', 4), 128: ('São Cipriano, De zelo et livore', 4),
    21450: ('Santo Hilário, Tractatus super psalmos', 9), 6863: ('Santo Hilário, Commentarius in Matthaeum', 9),
    6894: ('São Zeno de Verona, Tractatus', 11), 7084: ('São Cromácio, Tractatus in Matthaeum', 20), 7088: ('São Gaudêncio de Bréscia, Sermones', 20),
    7530: ('Cassiano, Collationes', 49), 7531: ('Cassiano, De coenobiorum institutis', 49), 7630: ('São Leão Magno, Epistolae', 54),
    7631: ('São Leão Magno, Sermones', 54), 7597: ('São Pedro Crisólogo, Sermones', 52), 7622: ('Salviano, De gubernatione Dei', 53),
    8054: ('São Gregório Magno, Moralia II', 75), 21427: ('São Gregório Magno, Moralia', 76), 8053: ('São Gregório Magno, Homiliae in Evangelia', 76),
    21412: ('São Gregório Magno, Homiliae in Ezechielem', 76), 21435: ('São Gregório Magno, Regula pastoralis', 77), 8064: ('São Gregório Magno, Epistolae', 77),
    8509: ('São Beda, Homiliae', 94), 8470: ('São Beda, In Evangelium S. Lucae', 92), 8469: ('São Beda, In Evangelium S. Ioannis', 92),
    8466: ('São Beda, Hexaemeron', 91), 8492: ('São Beda, Super epistolas catholicas', 93), 8527: ('São Beda, Historia ecclesiastica', 95),
    8205: ('Santo Isidoro, De ecclesiasticis officiis', 83), 8206: ('Santo Isidoro, De fide catholica contra Iudaeos', 83), 8218: ('Santo Isidoro, Sententiae', 83),
    8679: ('Alcuíno, Epistolae', 100), 8680: ('Alcuíno, In Evangelium Ioannis', 100),
}
AUTOR = {  # prefixo do nome da obra -> autor curto, para o rótulo
    8063: ('São Gregório Magno, Dialogi', 77),
}
if __name__ == '__main__':
    P.rodar('modernos-padres', 'padres-passagens-sobre-juizes', 'Padres latinos, passagens sobre Juízes (Tertuliano a Alcuíno)',
            'Vários Padres latinos (Tertuliano, Cipriano, Hilário, Cassiano, Leão, Crisólogo, Gregório, Beda, Isidoro, Alcuíno)', 'Padres', OBRAS, por_obra=3,
            nota_extra='O autor e a obra de cada trecho estão no rótulo (os volumes da PL no cabeçalho são os de cada obra; Tertuliano: PL 1–2; Cipriano: PL 4; Hilário: PL 9; Leão: PL 54; Gregório: PL 75–77; Beda: PL 91–95).')
