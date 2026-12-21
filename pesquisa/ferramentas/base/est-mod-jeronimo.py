"""São Jerônimo, passagens sobre Ester (PL, Corpus Corporum), por capítulo (Est 1–16). Grupo `mod-jeronimo`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/est-mod-jeronimo.py

Por citação de Migne «(Esther. N, v)» / «Esther N» e palavra-chave (APROXIMADO; _ester_mod_passagens.py). Numeração de Migne = Vulgata de Jerônimo (capítulo quase sempre igual ao nosso). Arquivo: jeronimo-passagens-sobre-ester.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_mod_passagens as P

OBRAS = {
    7156: ('De viris illustribus', 23), 7215: ('Libri Samuelis et Malachim (Prologus galeatus)', 28), 7216: ('Libri XII Prophetarum (prólogos)', 28), 7217: ('Praefatio in Pentateuchum', 28), 7218: ('Praefatio in libros Salomonis', 28), 7219: ('Synopsis Bibliothecae divinae', 28), 7254: ('Praefationes aliae', 28),
    7155: ('De virginitate B. Mariae', 23), 7153: ('Contra Vigilantium', 23), 7152: ('Contra Ioannem Hierosolymitanum', 23), 7154: ('De situ et nominibus locorum Hebraicorum', 23),
    7132: ('Epistolae', 22), 7170: ('Commentaria in Isaiam', 24), 21347: ('Commentaria in Ezechielem', 25), 7191: ('Commentaria in Matthaeum', 26),
    7171: ('Commentaria in Jeremiam', 24), 21350: ('Commentaria in Osee', 25), 21345: ('Commentaria in Amos', 25), 21349: ('Commentaria in Michaeam', 25),
    7179: ('Commentaria in Naum', 25), 7174: ('Commentaria in Abacuc', 25), 7180: ('Commentaria in Sophoniam', 25), 7176: ('Commentaria in Aggaeum', 25),
    7181: ('Commentaria in Zachariam', 25), 7178: ('Commentaria in Malachiam', 25), 7186: ('Commentaria in Epistolam ad Ephesios', 26),
    7187: ('Commentaria in Epistolam ad Galatas', 26), 7189: ('Commentaria in Epistolam ad Titum', 26), 7188: ('Commentaria in Epistolam ad Philemonem', 26),
    7151: ('Commentarius in Ecclesiasten', 23), 7158: ('Dialogus contra Pelagianos', 23), 7157: ('Dialogus contra Luciferianos', 23),
    7149: ('Adversus Jovinianum', 23), 7155: ('De virginitate B. Mariae (adv. Helvidium)', 23),
    7160: ('Quaestiones Hebraicae in Genesim', 23), 7150: ('Apologia adversus libros Rufini', 23), 7190: ('Commentaria in Job', 26), 7177: ('Commentaria in Joelem', 25),
    7175: ('Commentaria in Abdiam', 25), 21348: ('Commentaria in Jonam', 25), 21346: ('Commentaria in Danielem', 25), 7173: ('[pseudo-Jerônimo] In Lamentationes', 25), 7256: ('[pseudo-Jerônimo] Commentarii in epistolas Pauli', 30),
    7257: ('[pseudo-Jerônimo] Commentarius in Marcum', 30), 7258: ('[pseudo-Jerônimo] Epistolae', 30), 7259: ('[pseudo-Jerônimo] Expositio Evangeliorum', 30), 7185: ('[pseudo-Jerônimo] De expositione Psalmorum', 26),
    7183: ('[pseudo-Agostinho] Breviarium in Psalmos', 26), }
if __name__ == '__main__':
    P.rodar('mod-jeronimo', 'jeronimo-passagens-sobre-ester', 'São Jerônimo, passagens sobre Ester',
            'São Jerônimo (c. 347–420)', 'Jerônimo', OBRAS, por_obra=12,
            nota_extra="O prólogo à Vulgata de Ester está em jeronimo-praefatio-in-esther (cap. 1, grupo mod-jeronimo-prologo). Aqui as cartas (Ep. 22, 54, 65, 79 e outras), os comentários aos Profetas e os prólogos; as notas dele antes dos acréscimos de Ester ('Vg 10,4' etc.) estão no próprio texto da Vulgata (grupo latinos).")
