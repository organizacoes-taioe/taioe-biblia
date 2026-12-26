"""Santo Ambrósio, passagens sobre Provérbios (PL 14–16, Corpus Corporum), por capítulo de Provérbios (1–42). Grupo `mod-ambrosio`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/pv-mod-ambrosio.py

Duas famílias, em arquivos separados:
- `ambrosio-de-interpellatione-iob-et-david.md`: a obra inteira dedicada a Provérbios (idno 6955, PL 14, 797–850; livros I–IV), com corte por citação «(Prov. N, v)» de Migne e por frase da Vulgata (até 30 trechos por capítulo);
- `ambrosio-passagens-sobre-proverbios.md`: as outras obras (De officiis, Cartas, Expositio Lucae, De bono mortis, De fuga saeculi, Hexaemeron, Exameron etc.), até 8 trechos por obra.
"""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_sp = importlib.util.spec_from_file_location("M", os.path.join(os.path.dirname(os.path.abspath(__file__)), "pv-mod-comum.py"))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)

D = {6955: ('De interpellatione Job et David', 14)}
OUTRAS = {
    6974: ('De officiis ministrorum', 16), 6945: ('Apologia prophetae David', 14), 6946: ('Apologia altera prophetae David', 14),
    6965: ('Expositio Evangelii secundum Lucam', 15), 6966: ('Expositio in psalmum David CXVIII', 15), 6956: ('Enarrationes in XII psalmos Davidicos', 14),
    21400: ('Epistolae (classis I)', 16), 6979: ('Epistolae (classis II)', 16), 6977: ('De viduis', 16), 6978: ('De virginitate', 16),
    6980: ('Exhortatio virginitatis', 16), 21380: ('De virginibus', 16), 21372: ('De institutione virginis', 16), 21369: ('De fide', 16), 6967: ('De Spiritu Sancto', 16),
    6975: ('De poenitentia', 16), 6958: ('Hexaemeron', 14), 6963: ('Commentarius in Cantica canticorum', 15), 6970: ('De lapsu virginis consecratae', 16),
    6953: ('De bono mortis', 14), 6954: ('De fuga saeculi', 14), 6950: ('De Jacob et vita beata', 14), 6949: ('De Isaac et anima', 14),
    6947: ('De Abraham', 14), 6948: ('De Cain et Abel', 14), 21361: ('De Noe et Arca', 14), 21375: ('De paradiso', 14), 21359: ('De Joseph Patriarcha', 14),
    6952: ('De benedictionibus patriarcharum', 14), 6968: ('De excessu fratris sui Satyri', 16), 6969: ('De incarnationis Dominicae sacramento', 16),
    6971: ('De mysteriis', 16), 6973: ('De obitu Valentiniani', 16), 6972: ('De obitu Theodosii', 16), 6976: ('De sacramentis', 16), 7019: ('Sermones', 17),
    21358: ('De Elia et ieiunio', 14), 21360: ('De Nabuthe Iezraelita', 14),
}
if __name__ == '__main__':
    M.rodar('mod-ambrosio', 'ambrosio-passagens-sobre-proverbios', 'Santo Ambrósio, outras passagens sobre Provérbios',
            'Santo Ambrósio de Milão (c. 340–397)', 'Ambrósio', OUTRAS, por_obra=8)
