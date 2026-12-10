"""São Bernardo de Claraval, passagens que citam Rute (PL 182–184, Corpus Corporum), por capítulo. Grupo `modernos-bernardo`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-mod-bernardo.py

As obras de Bernardo no Corpus Corporum têm idno de 11186 a 11330 (cada sermão ou tratado um idno; títulos no cabeçalho do arquivo). O script varre esse intervalo
(baixando para cache/rute/cc_<idno>.txt, um por vez, pausa de 1 s), guarda só as obras em que aparece Ruth, Booz, Noemi, Orpha ou nota de Migne «(Ruth N)», e corta
como em `_rute_mod_passagens.py` (APROXIMADO). O volume exato da PL (182, 183 ou 184) não está no arquivo: o rótulo diz «PL 182–184» e traz a coluna. Arquivo: bernardo-passagens-sobre-rute.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C
import _rute_mod_passagens as P

RX = re.compile(r'\bRuth\b|\bBooz\b|\bNoemi\b|\bOrpha\b|\(Ruth')


def obras():
    out = {}
    for i in range(11186, 11331):
        try:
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
    print(len(O), 'obras de Bernardo com Rute/Booz/Noemi:', O)
    P.rodar('modernos-bernardo', 'bernardo-passagens-sobre-rute', 'São Bernardo de Claraval, passagens sobre Rute',
            'São Bernardo de Claraval (1090–1153)', 'Bernardo', O, por_obra=3,
            nota_extra='Bernardo não comentou Rute; as passagens são citações dos sermões (Cântico dos Cânticos, sermões do ano litúrgico, cartas).')
