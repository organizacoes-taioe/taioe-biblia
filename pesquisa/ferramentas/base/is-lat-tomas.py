"""Santo Tomás de Aquino, Expositio super Isaiam ad litteram, com as collationes (Corpus Thomisticum, cis00–cis50), por capítulo.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/is-lat-tomas.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('is-lat-comum')
C = T.C
por, pag = {}, {}
for n in ('01a', '01b', '34', '40', '50'):
    p = C.baixar(f'https://www.corpusthomisticum.org/cis{n}.html', f'tomas_cis{n}.html', minimo=2000, timeout=60)
    t = C.ler(p, enc='iso-8859-1')
    k = t.rfind('<DIV CLASS="centro">')  # pé da página (navegação)
    t = t[:k] if k > 0 else t
    partes = re.split(r'<DIV CLASS="C">\s*(Caput\s+\d+|Prooemium|Prologus)\s*</DIV>', t)
    blocos = [(partes[k], partes[k + 1]) for k in range(1, len(partes), 2)]
    if n == '01a':
        i = t.find('<P TITLE="Super Is., pr')
        blocos = [('Prooemium', t[i:].split('<DIV CLASS="C">')[0])] + blocos
    for cab, corpo in blocos:
        m = re.search(r'\d+', cab)
        cap = int(m.group(0)) if m else 1
        corpo = re.sub(r'<SCRIPT.*?</SCRIPT>', '', corpo, flags=re.S | re.I)
        corpo = re.sub(r'<A NAME="(\d+)"><SPAN CLASS="ref">\[\d+\] Super Is[^<]*</SPAN></A>', r'[\1] ', corpo)
        corpo = re.sub(r'<DIV CLASS="D">(.*?)</DIV>', r'\n\n\1\n\n', corpo, flags=re.S)
        corpo = re.sub(r'<P[^>]*>', '\n\n', corpo)
        corpo = re.sub(r'</?I>', '_', corpo)
        corpo = html.unescape(re.sub(r'<[^>]+>', '', corpo)).replace('\r', '')
        corpo = re.sub(r'[ \t]*\n[ \t]*', '\n', corpo).strip()
        if len(corpo) > 50 and corpo not in [x for x, _ in por.get(cap, [])]:
            por.setdefault(cap, []).append((corpo, 'o capítulo (exposição literal; as collationes vêm no meio, quando há)'))
            pag[cap] = n
print('faltam', sorted(set(range(1, 67)) - set(por)))
T.gravar('tomas-expositio-super-isaiam', 'Santo Tomás de Aquino (1225–1274)', 'Expositio super Isaiam ad litteram', por,
         'ed. Leonina, t. 28, Roma 1974 (Corpus Thomisticum; texto de R. Busa revisto por E. Alarcón)', 'https://www.corpusthomisticum.org/cis00.html',
         'Cortado pelos títulos «Caput N» do Corpus Thomisticum. [nnnnn] = número de parágrafo; _x_ = itálico (citação). Páginas: cis01b (1–33), cis34, cis40, cis50.')
