"""São Gregório Magno, passagens sobre II Crônicas (PL, Corpus Corporum), por capítulo. Grupo `mod-gregorio`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2cr-mod-gregorio.py

Por citação de Migne «(II Par. N, v)» / «II Paral. N» e palavra-chave (APROXIMADO; _2cronicas_mod_passagens.py), nas mesmas obras do script de II Reis. Numeração da Nova Vulgata (Vg 2,1 = hebr. 1,18; Vg 14,1 = hebr. 13,23). Arquivo: gregorio-passagens-sobre-2cronicas.md.
2 Cr 1–9 e 10–36 são em boa parte paralelo de 1 Rs 3–11 e 1 Rs 12–2 Rs 25: só entra o que cita II Par. ou o texto próprio de Crônicas.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2cronicas_mod_passagens as P

OBRAS = {
    8054: ('Moralia in Job (parte 2, PL 76)', 76), 21427: ('Moralia in Job (parte 1, PL 75)', 75), 8053: ('Homiliae in Evangelia', 76), 21412: ('Homiliae in Ezechielem', 76),
    21435: ('Regula pastoralis', 77), 8063: ('Dialogi', 77), 8064: ('Epistolae', 77), 8104: ('Expositio in psalmos poenitentiales', 79), 8105: ('Expositio super Cantica canticorum', 79),
}
if __name__ == '__main__':
    P.rodar('mod-gregorio', 'gregorio-passagens-sobre-2cronicas', 'São Gregório Magno, passagens sobre II Crônicas (outras obras)',
            'São Gregório Magno (c. 540–604)', 'Gregório', OBRAS, por_obra=8,
            nota_extra='Gregório não comentou II Crônicas. Aqui as citações «II Par.» e as palavras-chave nas outras obras: Moralia in Job, Homiliae in Ezechielem (o Templo de Salomão), Regula pastoralis (Ozias e o incenso, 2 Cr 26: o sacerdócio usurpado) e Epistolae.')
