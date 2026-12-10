"""Santo Isidoro, Prooemia in libros Veteris ac Novi Testamenti, nº 26 «De libro Ruth» (PL 83, 161), por capítulo de Rute.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-lat-isidoro-prooemia.py

Texto 8215 do Corpus Corporum (https://mlat.uzh.ch/browser?text=8215). Introdução de 4 linhas ao livro (História de Rute; os hebreus o põem depois de Juízes, os latinos entre os livros dos Reinos).
Vale para o livro todo: vai em Rt 1 (abertura).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

GRUPO = 'lat-isidoro-prooemia'
L = C.cc_linhas(8215)
a = next(i for i, l in enumerate(L) if re.match(r'^\s+De libro Ruth\.', l))
b = next(i for i, l in enumerate(L) if i > a and re.match(r'^\s+De libro Regum\.', l))
corpo = C.cortar(L, a, b)
campos = {'Autor': 'Santo Isidoro de Sevilha (c. 560–636)', 'Obra': 'Prooemia in libros Veteris ac Novi Testamenti, nº 26 «De libro Ruth»', 'Passagem': 'Rt 1–4 (o livro todo: lugar na Bíblia e assunto)',
          'Edição': C.edicao_pl(83, corpo), 'Fonte': 'https://mlat.uzh.ch/browser?text=8215 (Corpus Corporum, PL 83)', 'Cobre': 'a introdução inteira ao livro (4 linhas)', 'Oriental': 'não', 'Língua': 'la'}
C.gravar(1, 'isidoro-prooemia-de-libro-ruth', 'Santo Isidoro, Prooemia, «De libro Ruth»', campos, corpo, 'Introdução curtíssima: a história de Rute como raiz da família de David; os hebreus o juntam a Juízes, os latinos o põem entre os Reinos. Só em Rt 1 por ser introdução.')
print(corpo)
C.gravar_extras(GRUPO)
C.finalizar()
