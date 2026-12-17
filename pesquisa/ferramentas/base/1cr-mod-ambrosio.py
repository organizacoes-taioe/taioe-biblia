"""Santo Ambrósio, passagens sobre I Crônicas (PL, Corpus Corporum), por capítulo. Grupo `mod-ambrosio`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1cr-mod-ambrosio.py

Por citação de Migne «(I Par. N, v)» / «I Paral. N» e palavra-chave (APROXIMADO; _1cronicas_mod_passagens.py), nas mesmas obras do script de II Reis. Numeração da Nova Vulgata (Vg 6,1-15 = hebr. 5,27-41). Arquivo: ambrosio-passagens-sobre-1cronicas.md.
1 Cr 10–21 é em boa parte paralelo de 1 Sm 31 e 2 Sm 5–24: só entra o que cita I Par. ou o texto próprio de Crônicas.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1cronicas_mod_passagens as P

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
    P.rodar('mod-ambrosio', 'ambrosio-passagens-sobre-1cronicas', 'Santo Ambrósio, passagens sobre I Crônicas',
            'Santo Ambrósio de Milão (c. 340–397)', 'Ambrósio', OBRAS, por_obra=6,
            nota_extra='Ambrósio não tem comentário contínuo a I Crônicas; De officiis ministrorum (Davi e o recenseamento), as Enarrationes e a Apologia de Davi, as cartas e Lucas (a genealogia de Lc 3) citam I Par.')
