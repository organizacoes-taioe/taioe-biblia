"""Santo Agostinho, outras obras que citam I Reis (PL 33–46, Corpus Corporum), por capítulo. Grupo `mod-agostinho`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1rs-mod-agostinho.py

Por citação de Migne «(III Reg. N, v)» e palavra-chave (APROXIMADO; _1reis_mod_passagens.py): De civitate Dei 21364 (XVII: Salomão, Elias, a viúva de Sarepta, o cisma das dez tribos),
De divinatione daemonum 7401, Sermones (Elias, a viúva de Sarepta, Salomão, a rainha de Sabá), De diversis quaestionibus ad Simplicianum 7399 (o endurecimento, os 7000 que não dobraram o joelho), Contra Faustum 7432, Contra mendacium 7390 (o profeta mentiroso, 1 Rs 13) e De mendacio 7407,
De Genesi ad litteram 7302 (XII), De Trinitate 7441, Sermones 7334/7335/7333/7342 (Davi e Urias; Davi e Semei), Enarrationes 7329/21385 (cortadas pelo script
`1rs-mod-agostinho-salmos.py`, que pega os títulos davídicos; aqui só as citações dispersas), Tractatus in Ioannem 7323, Epistolae 7300 e as obras de autoria duvidosa.
Arquivo: agostinho-passagens-sobre-1reis.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_mod_passagens as P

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
    7397: ('De cura pro mortuis gerenda', 40), 7401: ('De divinatione daemonum', 40), 7407: ('De mendacio', 40), 7303: ('De Genesi contra Manichaeos', 34), 7304: ('De consensu Evangelistarum', 34),
    7310: ('Liber imperfectus de Genesi ad litteram', 34), 7406: ('De fide spe et charitate', 40), 7403: ('De fide et operibus', 40), 7408: ('De opere monachorum', 40), 7398: ('De disciplina Christiana', 40),
    7409: ('De patientia', 40), 7411: ('De sancta virginitate', 40), 7412: ('De utilitate jejunii', 40), 7413: ('Sermo I de symbolo', 40), 7414: ('Sermo II de symbolo', 40), 7415: ('Sermo III de symbolo', 40),
    7416: ('Sermo IV de symbolo', 40), 7336: ('[pseudo-Agostinho] Sermones dubii', 39), 7340: ('[pseudo-Agostinho] Sermones suppositii de tempore', 39),     
    7457: ('Contra Cresconium', 43), 7477: ('De natura et gratia', 44), 7476: ('De gratia et libero arbitrio', 44), 7474: ('De gestis Pelagii', 44), 7440: ('Contra epistolam Manichaei', 42),
    7435: ('Contra Maximinum', 42), 7442: ('De actis cum Felice', 42), 7318: ('[pseudo-Agostinho] Quaestiones aliae Veteris et Novi Testamenti', 35),
}
if __name__ == '__main__':
    P.rodar('mod-agostinho', 'agostinho-passagens-sobre-1reis', 'Santo Agostinho, passagens sobre I Reis (outras obras)',
            'Santo Agostinho de Hipona (354–430) e pseudo-Agostinho', 'Agostinho', OBRAS, por_obra=3,
            nota_extra='Obras de autoria duvidosa levam «[pseudo-Agostinho]» no rótulo. Agostinho trata Salomão em De civ. Dei XVII (cap. 8, 20); os 7000 que não dobraram o joelho a Baal (1 Rs 19,18) em Contra Faustum, Ep. 93 e nos sermões; o profeta de Judá enganado (1 Rs 13) em Contra mendacium.')
