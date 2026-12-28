"""Dionísio Cartuxo, Enarratio in Isaiam prophetam (Opera omnia, t. 8, Montreuil, 1899; OCR do archive.org operaomniainunum08deni).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/is-lat-dionisio.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('is-lat-comum')
C = T.C
NOME = 'dionisio_opera8_djvu.txt'
C.baixar('https://archive.org/download/operaomniainunum08deni/operaomniainunum08deni_djvu.txt', NOME, minimo=1000000)
L = T.linhas(NOME)
# título corrente de cada página: «ENARRATIO IN CAP. N ISAIAE»
TIT = re.compile(r'^.{0,8}ENARRATIO\s+I[NX]\s+C\S{1,3}\s+([IVXLl1 ]{1,9}?)\.?\s+I\s?S')
A = next(i for i in range(38000, 38700) if 'ENARRATIO' in L[i] and 'ISA' in L[i]) - 250
B = next(i for i in range(87800, 89000) if re.match(r'^\s*INDEX\s+ANAL', L[i]))
r = T.segmentar(L, A, B, 30, list(range(1, 67)), titulo=TIT, bonus=40)
C.pista(20, 'lat', 'Dionísio Cartuxo, Enarratio in Isaiam 20: a digitalização pula as pp. 478–479 do t. 8 (archive.org/details/operaomniainunum08deni: a imagem n432 é a p. 477 e a n433 a p. 480), com o cap. 20 inteiro e o começo do 21; ver outro exemplar (índice do tomo: p. 478).')
# fronteiras conferidas pelo conteúdo (títulos «EXPOSITIO CAPITULI …»); índices a partir de 0
i56 = next(i for i in range(80300, 80368) if 'CUSTdl' in L[i] or re.search(r'QU?INQUAGESIMI\s+SEX', L[i]))
r.update({32: 61996, 56: i56, 57: 80368, 63: 84595, 64: 85699, 65: 86123})
JUSTOS = {12, 13, 21, 31, 32, 33, 56, 57, 63, 64, 65, 66}  # começo conferido: sem folga nesta borda
DUP = range(49468, 49580)  # folha do cap. 12 digitalizada também fora de ordem, no meio do 11
NOTA = {21: 'Falta o começo do capítulo (pp. 478–479 puladas na digitalização).',
        56: 'Só o começo do comentário: a digitalização pula as páginas seguintes (o resto do cap. 56 não está neste exemplar).',
        11: 'Tirada a folha do cap. 12 que a digitalização repete no meio do 11.'}
ks = sorted(r)
por = {}
for n, c in enumerate(ks):
    a, b = r[c], r[ks[n + 1]] if n + 1 < len(ks) else B
    if c == 19:
        b = 54683
    nxt = ks[n + 1] if n + 1 < len(ks) else None
    a2 = a if c in JUSTOS else max(A, a - 90)
    b2 = b if (nxt in JUSTOS or c == 19) else min(B, b + 30)
    corpo = '\n'.join(L[i] for i in range(a2, b2) if not (c == 11 and i in DUP))
    por[c] = [(f'[linhas {a2 + 1}–{b2} de {NOME}' + (f'; {NOTA[c]}' if c in NOTA else '') + ']\n' + corpo,
               'o capítulo (pelo título de página e pelas citações)' + (f'. {NOTA[c]}' if c in NOTA else ''))]
    d = T.medir('\n'.join(L[a:b]), c)
    print(c, a, b - a, d, '' if d[0] == c else '!!', end='; ')
T.gravar('dionisio-enarratio-in-isaiam', 'Dionísio Cartuxo (1402–1471)', 'Enarratio in Isaiam prophetam', por,
         'Opera omnia, t. 8, Montreuil, 1899', 'https://archive.org/details/operaomniainunum08deni',
         'OCR sem correção. Corte pelos títulos de página e pelos trigramas da Vulgata, com folga (o começo do capítulo pode estar na página anterior).')
T.extras()
