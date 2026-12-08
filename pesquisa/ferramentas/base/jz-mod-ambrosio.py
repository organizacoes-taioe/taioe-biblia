"""Santo Ambrósio, passagens sobre Juízes (PL 14–17, Corpus Corporum), por capítulo. Grupo `modernos-ambrosio`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-mod-ambrosio.py

Ambrósio não tem comentário a Juízes. Passagens por nota de Migne «(Judic. N, v)» e por palavra-chave (_juizes_mod_passagens.py), APROXIMADO.
Obras (idno do Corpus Corporum): De officiis 6974 (I, 40-41: o voto de Jefté e a filha), Expositio in Lucam 6965, Expositio psalmi CXVIII 6966,
Epistolae 21400/6979, De virginibus 21380, De institutione virginis 21372, De Tobia 6951, Apologia David 6945, Hexaemeron 6958, De Spiritu Sancto 6967,
De fuga saeculi 6954, De Iacob 6950, De Isaac 6949, De sacramentis 6976, Cantica 6963, De fide 21369, entre outras. Arquivo: ambrosio-passagens-sobre-juizes.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_mod_passagens as P

OBRAS = {
    6965: ('Expositio Evangelii secundum Lucam', 15), 6966: ('Expositio in psalmum David CXVIII', 15), 21400: ('Epistolae (classis I)', 16),
    6979: ('Epistolae (classis II)', 16), 6948: ('De Cain et Abel', 14), 6974: ('De officiis ministrorum', 16), 6951: ('De Tobia', 14),
    6976: ('De sacramentis', 16), 6945: ('Apologia prophetae David', 14), 6967: ('De Spiritu Sancto', 16), 6958: ('Hexaemeron', 14),
    21361: ('De Noe et arca', 14), 21375: ('De paradiso', 14), 6954: ('De fuga saeculi', 14), 6950: ('De Jacob et vita beata', 14),
    6949: ('De Isaac et anima', 14), 6968: ('De excessu fratris sui Satyri', 16), 6969: ('De incarnationis Dominicae sacramento', 16),
    6956: ('Enarrationes in XII psalmos', 14), 6963: ('Commentarius in Cantica canticorum', 15), 21369: ('De fide', 16),
    21380: ('De virginibus', 16), 21372: ('De institutione virginis', 16),
}
if __name__ == '__main__':
    P.rodar('modernos-ambrosio', 'ambrosio-passagens-sobre-juizes', 'Santo Ambrósio, passagens sobre Juízes',
            'Santo Ambrósio de Milão (c. 340–397)', 'Ambrósio', OBRAS, por_obra=4,
            nota_extra='Ambrósio não tem comentário contínuo a Juízes; De officiis I, 40–41 trata do voto de Jefté (Jz 11), e as cartas e De virginibus citam Débora, Jael e a filha de Jefté.')
