"""Dionísio Cartuxo, Enarratio in Ecclesiasticum (1555; OCR já no cache).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/eo-lat-dionisio.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('eo-lat-comum')
C = T.C
NOME, FIM = 'dionisio_1555_sap_djvu.txt', 54950
ini = T.segmentar(T.linhas(NOME), 39505, FIM, 10, C.CAPS)
# títulos «Expositio cap. N» legíveis mandam; 23 achado à mão (cabeçalho corrido)
for i, s in enumerate(T.linhas(NOME), 1):
    m = re.search(r'[Ee]xpo[a-z]*tio cap\. ?(\d+)', s)
    if m and int(m.group(1)) in ini and 0 < ini[int(m.group(1))] - i < 250:
        ini[int(m.group(1))] = i
ini.update({15: 43853, 16: 44084, 23: 45620, 32: 48465})  # achados à mão pelo lema e pelos títulos
MAO = {10: 42420, 11: 42800, 12: 43160, 13: 43320, 14: 43558, 18: 44452, 19: 44768, 20: 44990, 21: 45172, 22: 45390, 30: 47848, 31: 48135, 35: 49465, 36: 49715, 43: 52060, 44: 52434, 45: 52600, 46: 52995, 47: 53247}  # começos conferidos no OCR (título ou lema do v. 1), depois da auditoria
ini.update(MAO)
tr = {c: (ini[c], ini[c + 1] - 1 if c < 51 else FIM) for c in C.CAPS}
T.ocr(NOME, 'dionisio-cartuxo-enarratio', 'Dionísio Cartuxo (1402–1471)', 'Enarratio in Ecclesiasticum', tr, 'Colônia, 1555', 'https://archive.org/details/ARes21116',
      'O corte é pelo lema (trigramas da Vulgata antiga, por blocos de 10 linhas), com folga de 40 linhas de cada lado. OCR muito ruim: fronteiras podem errar em até uma página (15, 16, 23 e 32 fixados à mão).', folga=40, justos=MAO, aprox=[20, 21, 30, 31, 35, 36, 43, 44])
