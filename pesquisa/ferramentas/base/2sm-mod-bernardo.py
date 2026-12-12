"""São Bernardo de Claraval, passagens que citam II Samuel (PL 182–184, Corpus Corporum), por capítulo. Grupo `mod-bernardo`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-mod-bernardo.py

As obras de Bernardo no Corpus Corporum têm idno de 11186 a 11330 (cada sermão ou tratado um idno; títulos no cabeçalho do arquivo). O script varre esse intervalo
(copiando do cache de Rute, quando existe, ou baixando para cache/2samuel/cc_<idno>.txt, um por vez, pausa de 1 s), guarda só as obras em que aparece «(II Reg», Absalon, Semei, Urias, Bethsabee, Oza, Areuna, Mephiboseth ou Achitophel, e corta
como em `_2samuel_mod_passagens.py` (APROXIMADO). O volume exato da PL (182, 183 ou 184) não está no arquivo: o rótulo diz «PL 182–184» e traz a coluna. Arquivo: bernardo-passagens-sobre-2samuel.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_comum as C
import _2samuel_mod_passagens as P

RX = re.compile(r'\(II Reg|\bAbsalon\b|\bSemei\b|\bUri(?:as|ae)\b|\bBethsabee\b|\bOza\b|\bAreuna\b|\bMiphiboseth\b|\bAchitophel\b|\bChusai\b')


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
    print(len(O), 'obras de Bernardo com citação ou nome de II Samuel:', O)
    P.rodar('mod-bernardo', 'bernardo-passagens-sobre-2samuel', 'São Bernardo de Claraval, passagens sobre II Samuel',
            'São Bernardo de Claraval (1090–1153)', 'Bernardo', O, por_obra=3,
            nota_extra='Bernardo não comentou II Samuel; as passagens são citações dos sermões (Cântico dos Cânticos, sermões do ano litúrgico, cartas).')
