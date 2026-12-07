"""Santo Agostinho, outras obras que citam o Levítico (PL 33–45, Corpus Corporum), por capítulo. Grupo `modernos-agostinho`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-mod-agostinho.py

As *Quaestiones in Heptateuchum* (o comentário, livro III = Levítico) são do grupo dos latinos. Aqui: Contra Faustum 7432 (Lv 11, 16, 17, 19, 21: a Lei e
o sacrifício), Contra Adimantum 21356, Contra adversarium legis 7439, De civitate Dei 21364, Enarrationes 7329/21385, Tractatus in Ioannem 7323,
Sermones 7334/7335/7333, Epistolae 7300, Opus imperfectum 7495, Contra epistolam Parmeniani 7460, Contra litteras Petiliani 7459, De baptismo 7461,
De unico baptismo 7463, Contra duas epistolas 7471, Contra Iulianum 7470, De spiritu et littera 7482, De bono coniugali 7392, De doctrina 7305 e as
obras de Agostinho duvidoso (Breviarium in Psalmos 7183, Quaestiones V. et N.T. 7317, Sermones suppositii 7338/7339/7337, De mirabilibus 7315).
Arquivo: agostinho-passagens-sobre-o-levitico.md (notas de Migne «(Levit. N, v)» e palavra-chave; APROXIMADO; Lv 5–6: conversão Vulgata→NV).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_mod_passagens as P

OBRAS = {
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
}
if __name__ == '__main__':
    P.rodar('modernos-agostinho', 'agostinho-passagens-sobre-o-levitico', 'Santo Agostinho, passagens sobre o Levítico (outras obras)',
            'Santo Agostinho de Hipona (354–430) e pseudo-Agostinho', 'Agostinho', OBRAS, por_obra=3,
            nota_extra='Obras de autoria duvidosa levam «[pseudo-Agostinho]» no rótulo. O comentário de Agostinho ao Levítico (Quaestiones in Heptateuchum, III) está no grupo dos latinos.')
