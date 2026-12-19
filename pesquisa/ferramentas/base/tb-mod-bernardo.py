"""São Bernardo de Claraval, passagens que citam Tobias (PL 182–184, Corpus Corporum), por capítulo. Grupo `mod-bernardo`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/tb-mod-bernardo.py

As obras de Bernardo no Corpus Corporum têm idno de 11186 a 11330 (cada sermão ou tratado um idno). O script varre esse intervalo, guarda só as obras em que aparece «II Esdr.»/«Neh.» + capítulo ou um nome/frase distintivo
de Tobias (Tobias, Sanaballat, a espada e a obra, os muros), e corta como em `_tobias_mod_passagens.py` (APROXIMADO). Arquivo: bernardo-passagens-sobre-tobias.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_comum as C
import _tobias_mod_passagens as P

RX = re.compile(r'(?<![\w.])(?:Tob\.|Tobiae|Thobiae)\s*,?\s*(?:cap\.\s*)?(?:[IVXL]+|\d+)\b|\bTobi\w+|\bRaphael\b|\bAsmod\w+|[Qq]uod ab alio oderis|Quod tibi non vis fieri|[Ee]leemosyna .{0,40}a morte liberat')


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
    print(len(O), 'obras de Bernardo com citação ou nome de Tobias:', O)
    P.rodar('mod-bernardo', 'bernardo-passagens-sobre-tobias', 'São Bernardo de Claraval, passagens sobre Tobias',
            'São Bernardo de Claraval (1090–1153)', 'Bernardo', O, por_obra=3,
            nota_extra='Bernardo não comentou Tobias; as passagens são citações dos sermões e das cartas (a esmola, a cegueira de Tobias, o anjo Rafael).')
