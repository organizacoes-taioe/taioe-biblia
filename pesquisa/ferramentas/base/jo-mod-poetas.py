"""Poetas latinos cristãos (Prudêncio, Dracôncio, Sedúlio, Venâncio Fortunato, Paulino de Nola, Aldelmo…), passagens sobre Jó (PL, Corpus Corporum). Grupo `mod-poetas`.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jo-mod-poetas.py

Corte por citação de Migne «(Job. N, v)» e frase da Nova Vulgata (APROXIMADO; jo-mod-comum.py). Em verso, a citação de Migne é rara e as frases da Vulgata vêm parafraseadas: pouco rende; pistas no relatório. Arquivo: poetas-passagens-sobre-iob.md.
"""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_sp = importlib.util.spec_from_file_location("M", os.path.join(os.path.dirname(os.path.abspath(__file__)), "jo-mod-comum.py"))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)

OBRAS = {
    7700: ('Prudêncio, Carmina', 59), 7703: ('Prudêncio, Contra Symmachum', 60), 7704: ('Prudêncio, Dittochaeum', 60), 7705: ('Prudêncio, Peristephanon', 60), 7706: ('Prudêncio, Psychomachia', 60),
    7701: ('Dracôncio, Carmen de Deo', 60), 7702: ('Dracôncio, Satisfactio ad Guntharium', 60), 8271: ('Dracôncio, Hexameron', 60),
    7055: ('Sedúlio, Carmen Paschale', 19), 7056: ('Sedúlio, Carmen de incarnatione', 19),
    8325: ('Venâncio Fortunato, Miscellanea', 88), 8338: ('Venâncio Fortunato, Vita S. Radegundis', 88),
    7752: ('Santo Ênodio de Pavia, Carmina', 63), 7720: ('São Paulino de Nola, Poemata', 61), 7880: ('Arator, De actibus apostolorum', 68),
    8342: ('Aldelmo, De laudibus virginitatis', 89), 8343: ('Aldelmo, De laudibus virginum', 89), 8346: ('Aldelmo, Epistolae', 89), 8344: ('Aldelmo, De octo principalibus vitiis', 89), 21377: ('Aldelmo, De septenario et de metris', 89),
}
OBRAS.update({8513: ('Beda, Martyrologium poeticum', 94), 8228: ('[Auctor incertus] Breviarium', ''), 8514: ('Beda, Martyrologium', 94)})


if __name__ == "__main__":
    M.rodar('mod-poetas', 'poetas-passagens-sobre-iob', 'Poetas latinos cristãos, passagens sobre Jó', 'Vários poetas latinos cristãos (Prudêncio, Dracôncio, Sedúlio, Venâncio Fortunato, Paulino de Nola, Aldelmo)', 'Poetas', OBRAS, por_obra=4,
            nota_extra='O autor e a obra de cada trecho estão no rótulo. Esperados: Prudêncio (Hamartigenia, Cathemerinon), Dracôncio (Carmen de Deo: a paciência de Jó), Paulino de Nola (Carmina), Venâncio Fortunato, Aldelmo (De laudibus virginitatis).')
