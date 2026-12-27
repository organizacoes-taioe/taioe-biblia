"""Ausentes e pistas do grupo lat.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/sb-lat-extras.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('sb-lat-comum')
C = T.C
for c in C.CAPS:
    C.ausente(c, 'lat', 'Paterius, Liber testimoniorum (cc 8106): não há seção do Liber Sapientiae (conferido pelos títulos do arquivo).')
    C.ausente(c, 'lat', 'Santo Isidoro, Quaestiones in Vetus Testamentum, Allegoriae e De ortu et obitu: não têm seção sobre o livro da Sabedoria.')
    C.pista(c, 'lat', 'Cornélio Jansênio de Gand (comentário à Sabedoria), Calmet (versão latina) e João Lorino: não procurados nesta rodada.')
C.pista(1, 'lat', 'Bossuet, prefácio geral dos Libri Salomonis (bossuet_1732_djvu.txt, começo do volume): fala da Sabedoria; não cortado.')
C.gravar_extras('lat')
T.registrar('ausentes e pistas', 'grupo lat', [], [], [])
