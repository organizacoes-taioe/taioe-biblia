"""Cântico, grupo orientais (siríacos e armênio): pistas e ausentes.

    python3 -I -X utf8 pesquisa/ferramentas/base/ct-ori-siriaco.py"""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _cantico_comum as C
_s = importlib.util.spec_from_file_location("G", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ct-gregos-comum.py"))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

for c in range(1, 9):
    C.pista(c, "orientais", "São Gregório de Narek, Comentário ao Cântico (armênio; tradução inglesa de R. R. Ervine, 2007, sob direitos): sem texto aberto utilizável (archive.org: buscas por «Gregory of Narek» e «Narek song of songs» só dão edições sob empréstimo ou outras obras); não obtido. Doutor da Igreja: vale procurar.")
    C.ausente(c, "orientais", "Santo Efrém: não se conhece comentário seu ao Cântico; nos OCR do cache (efrem_djvu, efrem2_djvu; qualidade ruim) não há citação «Cant.» legível.")
    C.pista(c, "orientais", "São Tiago de Sarug: não se conhece memra sobre o Cântico; as Homiliae selectae (Bedjan) são só em siríaco, sem índice pesquisável; não varridas.")
C.pista(2, "orientais", "Afraates, Demonstrações 5 e 6 (Parisot, PS I/1): eco de Ct 2,12–13 (nota de Parisot, na linha de Mt 24,32; o OCR perdeu a coluna latina, nada cortado). Parisot nota que Afraates não cita o Cântico expressamente (Praefatio; archive.org patrologiasyriac01graf).")
for c in (1, 3, 4, 5, 6, 7, 8):
    C.ausente(c, "orientais-afraates", "Afraates: não cita expressamente o Cântico (segundo o prefácio de Parisot).")
C.gravar_extras("orientais"); C._extras = {k: v for k, v in C._extras.items() if k[2] == "orientais-afraates"}; C.gravar_extras("orientais-afraates")
G.registrar("ct-ori-siriaco", "Narek, Efrém, Afraates, Sarug: pistas e ausentes", range(1, 9), 0, "nenhum texto oriental cortado", grupo="gregos")
