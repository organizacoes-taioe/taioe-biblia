"""São Bernardo de Claraval, passagens que citam Esdras (PL 182–184, Corpus Corporum), por capítulo. Grupo `mod-bernardo`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/esd-mod-bernardo.py

As obras de Bernardo no Corpus Corporum têm idno de 11186 a 11330 (cada sermão ou tratado um idno). O script varre esse intervalo, guarda só as obras em que aparece «I Esdr.»/«Esdr.» + capítulo ou um nome/frase distintivo
de Esdras (Zorobabel, Ciro e o edito, o escriba Esdras, a Páscoa, os casamentos mistos, Ageu e Zacarias com o Templo), e corta como em `_esdras_mod_passagens.py` (APROXIMADO). Arquivo: bernardo-passagens-sobre-esdras.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_comum as C
import _esdras_mod_passagens as P

RX = re.compile(r'(?<![\w.])(?:I|1|III|3)\.?\s*Esdr\w*|(?<![\w.])(?:I|1)\.?\s*Esdr\w*\.?\s*,?\s*(?:cap\.\s*)?(?:[IVX]+|\d+)\b|(?<![\w.])(?<!II )(?<!III )Esdr\w*\.?\s*,?\s*(?:cap\.\s*)?(?:[IVX]+|\d+)\b|\bZorobabel\b|scriba velox|spiritum Cyri|Cyr\w+ .{0,100}(?:templ|aedific|captiv)|uxores alienigenas|flebant voce magna|fundamenta templi|Aggae\w+ .{0,60}Zachari')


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
    print(len(O), 'obras de Bernardo com citação ou nome de Esdras:', O)
    P.rodar('mod-bernardo', 'bernardo-passagens-sobre-esdras', 'São Bernardo de Claraval, passagens sobre Esdras',
            'São Bernardo de Claraval (1090–1153)', 'Bernardo', O, por_obra=3,
            nota_extra='Bernardo não comentou Esdras; as passagens são citações dos sermões e das cartas (a volta do exílio, a reconstrução do Templo e da Cidade santa, Zorobabel e Josué, Esdras e a Lei, os casamentos mistos).')
