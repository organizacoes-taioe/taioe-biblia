"""Glosa ordinaria (na PL sob Valafrido Estrabão), Prophetia Jeremiae, PL 114 (OCR do archive.org patrologiaecursu0114mign).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/jr-lat-glosa-ordinaria.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('jr-lat-comum')
C = T.C
NOME = 'pl114_djvu.txt'
C.baixar('https://archive.org/download/patrologiaecursu0114mign/patrologiaecursu0114mign_djvu.txt', NOME, minimo=1000000)
L = T.linhas(NOME)
FIM = next(i for i in range(4900, 5100) if L[i].strip().startswith('THRENI'))
ini = {}
for i in range(470, FIM):
    m = re.match(r'^\W{0,3}CAPUT (PRIMUM|[IVXL]+)\b', L[i])
    if m:
        ini[1 if m.group(1) == 'PRIMUM' else C.romano(m.group(1))] = i
print('sem título', sorted(set(range(1, 53)) - set(ini)))
ordem = sorted(ini.items(), key=lambda x: x[1])
trecho = {c: [i, ordem[k + 1][1] if k + 1 < len(ordem) else FIM] for k, (c, i) in enumerate(ordem)}
trecho[1][0] = next(i for i in range(470, 500) if 'PROLOGUS' in L[i])
# nas colunas do OCR o título do 45 vem antes dos do 41 e 44: o 40, o 45 e o 44 ficam misturados
trecho[40][1] = ini[41]
trecho[45][1] = ini[41]
trecho[44][1] = ini[46]
MISTO = {40: 'colunas misturadas no OCR com o cap. 45', 45: 'colunas misturadas no OCR com o fim do 40', 44: 'colunas misturadas no OCR com o fim do 45'}
por = {c: [(f'[linhas {a + 1}–{b} de {NOME}' + (f'; {MISTO[c]}' if c in MISTO else '') + ']\n' + '\n'.join(L[a:b]), 'o capítulo' + (f' ({MISTO[c]})' if c in MISTO else ''))]
       for c, (a, b) in trecho.items()}
for c in (42, 43):
    C.ausente(c, 'lat', 'Glosa ordinaria (PL 114): «Textus sacer sine expositione» (sem glosa no capítulo).')
T.gravar('glosa-ordinaria-jeremias', 'Glosa ordinaria (escola de Anselmo de Laon, séc. XII; na PL sob Valafrido Estrabão)', 'Glossa ordinaria, Prophetia Jeremiae', por,
         'PL 114', 'https://archive.org/details/patrologiaecursu0114mign',
         'OCR sem correção, duas colunas. Cortado pelos títulos CAPUT. Muitas glosas só dão o começo e o fim do trecho de Rábano («usque ad…»).', bordas=False)
T.extras()
