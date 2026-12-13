"""São Gregório Magno, passagens sobre I Reis (PL 75–79, Corpus Corporum), por capítulo. Grupo `mod-gregorio`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1rs-mod-gregorio.py

Gregório não comentou I Reis em obra contínua. Aqui as citações de I Reis (Migne «(III Reg. N, v)» e palavra-chave; APROXIMADO) nas outras obras: Moralia in Job
(8054 = PL 76, col. 9–782; 21427 = PL 75, col. 509–1162), Homiliae in Evangelia 8053, Homiliae in Ezechielem 21412, Regula pastoralis 21435 (Elias, Salomão, Acab: o pastor), Dialogi 8063, Epistolae 8064,
Expositio in psalmos poenitentiales 8104, Expositio super Cantica 8105. Até 8 trechos por capítulo e obra. Arquivo: gregorio-passagens-sobre-1reis.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_mod_passagens as P

OBRAS = {
    8054: ('Moralia in Job (parte 2, PL 76)', 76), 21427: ('Moralia in Job (parte 1, PL 75)', 75), 8053: ('Homiliae in Evangelia', 76), 21412: ('Homiliae in Ezechielem', 76),
    21435: ('Regula pastoralis', 77), 8063: ('Dialogi', 77), 8064: ('Epistolae', 77), 8104: ('Expositio in psalmos poenitentiales', 79), 8105: ('Expositio super Cantica canticorum', 79),
}
if __name__ == '__main__':
    P.rodar('mod-gregorio', 'gregorio-passagens-sobre-1reis', 'São Gregório Magno, passagens sobre I Reis (outras obras)',
            'São Gregório Magno (c. 540–604)', 'Gregório', OBRAS, por_obra=8,
            nota_extra='Os Moralia citam III Reg. muitas vezes (Elias e a brisa suave, Salomão e a rainha de Sabá, o lapso de Salomão, Acab e Nabot, Micaías e o espírito mentiroso, o profeta de Judá e o leão); a Regula pastoralis usa Elias, Acab e Salomão como exemplos para o pastor; os Dialogi citam Elias e a viúva de Sarepta.')
