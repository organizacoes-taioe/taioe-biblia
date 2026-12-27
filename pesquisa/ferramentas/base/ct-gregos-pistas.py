"""Cântico, grupo gregos: obras não obtidas, só pista.

    python3 -I -X utf8 pesquisa/ferramentas/base/ct-gregos-pistas.py"""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _cantico_comum as C
_s = importlib.util.spec_from_file_location("G", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ct-gregos-comum.py"))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

TODOS = [
 "Santo Hipólito: cortada a versão alemã (GCS 1); os originais georgiano, armênio e eslavo (CSCO 263–264) não obtidos.",
 "Nilo de Ancira, Comentário ao Cântico (ed. Rosenbaum 2004 / SC 403, moderna): o khazarzar não tem pasta de Nilo (PG 79); não baixado; 60 extratos na catena de Procópio.",
 "Miguel Pselo, Expositio in Canticum e a catena dos «três Padres» (Nisseno, Nilo, Máximo; PG 122, 537–686): não está no khazarzar; não obtido.",
]
for c in range(1, 9):
    for l in TODOS:
        C.pista(c, "gregos", l)
C.gravar_extras("gregos"); G.registrar("ct-gregos-pistas", "pistas (Fílon, Nilo, Pselo, Metódio, Hipólito)", range(1, 9), 8, "só pista")
