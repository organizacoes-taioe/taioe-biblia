"""Sabedoria, orientais: varredura do Digital Syriac Corpus (cache/2samuel/orientais/sc) por menções da «Grande Sabedoria» / «Sabedoria de Salomão»
e por Sb 1,13; 2,24; 3,1; 4,8-9 em siríaco: nada a cortar; só pistas e ausências.

    python3 -I -X utf8 pesquisa/ferramentas/base/sb-ori-siriaco.py"""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _sabedoria_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sb-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

C.pista(1, 'ori', 'Moisés bar Kepha (†903) cita «Grande Sabedoria 1,3» (Digital Syriac Corpus, texto 474, https://syriaccorpus.org/474): SÓ PISTA (siro-ortodoxo, fora da comunhão com Roma; não vai ao site).')
C.pista(6, 'ori', 'Eusébio, *História eclesiástica* V, 8 em siríaco (Digital Syriac Corpus, texto 480) repete a citação de Ireneu sobre Sb 6,19: usar o grego/latim; https://syriaccorpus.org/480')
for c in range(1, 20):
    C.ausente(c, 'ori', 'Santo Efrém, Afraates, São Tiago de Sarug: não se conhece comentário seu à Sabedoria; no Digital Syriac Corpus não se achou citação identificável (busca só por «Grande Sabedoria», «Sabedoria de Salomão» e Sb 1,13; 2,24; 3,1; 4,8-9: alusões não foram conferidas).')
    C.pista(c, 'ori', 'São Gregório de Narek, *Livro das Lamentações*: alusões sem índice por versículo (archive.org/details/narekaghtitsham00awetgoog, OCR armênio fraco); não varrido.')
C.gravar_extras('ori'); C.finalizar()
G.registrar('sb-ori-siriaco', 'Digital Syriac Corpus e orientais: só pistas e ausências', range(1, 20), 0, 'nenhuma passagem oriental cortada', grupo='gregos')
