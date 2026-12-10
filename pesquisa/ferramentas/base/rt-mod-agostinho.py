"""Santo Agostinho, outras obras que citam Rute (PL 33–45, Corpus Corporum), por capítulo. Grupo `modernos-agostinho`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-mod-agostinho.py

O comentário de Agostinho a Rute (Quaestiones in Heptateuchum, VII) é do grupo dos latinos (se houver). Aqui, por nota de Migne «(Ruth N, v)» e palavra-chave
(APROXIMADO): De civitate Dei 21364 (Rute e Booz como figura da Igreja, nas genealogias e nas citações dispersas), Contra Faustum 7432, Contra Adimantum 21356, Contra adversarium legis 7439,
Contra Gaudentium 7458, De Trinitate 7441, De Genesi ad litteram 7302, Enarrationes 7329/21385, Tractatus in Ioannem 7323, Sermones 7334/7335/7333,
Epistolae 7300 e as obras de autoria duvidosa. Arquivo: agostinho-passagens-sobre-rute.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_mod_passagens as P

OBRAS = {
    7324: ('Quaestiones Evangeliorum', 35), 7325: ('Quaestiones XVII in Matthaeum', 35), 7342: ('Sermones de diversis', 39), 7504: ('Sermones 1', 46), 7505: ('Sermones inediti', 46),
    7513: ('Sermones 2', 46), 21440: ('Sermones dubii', 39), 7429: ('Adversus Iudaeos', 42), 7434: ('Contra Iudaeos paganos et Arianos', 42), 7443: ('De altercatione Ecclesiae et Synagogae', 42),
    7393: ('De bono viduitatis', 40), 7394: ('De cantico novo', 40), 7396: ('De coniugiis adulterinis', 40), 7410: ('De quaestionibus Dulcitii', 40), 7399: ('De diversis quaestionibus ad Simplicianum', 40),
    7400: ('De diversis quaestionibus', 40), 7433: ('Contra Fortunatum', 42), 7437: ('Contra Secundinum', 42), 7473: ('De correptione et gratia', 44), 7469: ('Sermo ad plebem Caesareensis', 43),
    7395: ('De catechizandis rudibus', 40), 7307: ('De sermone Domini in monte', 34), 7390: ('Contra mendacium', 40), 7391: ('De agone Christiano', 40),
    7432: ('Contra Faustum Manichaeum', 42), 21356: ('Contra Adimantum', 42), 7439: ('Contra adversarium legis et prophetarum', 42),
    21364: ('De civitate Dei', 41), 7329: ('Enarrationes in Psalmos (Sl 1–79)', 36), 21385: ('Enarrationes in Psalmos (Sl 80–150)', 37),
    7323: ('In Ioannis Evangelium tractatus', 35), 7334: ('Sermones de Scripturis', 38), 7335: ('Sermones de tempore', 38),
    7333: ('Sermones de Sanctis', 38), 7300: ('Epistolae', 33), 7495: ('Opus imperfectum contra secundam responsionem Iuliani', 45),
    7460: ('Contra epistolam Parmeniani', 43), 7459: ('Contra litteras Petiliani', 43), 7461: ('De baptismo contra Donatistas', 43),
    7463: ('De unico baptismo contra Petilianum', 43), 7471: ('Contra duas epistolas Pelagianorum', 44), 7470: ('Contra Iulianum', 44),
    7482: ('De spiritu et littera', 44), 7392: ('De bono coniugali', 40), 7305: ('De doctrina christiana', 34),
    7183: ('[pseudo-Agostinho] Breviarium in Psalmos', 26), 7317: ('[pseudo-Agostinho] Quaestiones Veteris et Novi Testamenti', 35),
    7338: ('[pseudo-Agostinho/Cesário] Sermones suppositii de Scripturis', 39), 7339: ('[pseudo-Agostinho] Sermones suppositii de diversis', 39),
    7337: ('[pseudo-Agostinho] Sermones suppositii de Sanctis', 39), 7315: ('[pseudo-Agostinho] De mirabilibus sacrae Scripturae', 35),
    7458: ('Contra Gaudentium', 43), 7441: ('De Trinitate', 42), 7302: ('De Genesi ad litteram', 34),
}
if __name__ == '__main__':
    P.rodar('modernos-agostinho', 'agostinho-passagens-sobre-rute', 'Santo Agostinho, passagens sobre Rute (outras obras)',
            'Santo Agostinho de Hipona (354–430) e pseudo-Agostinho', 'Agostinho', OBRAS, por_obra=3,
            nota_extra='Obras de autoria duvidosa levam «[pseudo-Agostinho]» no rótulo. Agostinho cita Rute sobretudo como figura da Igreja vinda dos gentios (Moabita) e em De civ. Dei XVIII (Rute e a genealogia de Davi); o comentário contínuo, se existe, é do grupo dos latinos.')
