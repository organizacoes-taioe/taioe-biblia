"""Santo Ambrósio, passagens sobre Neemias (PL, Corpus Corporum), por capítulo (Ne 1–13). Grupo `mod-ambrosio`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ne-mod-ambrosio.py

Por citação de Migne «(I Esdr. N, v)» / «Esdr. N» e palavra-chave (APROXIMADO; _neemias_mod_passagens.py). «III Esdr.» (apócrifo) só como pista; «I Esdr.» (Esdras) fora. Numeração Vulgata convertida para NV/hebraico. Arquivo: ambrosio-passagens-sobre-neemias.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_mod_passagens as P

OBRAS = {
    6974: ('De officiis ministrorum', 16), 6945: ('Apologia prophetae David', 14), 6946: ('Apologia altera prophetae David', 14), 6955: ('De interpellatione Job et David', 14),
    6965: ('Expositio Evangelii secundum Lucam', 15), 6966: ('Expositio in psalmum David CXVIII', 15), 6956: ('Enarrationes in XII psalmos Davidicos', 14),
    21400: ('Epistolae (classis I)', 16), 6979: ('Epistolae (classis II)', 16), 6977: ('De viduis', 16), 6978: ('De virginitate', 16),
    6980: ('Exhortatio virginitatis', 16), 21380: ('De virginibus', 16), 21372: ('De institutione virginis', 16), 21369: ('De fide', 16), 6967: ('De Spiritu Sancto', 16),
    6975: ('De poenitentia', 16), 6958: ('Hexaemeron', 14), 6963: ('Commentarius in Cantica canticorum', 15), 6970: ('De lapsu virginis consecratae', 16),
    6953: ('De bono mortis', 14), 6954: ('De fuga saeculi', 14), 6951: ('De Tobia', 14), 6950: ('De Jacob et vita beata', 14), 6949: ('De Isaac et anima', 14),
    6947: ('De Abraham', 14), 6948: ('De Cain et Abel', 14), 21361: ('De Noe et Arca', 14), 21375: ('De paradiso', 14), 21359: ('De Joseph Patriarcha', 14),
    6952: ('De benedictionibus patriarcharum', 14), 6968: ('De excessu fratris sui Satyri', 16), 6969: ('De incarnationis Dominicae sacramento', 16),
    6971: ('De mysteriis', 16), 6973: ('De obitu Valentiniani', 16), 6972: ('De obitu Theodosii', 16), 6976: ('De sacramentis', 16), 7019: ('Sermones', 17),
}
if __name__ == '__main__':
    P.rodar('mod-ambrosio', 'ambrosio-passagens-sobre-neemias', 'Santo Ambrósio, passagens sobre Neemias',
            'Santo Ambrósio de Milão (c. 340–397)', 'Ambrósio', OBRAS, por_obra=6,
            nota_extra='Ambrósio não tem comentário a Neemias; De officiis ministrorum (Neemias copeiro e a oração, os muros), as Enarrationes e as cartas podem citá-lo (a Lei lida ao povo, os muros, a usura de Ne 5).')
