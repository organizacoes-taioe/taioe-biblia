"""São Bernardo de Claraval, passagens que citam II Crônicas (PL 182–184, Corpus Corporum), por capítulo. Grupo `mod-bernardo`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2cr-mod-bernardo.py

As obras de Bernardo no Corpus Corporum têm idno de 11186 a 11330 (cada sermão ou tratado um idno; o cache de II Reis já as tem). O script varre esse intervalo, guarda só as obras em que aparece «II Par.»/«II Paral.», «Paralipomenon» ou um nome distintivo
de 2 Cr (Manassés acorrentado, «si humiliatus fuerit populus meus», Senaqueribe, Ozias e o incenso, o apedrejamento de Zacarias, Ciro), e corta como em `_2cronicas_mod_passagens.py` (APROXIMADO). Arquivo: bernardo-passagens-sobre-2cronicas.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2cronicas_comum as C
import _2cronicas_mod_passagens as P

RX = re.compile(r'(?<![\w.])(?:II|2|Secund\w*)\.?\s*(?:Paral\w*|Par)\b|\bParalipomen\w+|\bManasses\b.{0,80}(?:catenis|paenitentiam|poenitentiam)|si humiliatus fuerit populus meus|caelum et caeli caelorum te non capiunt|\bSennacherib\b|Ozias .{0,80}(?:incens|thymiam|lepr)|Zacharias .{0,60}lapidaver|inter templum et altare|mare fusile|Cyri regis Persarum')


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
    print(len(O), 'obras de Bernardo com citação ou nome de II Crônicas:', O)
    P.rodar('mod-bernardo', 'bernardo-passagens-sobre-2cronicas', 'São Bernardo de Claraval, passagens sobre II Crônicas',
            'São Bernardo de Claraval (1090–1153)', 'Bernardo', O, por_obra=3,
            nota_extra='Bernardo não comentou II Crônicas; as passagens são citações dos sermões (Cântico dos Cânticos; sermões do ano litúrgico; cartas): a dedicação do Templo (2 Cr 5–7), a oração de Salomão, Ezequias, Josias.')
