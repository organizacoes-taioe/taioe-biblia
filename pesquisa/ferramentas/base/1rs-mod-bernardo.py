"""São Bernardo de Claraval, passagens que citam I Reis (PL 182–184, Corpus Corporum), por capítulo. Grupo `mod-bernardo`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1rs-mod-bernardo.py

As obras de Bernardo no Corpus Corporum têm idno de 11186 a 11330 (cada sermão ou tratado um idno; títulos no cabeçalho do arquivo). O script varre esse intervalo
(copiando do cache de Rute, quando existe, ou baixando para cache/1reis/cc_<idno>.txt, um por vez, pausa de 1 s), guarda só as obras em que aparece «(III Reg», Elias, Salomão, Sarepta, Nabot, Acab, Jezabel, Carmelo, Horeb ou a rainha de Sabá, e corta
como em `_1reis_mod_passagens.py` (APROXIMADO). O volume exato da PL (182, 183 ou 184) não está no arquivo: o rótulo diz «PL 182–184» e traz a coluna. Arquivo: bernardo-passagens-sobre-1reis.md.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C
import _1reis_mod_passagens as P

RX = re.compile(r'\(III Reg|\bElias\b|\bHelias\b|\bElisaeus\b|\bSalomon\b|\bSalomonis\b|\bSarepta\b|\bSareptan\w*|\bNaboth\b|\bAchab\b|\bIezabel\b|\bJezabel\b|\bCarmel\w*|\bHoreb\b|\bIeroboam\b|\bRoboam\b|regina Saba|regina austri|regina Austri|Thesbit\w+')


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
    print(len(O), 'obras de Bernardo com citação ou nome de I Reis:', O)
    P.rodar('mod-bernardo', 'bernardo-passagens-sobre-1reis', 'São Bernardo de Claraval, passagens sobre I Reis',
            'São Bernardo de Claraval (1090–1153)', 'Bernardo', O, por_obra=3,
            nota_extra='Bernardo não comentou I Reis; as passagens são citações dos sermões (Cântico dos Cânticos: Salomão, o trono de marfim, a rainha de Sabá; sermões do ano litúrgico; cartas; Elias). Palavras-chave amplas (Salomão, Elias) trazem falsos positivos (Salomão = autor do Cântico).')
