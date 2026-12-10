"""São Jerônimo, passagens sobre Rute (PL 22–26, Corpus Corporum), por capítulo. Grupo `modernos-jeronimo`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-mod-jeronimo.py

Jerônimo não comentou Rute (só o texto da Vulgata). Passagens de ~25 obras por nota de Migne «(Ruth N, v)» e palavra-chave
(_rute_mod_passagens.py), APROXIMADO: Epistolae 7132, comentários a Isaías 7170, Ezequiel 21347, Mateus 7191, Jeremias 7171, profetas menores,
Efésios, Gálatas, Tito, Filêmon, Eclesiastes 7151, Dialogus contra Pelagianos 7158, c. Luciferianos 7157, Adv. Iovinianum 7149, De virginitate B. Mariae 7155.
Arquivo: jeronimo-passagens-sobre-rute.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_mod_passagens as P

OBRAS = {
    21373: ('De nominibus Hebraicis', 23), 7140: ('[pseudo-Jerônimo] Quaestiones Hebraicae in Regum', 23), 7248: ('Evangelium secundum Matthaeum (Vulgata e prólogo)', 29), 7156: ('De viris illustribus', 23),
    7155: ('De virginitate B. Mariae', 23), 7153: ('Contra Vigilantium', 23), 7152: ('Contra Ioannem Hierosolymitanum', 23), 7154: ('De situ et nominibus locorum Hebraicorum', 23),
    7132: ('Epistolae', 22), 7170: ('Commentaria in Isaiam', 24), 21347: ('Commentaria in Ezechielem', 25), 7191: ('Commentaria in Matthaeum', 26),
    7171: ('Commentaria in Jeremiam', 24), 21350: ('Commentaria in Osee', 25), 21345: ('Commentaria in Amos', 25), 21349: ('Commentaria in Michaeam', 25),
    7179: ('Commentaria in Naum', 25), 7174: ('Commentaria in Abacuc', 25), 7180: ('Commentaria in Sophoniam', 25), 7176: ('Commentaria in Aggaeum', 25),
    7181: ('Commentaria in Zachariam', 25), 7178: ('Commentaria in Malachiam', 25), 7186: ('Commentaria in Epistolam ad Ephesios', 26),
    7187: ('Commentaria in Epistolam ad Galatas', 26), 7189: ('Commentaria in Epistolam ad Titum', 26), 7188: ('Commentaria in Epistolam ad Philemonem', 26),
    7151: ('Commentarius in Ecclesiasten', 23), 7158: ('Dialogus contra Pelagianos', 23), 7157: ('Dialogus contra Luciferianos', 23),
    7149: ('Adversus Jovinianum', 23), 7155: ('De virginitate B. Mariae (adv. Helvidium)', 23),
}
if __name__ == '__main__':
    P.rodar('modernos-jeronimo', 'jeronimo-passagens-sobre-rute', 'São Jerônimo, passagens sobre Rute',
            'São Jerônimo (c. 347–420)', 'Jerônimo', OBRAS, por_obra=4,
            nota_extra='Jerônimo não comentou Rute (só a tradução da Vulgata e o prólogo dos livros históricos); as cartas e os comentários (Mateus 1,5; Ep. 54 e 123 sobre viuvez e segundas núpcias; Adv. Iovinianum) citam Rute, Noemi e Booz em passagens paralelas.')
