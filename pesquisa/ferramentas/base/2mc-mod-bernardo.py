"""São Bernardo de Claraval, passagens que citam II Macabeus (PL 182–184, Corpus Corporum), por capítulo. Grupo `mod-bernardo`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2mc-mod-bernardo.py

As obras de Bernardo no Corpus Corporum têm idno de 11186 a 11330 (cada sermão ou tratado um idno; mais 21366, 21392, 21414). O script varre esse intervalo, guarda só as obras em que aparece
«I Machab. N» ou um nome distintivo de II Macabeus (Mattathias, Antiochus Epiphanes, Machabaeus, Alcimus, Bacchides, Tryphon, Simon…), e corta como em `_2macabeus_mod_passagens.py` (APROXIMADO). Arquivo: bernardo-passagens-sobre-2macabeus.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_comum as C
import _2macabeus_mod_passagens as P

RX = re.compile(r'Machab|Maccab|Eleazar|Razia|Heliodor|septem fratr')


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


def epistola98():
    """Carta 98 inteira (de Machabaeis: por que só os Macabeus têm festa): grava no cap. 1, avisando que é sobre 2 Mc 6–7 (e cita 2 Mc 2,24)."""
    L = P.garantir(21392)
    a = next(i for i, x in enumerate(L) if 'EPISTOLA XCVIII' in x)
    b = next(i for i, x in enumerate(L) if i > a and 'EPISTOLA XCIX' in x)
    corpo = C.cortar(L, a, b)
    C.gravar(7, 'bernardo-epistola-98-de-machabaeis', 'São Bernardo, Epistola 98: por que só os Macabeus têm festa',
             {'Autor': 'São Bernardo de Claraval (1090–1153)', 'Obra': 'Epistola XCVIII (De Machabaeis; destinatário ignorado)', 'Passagem': 'a carta inteira: os Macabeus mártires (2 Mc 6–7, a festa de 1.º de agosto) como santos do AT com festa; cita 1 Mc 2,24 (nota)',
              'Edição': 'PL 182, col. 0229–0234 (Migne; texto do Corpus Corporum)', 'Fonte': C.cc_url(21392),
              'Cobre': 'a carta inteira (corte pelos cabeçalhos XCVIII e XCIX: exato)', 'Oriental': 'não', 'Língua': 'la'}, corpo,
             nota='A carta trata dos sete irmãos e do velho Eleazar (2 Mc 6–7) e de por que a Igreja celebra a festa deles; cita Matatias (1 Mc 2,24) de passagem.')
    return len(corpo)


if __name__ == '__main__':
    print('Epistola 98:', epistola98(), 'caracteres')
    O = obras()
    print(len(O), 'obras de Bernardo com citação ou nome de II Macabeus:', O)
    P.rodar('mod-bernardo', 'bernardo-passagens-sobre-2macabeus', 'São Bernardo de Claraval, passagens sobre II Macabeus',
            'São Bernardo de Claraval (1090–1153)', 'Bernardo', O, por_obra=3,
            cap_pistas={7: 'Bernardo, Epistola 98 (a festa dos Macabeus) está em bernardo-epistola-98-de-machabaeis.md; De laude novae militiae cita 1 Mc, não 2 Mc.'},
            nota_extra='Bernardo não comentou II Macabeus; as passagens são citações dos sermões e das cartas (a carta 98 está à parte, no cap. 7). Conferir.')
