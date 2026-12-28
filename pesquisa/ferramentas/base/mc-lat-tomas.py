"""Santo Tomás de Aquino, Catena aurea in Marcum (Corpus Thomisticum, cmc*.html), por capítulo.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mc-lat-tomas.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('mc-lat-comum')
C = T.C


def limpar(s):
    s = re.sub(r'<SCRIPT.*?</SCRIPT>', '', s, flags=re.S | re.I)
    s = re.sub(r'<A NAME="(\d+)"><SPAN CLASS="ref">\[\d+\][^<]*</SPAN></A>', r'[\1] ', s)
    s = re.sub(r'<DIV CLASS="(?:D|G)">(.*?)</DIV>', r'\n\n\1\n\n', s, flags=re.S)
    s = re.sub(r'<P[^>]*>', '\n\n', s)
    s = re.sub(r'</?I>', '_', s)
    s = html.unescape(re.sub(r'<[^>]+>', '', s)).replace('\r', '')
    return re.sub(r'\n{3,}', '\n\n', re.sub(r'[ \t]*\n[ \t]*', '\n', s)).strip()


def ler(n):
    t = C.ler(T.achar(f'tomas_{n}.html'), enc='iso-8859-1')
    k = t.rfind('<DIV CLASS="centro">')
    return t[:k] if k > 0 else t


# títulos «Caput N»
por = {}
for n in ('cmc01', 'cmc14'):
    p = re.split(r'<DIV CLASS="C">\s*Caput\s+(\d+)[^<]*</DIV>', ler(n))
    print(n, p[1::2])
    for k in range(1, len(p), 2):
        por.setdefault(int(p[k]), []).append((limpar(p[k + 1]), 'a Catena inteira do capítulo'))
print('faltam', sorted(set(C.CAPS) - set(por)))
T.gravar('tomas-catena-aurea-in-marcum', 'Santo Tomás de Aquino (1225–1274)', 'Catena aurea in Marcum', por,
         'Corpus Thomisticum (texto de R. Busa revisto por E. Alarcón)', 'https://www.corpusthomisticum.org/cmc01.html',
         'Antologia dos Padres, versículo a versículo: cada excerto traz o nome do autor. [nnnnn] = parágrafo; _x_ = itálico.')
T.extras()
