"""São Gregório Magno, passagens sobre I Samuel (PL 75–79, Corpus Corporum), por capítulo. Grupo `mod-gregorio`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-mod-gregorio.py

O comentário contínuo «In primum Regum» (idno 21352) é do grupo dos latinos. Aqui as citações de I Samuel (Migne «(I Reg. N, v)» e palavra-chave; APROXIMADO) nas outras obras: Moralia in Job
(8054 = PL 76, col. 9–782; 21427 = PL 75, col. 509–1162), Homiliae in Evangelia 8053, Homiliae in Ezechielem 21412, Regula pastoralis 21435 (Heli, Saul, Davi e Nabal: o pastor), Dialogi 8063, Epistolae 8064,
Expositio in psalmos poenitentiales 8104, Expositio super Cantica 8105. Até 8 trechos por capítulo e obra. Arquivo: gregorio-passagens-sobre-1samuel.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_mod_passagens as P

OBRAS = {
    8054: ('Moralia in Job (parte 2, PL 76)', 76), 21427: ('Moralia in Job (parte 1, PL 75)', 75), 8053: ('Homiliae in Evangelia', 76), 21412: ('Homiliae in Ezechielem', 76),
    21435: ('Regula pastoralis', 77), 8063: ('Dialogi', 77), 8064: ('Epistolae', 77), 8104: ('Expositio in psalmos poenitentiales', 79), 8105: ('Expositio super Cantica canticorum', 79),
}
if __name__ == '__main__':
    P.rodar('mod-gregorio', 'gregorio-passagens-sobre-1samuel', 'São Gregório Magno, passagens sobre I Samuel (outras obras)',
            'São Gregório Magno (c. 540–604)', 'Gregório', OBRAS, por_obra=8,
            nota_extra='Os Moralia citam I Samuel centenas de vezes (Heli e seus filhos, Saul e Davi, o espírito mau, a pitonisa); a Regula pastoralis usa Heli, Saul, Davi e Nabal como exemplos para o pastor. O comentário contínuo In primum Regum é do grupo dos latinos.')
