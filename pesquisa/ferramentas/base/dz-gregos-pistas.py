"""Pistas gerais dos gregos para os doze. Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dz-gregos-pistas.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
G = importlib.import_module('dz-gregos-comum')
for p in G.ORDEM:
    M = G.LIVROS[p]
    for c in M.CAPS:
        M.pista(c, 'gregos', 'Teodoro de Mopsuéstia, Commentarius in XII prophetas (PG 66): só pista, condenado; não vai ao site.')
M = G.LIVROS['oseias']
M.pista(1, 'gregos', 'Orígenes, fragmento sobre Oseias (Filocalia 8 e catenas): não cortado à parte; o que a varredura achou está em origenes-passagens.md.')
G.LIVROS['jonas'].pista(1, 'gregos', 'Basílio de Selêucia, homilias sobre Jonas (PG 85); São João Crisóstomo, De paenitentia 5 e Ad populum Antiochenum 5 e 20; São Gregório de Nazianzo, Or. 2; São Cirilo de Jerusalém, Cat. 14: não cortados à parte (o que cita o texto está nas passagens).')
G.gravar_extras('gregos')
print('ok')
