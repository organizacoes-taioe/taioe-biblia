"""Santo Tomás de Aquino, In Jeremiam prophetam expositio (Corpus Thomisticum, cph.html; vai até Jr 42), por capítulo.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/jr-lat-tomas.py"""
import html
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('jr-lat-comum')
C = T.C
p = C.baixar('https://www.corpusthomisticum.org/cph.html', 'tomas_cph.html', minimo=100000, timeout=60)
t = C.ler(p, enc='iso-8859-1')
k = t.rfind('<DIV CLASS="centro">')
t = t[:k] if k > 0 else t
partes = re.split(r'<DIV CLASS="C">\s*Caput\s+(\d+)\s*</DIV>', t)
i = partes[0].find('<P TITLE="In Jeremiam, pr')
blocos = [(1, partes[0][i:])] + [(int(partes[k]), partes[k + 1]) for k in range(1, len(partes), 2)]
por = {}
for cap, corpo in blocos:
    corpo = re.sub(r'<SCRIPT.*?</SCRIPT>', '', corpo, flags=re.S | re.I)
    corpo = re.sub(r'<A NAME="(\d+)"><SPAN CLASS="ref">\[\d+\] In Je[^<]*</SPAN></A>', r'[\1] ', corpo)
    corpo = re.sub(r'<DIV CLASS="[DG]">(.*?)</DIV>', r'\n\n\1\n\n', corpo, flags=re.S)
    corpo = re.sub(r'<P[^>]*>', '\n\n', corpo)
    corpo = re.sub(r'</?I>', '_', corpo)
    corpo = html.unescape(re.sub(r'<[^>]+>', '', corpo)).replace('\r', '')
    corpo = re.sub(r'[ \t]*\n[ \t]*', '\n', corpo).strip()
    por.setdefault(cap, []).append((corpo, 'o prólogo e o capítulo' if cap == 1 and not por else 'o capítulo'))
print('faltam', sorted(set(range(1, 43)) - set(por)))
for c in range(43, 53):
    C.ausente(c, 'lat', 'Santo Tomás, In Jeremiam: a exposição para em Jr 42.')
T.gravar('tomas-in-jeremiam', 'Santo Tomás de Aquino (1225–1274)', 'In Jeremiam prophetam expositio', por,
         'Corpus Thomisticum (texto de R. Busa revisto por E. Alarcón)', 'https://www.corpusthomisticum.org/cph.html',
         'Cortado pelos títulos «Caput N». [nnnnn] = número de parágrafo; _x_ = itálico (citação). As Lamentações estão em cth.html (tomas_cth.html no cache).')
T.extras()
