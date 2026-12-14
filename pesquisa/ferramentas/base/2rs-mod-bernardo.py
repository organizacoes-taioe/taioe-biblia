"""São Bernardo de Claraval, passagens que citam II Reis (PL 182–184, Corpus Corporum), por capítulo. Grupo `mod-bernardo`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2rs-mod-bernardo.py

As obras de Bernardo no Corpus Corporum têm idno de 11186 a 11330 (cada sermão ou tratado um idno). O script varre esse intervalo (copiando do cache de I Reis ou de Rute, quando existe, ou baixando para cache/2reis/cc_<idno>.txt, um por vez, pausa de 1 s),
guarda só as obras em que aparece «(IV Reg», Elias, Eliseu, Naamã, Giezi, Jeú, Jezabel, Ezequias, Josias etc., e corta como em `_2reis_mod_passagens.py` (APROXIMADO).
O rótulo diz «PL 182–184» e traz a coluna. Arquivo: bernardo-passagens-sobre-2reis.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_comum as C
import _2reis_mod_passagens as P

RX = re.compile(r'\(IV Reg|\bElias\b|\bHelias\b|\bElisaeus\b|\bEliseus\b|\bNaaman\b|\bGiezi\w*|\bIehu\b|\bIezabel\b|\bJezabel\b|\bEzechias\b|\bIosias\b|\bManasses\b|\bSennacherib\b|\bAthalia\b|\bAchaz\b|\bSunamit\w*|currus igneus|curru igneo|duplex spiritus|duplicem spiritum')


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
    print(len(O), 'obras de Bernardo com citação ou nome de II Reis:', O)
    P.rodar('mod-bernardo', 'bernardo-passagens-sobre-2reis', 'São Bernardo de Claraval, passagens sobre II Reis',
            'São Bernardo de Claraval (1090–1153)', 'Bernardo', O, por_obra=3,
            nota_extra='Bernardo não comentou II Reis; as passagens são citações dos sermões (Cântico dos Cânticos; sermões do ano litúrgico; cartas): Elias e o carro de fogo, o duplo espírito, Naamã, Giezi e a simonia, Ezequias.')
