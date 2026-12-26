"""São Gregório Magno, passagens sobre Provérbios fora das Moralia (Regula pastoralis, Hom. in Ezechielem, Hom. in Evangelia, Dialogi; PL 75–77, Corpus Corporum). Grupo `mod-gregorio`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/pv-mod-gregorio.py

Corte por citação de Migne «(Prov. N, v)» e frase da Nova Vulgata (APROXIMADO; pv-mod-comum.py). A Regula pastoralis cita Provérbios muito (Pr 29,18; 18,17; 10,19...).
"""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_sp = importlib.util.spec_from_file_location("M", os.path.join(os.path.dirname(os.path.abspath(__file__)), "pv-mod-comum.py"))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)

OBRAS = {21435: ('Regula pastoralis', '77'), 21412: ('Homiliae in Ezechielem', '76'), 8053: ('Homiliae in Evangelia', '76'), 8063: ('Dialogi', '77')}

if __name__ == '__main__':
    M.rodar('mod-gregorio', 'gregorio-magno-passagens-sobre-proverbios', 'São Gregório Magno, passagens sobre Provérbios (fora das Moralia)', 'São Gregório Magno (c. 540–604)', 'Gregório Magno', OBRAS, por_obra=40,
            nota_extra='Fora das Moralia (que são do grupo lat). A Regula pastoralis (PL 77) cita Provérbios em quase toda página.')
