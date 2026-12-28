"""Santo Tomás de Aquino, Catena aurea in Ioannem (cjo*.html) e Super Evangelium Ioannis (cih*.html), Corpus Thomisticum.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/joao-lat-tomas.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('joao-lat-comum')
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


# Catena: títulos «Caput N»
for slug, obra, arqs, nota, url in (
        ('tomas-catena-aurea-in-ioannem', 'Catena aurea in Ioannem', 'cjo01 cjo02 cjo03 cjo05 cjo12',
         'Antologia dos Padres, versículo a versículo: cada excerto traz o nome do autor. [nnnnn] = parágrafo; _x_ = itálico.', 'cjo01'),
        ('tomas-super-ioannem', 'Super Evangelium Ioannis lectura', 'cih00 cih01 cih02 cih03 cih05 cih06 cih07 cih12 cih13 cih18 cih20',
         'Cortado pelos títulos «Caput N» (dentro, por lição). [nnnnn] = parágrafo; _x_ = itálico. O prólogo de Tomás vai no cap. 1.', 'cih00')):
    por = {}
    for n in arqs.split():
        t = ler(n)
        p = re.split(r'<DIV CLASS="C">\s*Caput\s+(\d+)[^<]*</DIV>', t)
        if len(p) == 1:
            corpo = limpar(t[t.find('<DIV CLASS="centro">'):] if '<DIV CLASS="centro">' in t else t[t.find('<BODY'):])
            por.setdefault(1, []).append((corpo, 'prólogo'))
            print(n, 'sem Caput → 1', len(corpo))
            continue
        for k in range(1, len(p), 2):
            por.setdefault(int(p[k]), []).append((limpar(p[k + 1]), 'o capítulo inteiro'))
        print(n, p[1::2])
    print(slug, 'faltam', sorted(set(C.CAPS) - set(por)))
    T.gravar(slug, 'Santo Tomás de Aquino (1225–1274)', obra, por, 'Corpus Thomisticum (texto de R. Busa revisto por E. Alarcón)',
             f'https://www.corpusthomisticum.org/{url}.html', nota)
T.extras()
