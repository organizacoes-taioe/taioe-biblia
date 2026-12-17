"""São Bernardo de Claraval, passagens que citam I Crônicas (PL 182–184, Corpus Corporum), por capítulo. Grupo `mod-bernardo`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1cr-mod-bernardo.py

As obras de Bernardo no Corpus Corporum têm idno de 11186 a 11330 (cada sermão ou tratado um idno; o cache de II Reis já as tem). O script varre esse intervalo, guarda só as obras em que aparece «I Par.»/«I Paral.», «Paralipomenon» ou um nome distintivo
de 1 Cr (Jabes, Ornã, Obed-Edom, Chonenias, «tua est, Domine, magnificentia»), e corta como em `_1cronicas_mod_passagens.py` (APROXIMADO). Arquivo: bernardo-passagens-sobre-1cronicas.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1cronicas_comum as C
import _1cronicas_mod_passagens as P

RX = re.compile(r'(?<![\w.])(?:I|1)\.?\s*(?:Paral\w*|Par)\b|\bParalipomen\w+|\bJabes\b|\bIabes\b|\bOrnan\b|tua est,? (?:Domine,? )?magnificentia|\bObededom\b|\bChonenias\b|quasi umbra dies nostri|intellegere tempora')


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
    print(len(O), 'obras de Bernardo com citação ou nome de I Crônicas:', O)
    P.rodar('mod-bernardo', 'bernardo-passagens-sobre-1cronicas', 'São Bernardo de Claraval, passagens sobre I Crônicas',
            'São Bernardo de Claraval (1090–1153)', 'Bernardo', O, por_obra=3,
            nota_extra='Bernardo não comentou I Crônicas; as passagens são citações dos sermões (Cântico dos Cânticos; sermões do ano litúrgico; cartas): Davi e a arca, a oração de Davi (29), Salomão e o Templo, Jabes.')
