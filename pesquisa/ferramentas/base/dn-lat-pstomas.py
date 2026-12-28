"""Pseudo-Tomás (Johannes Michaelis), Expositio in Danielem (Corpus Thomisticum, xda.html), por capítulo.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/dn-lat-pstomas.py"""
import html
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('dn-lat-comum')
C = T.C
p = C.baixar('https://www.corpusthomisticum.org/xda.html', 'pstomas_xda.html', minimo=100000, timeout=60)
t = C.ler(p, enc='iso-8859-1')
k = t.rfind('<DIV CLASS="centro">')
t = t[:k] if k > 0 else t
partes = re.split(r'<DIV CLASS="C">\s*Caput\s+(\d+)\s*</DIV>', t)
blocos = [(int(partes[k]), partes[k + 1]) for k in range(1, len(partes), 2)]
i = partes[0].find('<P TITLE=')
if i >= 0:
    blocos.insert(0, (1, partes[0][i:]))
por = {}
for cap, corpo in blocos:
    corpo = re.sub(r'<SCRIPT.*?</SCRIPT>', '', corpo, flags=re.S | re.I)
    corpo = re.sub(r'<A NAME="(\d+)"><SPAN CLASS="ref">\[\d+\] Johannes[^<]*</SPAN></A>', r'[\1] ', corpo)
    corpo = re.sub(r'<DIV CLASS="[DG]">(.*?)</DIV>', r'\n\n\1\n\n', corpo, flags=re.S)
    corpo = re.sub(r'<P[^>]*>', '\n\n', corpo)
    corpo = re.sub(r'</?I>', '_', corpo)
    corpo = html.unescape(re.sub(r'<[^>]+>', '', corpo)).replace('\r', '')
    corpo = re.sub(r'[ \t]*\n[ \t]*', '\n', corpo).strip()
    por.setdefault(cap, []).append((corpo, 'o capítulo'))
print('faltam', sorted(set(range(1, 15)) - set(por)))
T.gravar('pseudo-tomas-in-danielem', 'Pseudo-Tomás (atribuído no Corpus Thomisticum a Johannes Michaelis)', 'Expositio in Danielem', por,
         'Corpus Thomisticum (texto revisto por E. Alarcón)', 'https://www.corpusthomisticum.org/xda.html',
         'Autoria duvidosa: não é de Santo Tomás (atribuído). [nnnnn] = número de parágrafo; _x_ = itálico (citação).')
