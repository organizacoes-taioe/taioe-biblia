"""Santo Ambrósio, passagens sobre Rute (PL 14–17, Corpus Corporum), por capítulo. Grupo `modernos-ambrosio`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-mod-ambrosio.py

Ambrósio não tem comentário a Rute. Passagens por nota de Migne «(Ruth N, v)» e por palavra-chave (_rute_mod_passagens.py), APROXIMADO.
Obras (idno do Corpus Corporum): De officiis 6974 , Expositio in Lucam 6965, Expositio psalmi CXVIII 6966,
Epistolae 21400/6979, De virginibus 21380, De institutione virginis 21372, De Tobia 6951, Apologia David 6945, Hexaemeron 6958, De Spiritu Sancto 6967,
De fuga saeculi 6954, De Iacob 6950, De Isaac 6949, De sacramentis 6976, Cantica 6963, De fide 21369, entre outras. Arquivo: ambrosio-passagens-sobre-rute.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_mod_passagens as P

OBRAS = {
    6977: ('De viduis', 16), 6978: ('De virginitate', 16), 6980: ('Exhortatio virginitatis', 16), 6970: ('De lapsu virginis consecratae', 16), 6975: ('De poenitentia', 16), 6947: ('De Abraham', 14),
    6952: ('De benedictionibus patriarcharum', 14), 6953: ('De bono mortis', 14), 6955: ('De interpellatione Job et David', 14), 6946: ('Apologia altera prophetae David', 14), 6971: ('De mysteriis', 16), 6973: ('De obitu Valentiniani', 16),
    6965: ('Expositio Evangelii secundum Lucam', 15), 6966: ('Expositio in psalmum David CXVIII', 15), 21400: ('Epistolae (classis I)', 16),
    6979: ('Epistolae (classis II)', 16), 6948: ('De Cain et Abel', 14), 6974: ('De officiis ministrorum', 16), 6951: ('De Tobia', 14),
    6976: ('De sacramentis', 16), 6945: ('Apologia prophetae David', 14), 6967: ('De Spiritu Sancto', 16), 6958: ('Hexaemeron', 14),
    21361: ('De Noe et arca', 14), 21375: ('De paradiso', 14), 6954: ('De fuga saeculi', 14), 6950: ('De Jacob et vita beata', 14),
    6949: ('De Isaac et anima', 14), 6968: ('De excessu fratris sui Satyri', 16), 6969: ('De incarnationis Dominicae sacramento', 16),
    6956: ('Enarrationes in XII psalmos', 14), 6963: ('Commentarius in Cantica canticorum', 15), 21369: ('De fide', 16),
    21380: ('De virginibus', 16), 21372: ('De institutione virginis', 16),
}
if __name__ == '__main__':
    P.rodar('modernos-ambrosio', 'ambrosio-passagens-sobre-rute', 'Santo Ambrósio, passagens sobre Rute',
            'Santo Ambrósio de Milão (c. 340–397)', 'Ambrósio', OBRAS, por_obra=4,
            nota_extra='Ambrósio não tem comentário contínuo a Rute; Expositio in Lucam III (genealogia), De viduis e as cartas citam Rute e Booz.')
