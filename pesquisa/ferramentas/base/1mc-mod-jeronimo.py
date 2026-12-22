"""São Jerônimo, passagens sobre I Macabeus (PL, Corpus Corporum), por capítulo (1 Mc 1–16). Grupo `mod-jeronimo`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1mc-mod-jeronimo.py

Por citação de Migne «(I Machab. N, v)» e palavra-chave (APROXIMADO; _1macabeus_mod_passagens.py). Numeração de Migne = Vulgata (capítulos iguais aos nossos). Arquivo: jeronimo-passagens-sobre-1macabeus.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1macabeus_mod_passagens as P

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
OBRAS.update({14951: ('Epistulae 1-70 [CSEL 54]', 'CSEL 54'), 7260: ('[pseudo-Jerônimo] Liber commentarius', 30), 7261: ('[pseudo-Jerônimo] Martyrologium', 30)})

if __name__ == '__main__':
    P.rodar('mod-jeronimo', 'jeronimo-passagens-sobre-1macabeus', 'São Jerônimo, passagens sobre I Macabeus',
            'São Jerônimo (c. 347–420)', 'Jerônimo', OBRAS, por_obra=12,
            cap_pistas={1: 'Jerônimo: NÃO há prólogo próprio a I Macabeus (a Vulgata do livro não é dele; é a Vetus Latina revista). O que ele diz do livro está no Prologus galeatus (diz ter achado o 1.º livro dos Macabeus em hebraico e o 2.º em grego; aqui, cap. 1, se o corte o pegou) e na Praefatio in libros Salomonis (os livros dos Macabeus a Igreja lê mas não recebe entre os canônicos).'},
            nota_extra='Não há prólogo próprio de Jerônimo a I Macabeus (a Vulgata não é dele); o Prologus galeatus (cc 7215) diz ter visto o I Macabeus em hebraico e os grupos de Samuel/Reis só o citam. Esperados: Commentaria in Danielem 8 e 11 (Antíoco Epífanes; cita os Macabeus muitas vezes), Zacarias, Isaías, Epistolae, Praefatio in libros Salomonis.')
