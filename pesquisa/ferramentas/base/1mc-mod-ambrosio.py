"""Santo Ambrósio, passagens sobre I Macabeus (PL, Corpus Corporum), por capítulo (1 Mc 1–16). Grupo `mod-ambrosio`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1mc-mod-ambrosio.py

Por citação de Migne «(I Machab. N, v)» e palavra-chave (APROXIMADO; _1macabeus_mod_passagens.py). Numeração de Migne = Vulgata (capítulos iguais aos nossos). Arquivo: ambrosio-passagens-sobre-1macabeus.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1macabeus_mod_passagens as P

OBRAS = {
    6974: ('De officiis ministrorum', 16), 6945: ('Apologia prophetae David', 14), 6946: ('Apologia altera prophetae David', 14), 6955: ('De interpellatione Job et David', 14),
    6965: ('Expositio Evangelii secundum Lucam', 15), 6966: ('Expositio in psalmum David CXVIII', 15), 6956: ('Enarrationes in XII psalmos Davidicos', 14),
    21400: ('Epistolae (classis I)', 16), 6979: ('Epistolae (classis II)', 16), 6977: ('De viduis', 16), 6978: ('De virginitate', 16),
    6980: ('Exhortatio virginitatis', 16), 21380: ('De virginibus', 16), 21372: ('De institutione virginis', 16), 21369: ('De fide', 16), 6967: ('De Spiritu Sancto', 16),
    6975: ('De poenitentia', 16), 6958: ('Hexaemeron', 14), 6963: ('Commentarius in Cantica canticorum', 15), 6970: ('De lapsu virginis consecratae', 16),
    6953: ('De bono mortis', 14), 6954: ('De fuga saeculi', 14), 6950: ('De Jacob et vita beata', 14), 6949: ('De Isaac et anima', 14),
    6947: ('De Abraham', 14), 6948: ('De Cain et Abel', 14), 21361: ('De Noe et Arca', 14), 21375: ('De paradiso', 14), 21359: ('De Joseph Patriarcha', 14),
    6952: ('De benedictionibus patriarcharum', 14), 6968: ('De excessu fratris sui Satyri', 16), 6969: ('De incarnationis Dominicae sacramento', 16),
    6971: ('De mysteriis', 16), 6973: ('De obitu Valentiniani', 16), 6972: ('De obitu Theodosii', 16), 6976: ('De sacramentis', 16), 7019: ('Sermones', 17), 21358: ('De Elia et ieiunio', 14), 21360: ('De Nabuthe Iezraelita', 14), 6962: ('Anacephalaeosis Historiae de excidio Hierosolymitanae urbis', 15), 6964: ('De excidio urbis Hierosolymitanae', 15), 6982: ('Hymni', 16),
}
if __name__ == '__main__':
    P.rodar('mod-ambrosio', 'ambrosio-passagens-sobre-1macabeus', 'Santo Ambrósio, passagens sobre I Macabeus',
            'Santo Ambrósio de Milão (c. 340–397)', 'Ambrósio', OBRAS, por_obra=8,
            nota_extra='Esperados: De officiis ministrorum I, 40-41 (Judas Macabeu) e III (Eleazar e o elefante de 1 Mc 6; Judas e Jônatas), De excidio urbis Hierosolymitanae (Josefo em latim, passa por Antíoco e os Macabeus). O De Iacob II e os trechos sobre os sete irmãos são de 2 Mc (descartados).')
