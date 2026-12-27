"""Roberto Holcot OP, In librum Sapientiae praelectiones (ed. 1689; OCR do archive.org, bub_gb_ktbtnlekQP8C).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/sb-lat-holcot.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('sb-lat-comum')
C = T.C
ID = 'bub_gb_ktbtnlekQP8C'
C.baixar(f'https://archive.org/download/{ID}/{ID}_djvu.txt', 'holcot_1689_djvu.txt', minimo=1000000)
L = T.linhas('holcot_1689_djvu.txt')
# os 19 títulos CAPITULUM, na ordem, antes da tábua final
ini = [i + 1 for i in range(1000, 68000) if re.match(r'^.{0,3}CAPIT[UV]L[UV]M', L[i])]
# o título do cap. X saiu sem «CAPITULUM» legível (linha 38507) e o do XV vem repetido (página digitalizada duas vezes)
assert len(ini) == 19 and 53206 in ini, ini
ini = sorted(set(ini) - {53206} | {38505})
ini[0] = 688  # as duas primeiras lições são o prólogo
fim = next(i for i in range(ini[-1], 68731) if re.match(r'INDEX P R', L[i]))  # antes do 1.º índice
T.ocr('holcot_1689_djvu.txt', 'holcot-in-librum-sapientiae', 'Roberto Holcot OP (c. 1290–1349)', 'Commentarius in librum Sapientiae',
      {c: l for c, l in enumerate(ini, 1)}, fim, 'Hagenau/Colônia, ed. 1689', f'https://archive.org/details/{ID}',
      'Cortado pelos títulos CAPITULUM; o cap. 1 traz as duas lições de prólogo. Lições escolásticas com muitos exemplos morais. '
      'OCR fraco (o texto em itálico sai pior): conferir pela imagem.')
