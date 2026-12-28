"""Eclesiástico, grupo gregos: ausentes (nenhum comentário grego corrido) e pistas gerais (o que não abriu ou não foi procurado).

    python3 -I -X utf8 pesquisa/ferramentas/base/eo-gregos-pistas.py"""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastico_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eo-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

for c in C.CAPS:
    C.ausente(c, 'gregos', 'Nenhum Padre grego deixou comentário corrido ao Eclesiástico: só passagens (`*-passagens.md`), *Sacra parallela* (arquivo à parte) e sinopses.')
    C.pista(c, 'gregos', 'São Doroteu de Gaza, *Instruções* (PG 88, 1611–1844; archive.org/details/PatrologiaGraeca, vol. 088): varrido no OCR sem achar 3 sequências da LXX numa janela; alusões curtas não seguidas.')
for c in range(44, 51):
    C.pista(c, 'gregos', 'Louvor dos Pais: a varredura da LXX (4 palavras seguidas e frases) achou citação grega só nos caps. 46 e 49 (`*-louvor-passagens.md`); alusões e paráfrases (Enoc 44,16; Samuel 46,20 no debate sobre a pitonisa; Elias 48,1-11) não foram seguidas.')
C.pista(2, 'gregos', 'São Clemente de Roma, 1 Cor: conferir alusões a Eclo 2,11 (cap. 60,1); não confirmado na varredura (de memória: conferir).')
C.gravar_extras('gregos'); C.finalizar()
G.registrar('eo-gregos-pistas', 'Ausentes e pistas gerais', C.CAPS, 0)
