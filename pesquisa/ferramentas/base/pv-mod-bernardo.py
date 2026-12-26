"""São Bernardo de Claraval, passagens que citam Provérbios (PL 182–184, Corpus Corporum), por capítulo. Grupo `mod-bernardo`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/pv-mod-bernardo.py

As obras de Bernardo no Corpus Corporum têm idno de 11186 a 11330 (cada sermão ou tratado um idno; mais 21366, 21392, 21414). O script varre esse intervalo, guarda só as obras
em que aparece «(Prov. N» de Migne, e corta como em pv-mod-comum.py (citação de Migne e frase da Vulgata; APROXIMADO). Arquivo: bernardo-passagens-sobre-proverbios.md.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_sp = importlib.util.spec_from_file_location("M", os.path.join(os.path.dirname(os.path.abspath(__file__)), "pv-mod-comum.py"))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)


def obras():
    out = {}
    for i in list(range(11186, 11331)) + [21366, 21392, 21414]:
        try:
            M.garantir(i)
            t = C.cc_texto(i)
        except Exception as e:  # noqa
            print('  falhou', i, str(e)[:50])
            continue
        cab = [x for x in t.split('\n')[:12] if x.strip()]
        if len(cab) < 4 or 'Bernardus' not in cab[2]:
            continue
        if len(M.CIT.findall(t)) >= 1:
            out[i] = (cab[3].strip(), '182–184')
    return out


if __name__ == '__main__':
    O = obras()
    print(len(O), 'obras de Bernardo com citação de Provérbios')
    M.rodar('mod-bernardo', 'bernardo-passagens-sobre-proverbios', 'São Bernardo de Claraval, passagens sobre Provérbios',
            'São Bernardo de Claraval (1090–1153)', 'Bernardo', O, por_obra=4,
            nota_extra='Autor e obra de cada trecho estão no rótulo. Provérbios é citado sobretudo em Pr 8 (Sabedoria), Pr 9, Pr 31 e em máximas soltas (Pr 1,7; 3,34; 10,12; 16,18; 18,17).')
