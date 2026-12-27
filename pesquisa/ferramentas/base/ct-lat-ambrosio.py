"""Commentarius in Cantica atribuído a Ambrósio (cc 6963, PL 15).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-ambrosio.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
L = C.cc_linhas(6963)
trechos, avisos = T.por_cabecalhos(L)
T.gravar(6963, 'ambrosio-commentarius', 'Santo Ambrósio (compilação de Guilherme de Saint-Thierry)', 'Commentarius in Cantica canticorum (catena de textos de Ambrósio)', trechos, 15, notas='Não é obra contínua de Ambrósio: é a compilação de Guilherme de Saint-Thierry (séc. XII) com trechos de várias obras dele.', avisos=avisos)
