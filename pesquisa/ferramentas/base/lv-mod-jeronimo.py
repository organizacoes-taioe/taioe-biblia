"""São Jerônimo, passagens sobre o Levítico (PL 22–26, Corpus Corporum), por capítulo. Grupo `modernos-jeronimo`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-mod-jeronimo.py

Jerônimo não comentou o Levítico. Passagens de 25 obras por nota de Migne «(Levit. N, v)» e palavra-chave (_levitico_mod_passagens.py), APROXIMADO:
Epistolae 7132 (Ep. 52 a Nepociano, 64 a Fabíola, 22 etc.), Comentários a Isaías 7170, Ezequiel 21347 (muito Lv 13–14, 16, 21–22, 26), Mateus 7191, Jeremias 7171,
profetas menores (Os 21350, Am 21345, Mq 21349, Na 7179, Hab 7174, Sf 7180, Ag 7176, Zc 7181, Ml 7178), Ef 7186, Gl 7187, Tt 7189, Fm 7188, Ecl 7151,
Dialogus contra Pelagianos 7158, c. Luciferianos 7157, Adv. Iovinianum 7149, De virginitate B. Mariae 7155. Arquivo: jeronimo-passagens-sobre-o-levitico.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_mod_passagens as P

OBRAS = {
    7132: ('Epistolae', 22), 7170: ('Commentaria in Isaiam', 24), 21347: ('Commentaria in Ezechielem', 25), 7191: ('Commentaria in Matthaeum', 26),
    7171: ('Commentaria in Jeremiam', 24), 21350: ('Commentaria in Osee', 25), 21345: ('Commentaria in Amos', 25), 21349: ('Commentaria in Michaeam', 25),
    7179: ('Commentaria in Naum', 25), 7174: ('Commentaria in Abacuc', 25), 7180: ('Commentaria in Sophoniam', 25), 7176: ('Commentaria in Aggaeum', 25),
    7181: ('Commentaria in Zachariam', 25), 7178: ('Commentaria in Malachiam', 25), 7186: ('Commentaria in Epistolam ad Ephesios', 26),
    7187: ('Commentaria in Epistolam ad Galatas', 26), 7189: ('Commentaria in Epistolam ad Titum', 26), 7188: ('Commentaria in Epistolam ad Philemonem', 26),
    7151: ('Commentarius in Ecclesiasten', 23), 7158: ('Dialogus contra Pelagianos', 23), 7157: ('Dialogus contra Luciferianos', 23),
    7149: ('Adversus Jovinianum', 23), 7155: ('De virginitate B. Mariae (adv. Helvidium)', 23),
}
if __name__ == '__main__':
    P.rodar('modernos-jeronimo', 'jeronimo-passagens-sobre-o-levitico', 'São Jerônimo, passagens sobre o Levítico',
            'São Jerônimo (c. 347–420)', 'Jerônimo', OBRAS, por_obra=4,
            nota_extra='Jerônimo não comentou o Levítico (só o texto da Vulgata e o prólogo); os comentários a Ezequiel e a Isaías explicam Lv 13–14, 16, 21–22, 26 em passagens paralelas.')
