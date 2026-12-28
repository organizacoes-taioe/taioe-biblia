"""Paulo de Palácio de Salazar, In Ecclesiasticum commentarius (Colônia, 1593; OCR do archive.org).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/eo-lat-palacio.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('eo-lat-comum')
C = T.C
ID, NOME = 'bub_gb_sxbdtvr4QZYC', 'palacio_1593_djvu.txt'
C.baixar(f'https://archive.org/download/{ID}/{ID}_djvu.txt', NOME, minimo=1000000)
L = T.linhas(NOME)
FIM = len(L)
ini = T.segmentar(L, 1, FIM, 20, C.CAPS)
MAO = {1: 2150, 2: 4412, 20: 22755, 21: 23582, 32: 32234, 33: 32845, 39: 37510, 40: 38678}  # começos conferidos no OCR (título ou lema do v. 1), depois da auditoria
ini.update(MAO)
tr = {c: (ini[c], ini[c + 1] - 1 if c < 51 else FIM) for c in C.CAPS}
T.ocr(NOME, 'palacio-commentarius-in-ecclesiasticum', 'Paulo de Palácio de Salazar (séc. XVI)', 'In Ecclesiasticum commentarius', tr,
      'Colônia, 1593', f'https://archive.org/details/{ID}',
      'O corte é pelo lema (trigramas da Vulgata antiga, por blocos de 20 linhas), com folga de 20 linhas de cada lado. O cap. 1 começa na Praefatio (que cita o cap. 51, sobre o autor); dedicatória e índices de fora.',
      folga=20, justos=MAO, aprox=[1, 20])
