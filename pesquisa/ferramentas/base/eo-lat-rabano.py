"""Rabano Mauro, Commentariorum in Ecclesiasticum libri decem (PL 109, 763–1126; OCR do archive.org, patrologiaecur109mign).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/eo-lat-rabano.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('eo-lat-comum')
C = T.C
ID, NOME, FIM = 'patrologiaecur109mign', 'pl109_patrologiaecur109mign.txt', 84509
C.baixar(f'https://archive.org/download/{ID}/{ID}_djvu.txt', NOME, minimo=1000000)
ini = T.segmentar(T.linhas(NOME), 57377, FIM, 15, C.CAPS)
MAO = {44: 81134, 45: 81396, 47: 82141, 48: 82516, 15: 64753, 16: 65222, 51: 84042}  # começos conferidos no OCR (título ou lema do v. 1), depois da auditoria
ini.update(MAO)
tr = {c: (ini[c], ini[c + 1] - 1 if c < 51 else FIM) for c in C.CAPS}
T.ocr(NOME, 'rabano-commentaria-in-ecclesiasticum', 'Rabano Mauro (c. 780–856)', 'Commentariorum in Ecclesiasticum libri decem', tr,
      'PL 109, 763–1126', f'https://archive.org/details/{ID}',
      'Os capítulos de Rabano não são os da Bíblia: o corte é pelo lema (trigramas da Vulgata antiga, por blocos de 15 linhas), com folga de cerca de '
      'um quarto de coluna de cada lado. Duas colunas e OCR ruim: conferir o original pela imagem. O cap. 1 traz a Praefatio a Otgário.', folga=15, justos=MAO, aprox=[50, 51])
