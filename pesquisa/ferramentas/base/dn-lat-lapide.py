"""Cornélio a Lápide, Commentaria in Danielem prophetam (Vivès, t. XIII; OCR do archive.org, commentariainscr13lapi).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dn-lat-lapide.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('dn-lat-comum')
C = T.C
NOME = 'lapide_commentariainscr13lapi_djvu.txt'
C.baixar('https://archive.org/download/commentariainscr13lapi/commentariainscr13lapi_djvu.txt', NOME, minimo=1000000)
L = T.linhas(NOME)
B = 40959  # «Argumentum in Osee prophetam», linha 40960
ini = [i for i in range(1000, B) if re.match(r'^\W*(?:[nE] )?CAPUT [A-Z]', L[i])]
assert len(ini) == 14, len(ini)
por = {}
for c, i in enumerate(ini, 1):
    fim = ini[c] if c < 14 else B
    por[c] = [(f'[linhas {i + 1}–{fim} de {NOME}]\n' + '\n'.join(L[i:fim]), 'o capítulo inteiro' + (' (seguem-se os índices de Daniel)' if c == 14 else ''))]
T.gravar('lapide-commentaria-in-danielem', 'Cornélio a Lápide (1567–1637)', 'Commentaria in Danielem prophetam', por,
         'Paris, Vivès, t. XIII', 'https://archive.org/details/commentariainscr13lapi',
         'OCR sem correção (grego e hebraico ilegíveis). Cortado pelos títulos CAPUT; o prólogo fora. Arquivos longos: ler por lema.', bordas=False)
