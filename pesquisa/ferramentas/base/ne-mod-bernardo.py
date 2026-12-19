"""São Bernardo de Claraval, passagens que citam Neemias (PL 182–184, Corpus Corporum), por capítulo. Grupo `mod-bernardo`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ne-mod-bernardo.py

As obras de Bernardo no Corpus Corporum têm idno de 11186 a 11330 (cada sermão ou tratado um idno). O script varre esse intervalo, guarda só as obras em que aparece «II Esdr.»/«Neh.» + capítulo ou um nome/frase distintivo
de Neemias (Neemias, Sanaballat, a espada e a obra, os muros), e corta como em `_neemias_mod_passagens.py` (APROXIMADO). Arquivo: bernardo-passagens-sobre-neemias.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_comum as C
import _neemias_mod_passagens as P

RX = re.compile(r'(?<![\w.])(?:II|2)\.?\s*Esdr\w*|(?<![\w.])Neh\w*\.?\s*,?\s*(?:cap\.\s*)?(?:[IVX]+|\d+)\b|\bNehemi\w+|\bNeemi\w+|\bSanaballat\b|\bAtharsatha\b|portam Aquarum|gaudium Domini est fortitudo|una manu .{0,40}opus .{0,40}altera .{0,40}gladium|memento mei,? Deus')


def obras():
    out = {}
    for i in list(range(11186, 11331)) + [21366, 21392, 21414]:
        try:
            P.garantir(i)
            t = C.cc_texto(i)
        except Exception as e:  # noqa
            print('  falhou', i, e)
            continue
        cab = [x for x in t.split('\n')[:12] if x.strip()]
        if len(cab) < 4 or 'Bernardus' not in cab[2]:
            continue
        if RX.search(t):
            out[i] = (cab[3].strip(), '182–184')
    return out


if __name__ == '__main__':
    O = obras()
    print(len(O), 'obras de Bernardo com citação ou nome de Neemias:', O)
    P.rodar('mod-bernardo', 'bernardo-passagens-sobre-neemias', 'São Bernardo de Claraval, passagens sobre Neemias',
            'São Bernardo de Claraval (1090–1153)', 'Bernardo', O, por_obra=3,
            nota_extra='Bernardo não comentou Neemias; as passagens são citações dos sermões e das cartas (os muros de Jerusalém reconstruídos, a obra e a espada, a Lei lida por Esdras).')
