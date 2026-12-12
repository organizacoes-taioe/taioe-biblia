"""Santo Ambrósio, passagens sobre II Samuel (PL 14–17, Corpus Corporum), por capítulo. Grupo `mod-ambrosio`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-mod-ambrosio.py

Ambrósio não tem comentário contínuo a II Samuel. Passagens por citação de Migne «(II Reg. N, v)» e por palavra-chave (_2samuel_mod_passagens.py), APROXIMADO.
Obras (idno): De officiis ministrorum 6974 (Davi e Urias, Davi e Absalão, Semei, Oza; 2 Sm 6, 11–12, 16, 24), Apologia prophetae David 6945 e altera 6946 (Davi, Urias e Natã: 2 Sm 11–12), De interpellatione Job et David 6955,
Expositio Evangelii secundum Lucam 6965 (Mt 12,3 pães da proposição, Mt 1,6 e o recenseamento), Expositio in psalmum CXVIII 6966, Enarrationes in XII psalmos 6956, De Nabuthe 21360,
Epistolae 21400/6979, De viduis 6977, De virginibus 21380, De fide 21369, De Spiritu Sancto 6967, De paenitentia 6975, Hexaemeron 6958, etc. Arquivo: ambrosio-passagens-sobre-2samuel.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_mod_passagens as P

OBRAS = {
    6974: ('De officiis ministrorum', 16), 6945: ('Apologia prophetae David', 14), 6946: ('Apologia altera prophetae David', 14), 6955: ('De interpellatione Job et David', 14),
    6965: ('Expositio Evangelii secundum Lucam', 15), 6966: ('Expositio in psalmum David CXVIII', 15), 6956: ('Enarrationes in XII psalmos Davidicos', 14),
    21360: ('De Nabuthe Jezraelita', 14), 21400: ('Epistolae (classis I)', 16), 6979: ('Epistolae (classis II)', 16), 6977: ('De viduis', 16), 6978: ('De virginitate', 16),
    6980: ('Exhortatio virginitatis', 16), 21380: ('De virginibus', 16), 21372: ('De institutione virginis', 16), 21369: ('De fide', 16), 6967: ('De Spiritu Sancto', 16),
    6975: ('De poenitentia', 16), 6958: ('Hexaemeron', 14), 6963: ('Commentarius in Cantica canticorum', 15), 6970: ('De lapsu virginis consecratae', 16),
    6953: ('De bono mortis', 14), 6954: ('De fuga saeculi', 14), 6951: ('De Tobia', 14), 6950: ('De Jacob et vita beata', 14), 6949: ('De Isaac et anima', 14),
    6947: ('De Abraham', 14), 6948: ('De Cain et Abel', 14), 21361: ('De Noe et Arca', 14), 21375: ('De paradiso', 14), 21359: ('De Joseph Patriarcha', 14),
    21358: ('De Elia et jejunio', 14), 6952: ('De benedictionibus patriarcharum', 14), 6968: ('De excessu fratris sui Satyri', 16), 6969: ('De incarnationis Dominicae sacramento', 16),
    6971: ('De mysteriis', 16), 6973: ('De obitu Valentiniani', 16), 6972: ('De obitu Theodosii', 16), 6976: ('De sacramentis', 16), 7019: ('Sermones', 17),
}
if __name__ == '__main__':
    P.rodar('mod-ambrosio', 'ambrosio-passagens-sobre-2samuel', 'Santo Ambrósio, passagens sobre II Samuel',
            'Santo Ambrósio de Milão (c. 340–397)', 'Ambrósio', OBRAS, por_obra=6,
            nota_extra='Ambrósio não tem comentário contínuo a II Samuel; as duas Apologias de Davi (2 Sm 11–12: Davi, Urias, Natã; a penitência), o De officiis (Oza, Semei, Davi e o povo) e o De paenitentia citam muitos trechos. Davi e Urias é o assunto central da Apologia prophetae David.')
