"""Santo Ambrósio, passagens sobre o Levítico (PL 14–17, Corpus Corporum), por capítulo. Grupo `modernos-ambrosio`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-mod-ambrosio.py

Ambrósio não tem comentário ao Levítico. Passagens por nota de Migne «(Levit. N, v)» e por palavra-chave (_levitico_mod_passagens.py), APROXIMADO.
Obras (idno do Corpus Corporum): Expositio Evangelii secundum Lucam 6965 (Lv 12 na Apresentação, Lc 2,22-24; Lv 13–14 e os dez leprosos, Lc 17), Expositio in
psalmum CXVIII 6966, Epistolae 21400/6979, De Cain et Abel 6948, De officiis 6974, De Tobia 6951, De sacramentis 6976, Apologia David 6945, De Spiritu Sancto 6967,
Hexaemeron 6958, De Noe 21361, De paradiso 21375, De fuga saeculi 6954, De Iacob 6950, De Isaac 6949, De excessu Satyri 6968, De incarnationis sacramento 6969,
Enarrationes XII psalmos 6956, Cantica 6963, De fide 21369. Arquivo: ambrosio-passagens-sobre-o-levitico.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_mod_passagens as P

OBRAS = {
    6965: ('Expositio Evangelii secundum Lucam', 15), 6966: ('Expositio in psalmum David CXVIII', 15), 21400: ('Epistolae (classis I)', 16),
    6979: ('Epistolae (classis II)', 16), 6948: ('De Cain et Abel', 14), 6974: ('De officiis ministrorum', 16), 6951: ('De Tobia', 14),
    6976: ('De sacramentis', 16), 6945: ('Apologia prophetae David', 14), 6967: ('De Spiritu Sancto', 16), 6958: ('Hexaemeron', 14),
    21361: ('De Noe et arca', 14), 21375: ('De paradiso', 14), 6954: ('De fuga saeculi', 14), 6950: ('De Jacob et vita beata', 14),
    6949: ('De Isaac et anima', 14), 6968: ('De excessu fratris sui Satyri', 16), 6969: ('De incarnationis Dominicae sacramento', 16),
    6956: ('Enarrationes in XII psalmos', 14), 6963: ('Commentarius in Cantica canticorum', 15), 21369: ('De fide', 16),
}
if __name__ == '__main__':
    P.rodar('modernos-ambrosio', 'ambrosio-passagens-sobre-o-levitico', 'Santo Ambrósio, passagens sobre o Levítico',
            'Santo Ambrósio de Milão (c. 340–397)', 'Ambrósio', OBRAS, por_obra=4,
            nota_extra='Ambrósio não tem comentário contínuo ao Levítico; a Expositio in Lucam (Lc 2,22-24, Lc 5,12-14, Lc 17,12-14) lê Lv 12–14 e a Expositio do Sl 118 cita a Lei.')
