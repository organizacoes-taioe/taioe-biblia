"""Cornélio a Lápide, Commentaria in Ieremiam prophetam (Vivès, t. XII, 1866; OCR do archive.org, commentariainscr12lapi).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/jr-lat-lapide.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('jr-lat-comum')
C = T.C
NOME = 'lapide_commentariainscr12lapi_djvu.txt'
C.baixar('https://archive.org/download/commentariainscr12lapi/commentariainscr12lapi_djvu.txt', NOME, minimo=1000000)
L = T.linhas(NOME)
A = next(i for i, l in enumerate(L) if l.strip() == 'CAPUT PRIMUM.')
B = next(i for i in range(49300, 50500) if 'THRENOS' in L[i])
ini = [i for i in range(A, B) if re.match(r'^\W*(?:[nE] )?CAPUT [A-Z]', L[i])]
assert len(ini) == 52, len(ini)
por = {}
for c, i in enumerate(ini, 1):
    fim = ini[c] if c < 52 else B
    por[c] = [(f'[linhas {i + 1}–{fim} de {NOME}]\n' + '\n'.join(L[i:fim]), 'o capítulo inteiro')]
T.gravar('lapide-commentaria-in-jeremiam', 'Cornélio a Lápide (1567–1637)', 'Commentaria in Ieremiam prophetam', por,
         'Paris, Vivès, t. XII, 1866', 'https://archive.org/details/commentariainscr12lapi',
         'OCR sem correção (grego e hebraico ilegíveis). Cortado pelos títulos CAPUT; o «Argumentum» inicial fora. Arquivos longos: ler por lema.', bordas=False)
