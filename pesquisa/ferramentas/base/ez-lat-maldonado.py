"""João Maldonado SJ, Commentarii in Ezechielem (em Commentarii in prophetas IV, 1611; OCR do archive.org bub_gb_8j4zAlz1BPIC).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ez-lat-maldonado.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ez-lat-comum')
C = T.C
NOME = 'maldonado_bub_gb_8j4zAlz1BPIC_djvu.txt'
C.baixar('https://archive.org/download/bub_gb_8j4zAlz1BPIC/bub_gb_8j4zAlz1BPIC_djvu.txt', NOME, minimo=1000000)
TIT = re.compile(r'^\W{0,4}(?:IN\s+EZECHIELEM\W*C ?A ?P|C ?A ?P ?V ?T)\W{0,4}([IVXLl1][IVXLl1 ]{0,10})')
por = T.por_ocr(NOME, 20068, 38101, titulo=TIT, bonus=40, passo=20, folga=(10, 4))
# nos caps. 12–17 a digitalização traz as páginas fora de ordem: blocos pelos títulos de página (aproximado)
T.acertar(por, NOME, {12: [(24794, 25012)], 13: [(25560, 25894)], 14: [(26769, 26863)], 15: [(25012, 25081), (26016, 26030)],
                      16: [(25081, 25560), (26030, 26404), (26863, 27302)], 17: [(26404, 26769), (27302, 27605)]})
C.pista(45, 'lat', 'Maldonado, In Ezechielem 45: título não achado no OCR (archive.org bub_gb_8j4zAlz1BPIC, linhas ~36993–37059 do _djvu.txt); ver na imagem.')
T.gravar('maldonado-in-ezechielem', 'João Maldonado SJ (1533–1583)', 'Commentarii in Ezechielem (Commentarii in prophetas IV)', por,
         '1611', 'https://archive.org/details/bub_gb_8j4zAlz1BPIC',
         'OCR sem correção, com páginas de Baruc intercaladas no começo. Corte pelos títulos e pelos trigramas da Vulgata. Comentário breve.', bordas=False)
T.extras()
