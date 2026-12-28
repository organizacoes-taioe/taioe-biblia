"""Eclesiástico: Didaqué 4,5 (= Eclo 4,31), texto grego da Wikisource grega.

    python3 -I -X utf8 pesquisa/ferramentas/base/eo-gregos-didaque.py"""
import os, sys, re, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastico_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eo-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
url = 'https://el.wikisource.org/wiki/%CE%94%CE%B9%CE%B4%CE%B1%CF%87%CE%AE_%CF%84%CF%89%CE%BD_%CE%94%CF%8E%CE%B4%CE%B5%CE%BA%CE%B1_%CE%91%CF%80%CE%BF%CF%83%CF%84%CF%8C%CE%BB%CF%89%CE%BD'
t = C.ler(C.baixar(url + '?action=raw', 'didache-wikisource.txt'))
l = next(x for x in t.split('\n') if 'πρὸς μὲν τὸ λαβεῖν' in x)
C.gravar(4, 'didaque-passagens', 'Didaqué 4,5–8: Eclo 4,31', G.campos('Anônimo (Didaqué, séc. I–II)', 'Didaché 4,5–8', 'Eclo 4,31 (sem citar o nome do livro)', 'Texto da Wikisource grega: conferir numa edição (Bryennios; Funk)', url, 'o dito sobre receber e dar, com os versículos seguintes'), l.strip(),
         nota='Paralelo, não citação nomeada.')
C.finalizar()
G.registrar('eo-gregos-didaque', 'Didaqué 4,5–8', [4], 1)
