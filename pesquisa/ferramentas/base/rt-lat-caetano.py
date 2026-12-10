"""Tomás de Vio, o Cardeal Caetano (1469–1534), In librum Ruth annotationes (In omnes authenticos Veteris Testamenti historiales libros commentarii, 1533), por capítulo de Rute.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-lat-caetano.py

Baixa UMA vez o OCR do Google Books/archive.org (https://archive.org/details/bub_gb_aTy7bVVB6xAC ; .../download/bub_gb_aTy7bVVB6xAC/bub_gb_aTy7bVVB6xAC_djvu.txt, 2,5 MB) para pesquisa/cache/rute/caetano_1533_djvu.txt.
Caetano só escreve uma introdução e duas anotações, ambas sobre Rt 1 (Dt 25 e o levirato; o conselho de Noemi a Rute); termina «Plura non occurrunt scribenda». Só Rt 1.
OCR do tipo gótico do séc. XVI, ruim: conferir na imagem.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

URL = 'https://archive.org/details/bub_gb_aTy7bVVB6xAC'
OCR = 'https://archive.org/download/bub_gb_aTy7bVVB6xAC/bub_gb_aTy7bVVB6xAC_djvu.txt'
GRUPO = 'lat-caetano'
p = C.baixar(OCR, 'caetano_1533_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
a = next(i for i, l in enumerate(L) if re.search(r'brumruth\s+annotationes', l)) - 3
b = next(i for i, l in enumerate(L) if i > a and re.search(r'Plura\s+non\s+occurrunt\s+feribenda', l)) + 2
corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
campos = {
    'Autor': 'Tomás de Vio, Cardeal Caetano (1469–1534)',
    'Obra': 'In librum Ruth annotationes (In omnes authenticos Veteris Testamenti historiales libros commentarii)',
    'Passagem': 'Rt 1 (a lei do levirato em Rt 1,11-13; o conselho de Noemi, «reverterim ad populum suum»)',
    'Edição': 'Roma, 1533 (digitalização Google Books)',
    'Fonte': URL,
    'Cobre': 'todo o comentário de Caetano a Rute (a introdução e duas anotações, ~35 linhas); só toca Rt 1',
    'Oriental': 'não',
    'Língua': 'la',
}
C.gravar(1, 'caetano-annotationes-in-ruth', 'Cardeal Caetano, In librum Ruth annotationes', campos, corpo,
         'Caetano acha a história «tão clara que não precisa de exposição»; só duas anotações: o levirato entre irmãos carnais (Rt 1,11) e a exortação de Noemi (Rt 1,15). OCR ruim (gótico do séc. XVI): conferir na imagem.')
for cap in (2, 3, 4):
    C.ausente(cap, GRUPO, f'Caetano, In librum Ruth annotationes: nada sobre Rt {cap} («Plura non occurrunt scribenda circa libellum hunc»).')
print(corpo.count('\n'), 'linhas')
C.gravar_extras(GRUPO)
C.finalizar()
