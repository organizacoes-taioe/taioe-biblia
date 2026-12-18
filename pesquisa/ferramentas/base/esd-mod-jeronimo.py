"""São Jerônimo, passagens sobre Esdras (PL, Corpus Corporum), por capítulo (Esd 1–10). Grupo `mod-jeronimo`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/esd-mod-jeronimo.py

Por citação de Migne «(I Esdr. N, v)» / «Esdr. N» e palavra-chave (APROXIMADO; _esdras_mod_passagens.py). «III Esdr.» (apócrifo) só como pista; «II Esdr.» (Neemias) fora. Numeração Vulgata = Nova Vulgata = hebraico. Arquivo: jeronimo-passagens-sobre-esdras.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_mod_passagens as P

OBRAS = {
    7156: ('De viris illustribus', 23),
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
    P.rodar('mod-jeronimo', 'jeronimo-passagens-sobre-esdras', 'São Jerônimo, passagens sobre Esdras',
            'São Jerônimo (c. 347–420)', 'Jerônimo', OBRAS, por_obra=4,
            nota_extra='Jerônimo traduziu Esdras-Neemias e escreveu o prólogo («Utrum difficilius sit…»; Prologus in Esdram; NÃO varrido aqui: está nos prefácios da Vulgata, PL 28; conferir). Os comentários a Ageu, Zacarias, Isaías (Ciro, Is 44–45), Jeremias, Daniel e Ezequiel, as Epistolae (a Paulino, Ep. 53; ao Rústico; Ep. 22) e De situ et nominibus citam o livro. Ruído provável nos nomes comuns a Ageu, Zacarias e Is 44–45 (Ciro, Zorobabel, Josué).')
