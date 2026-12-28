"""Santo Tomás de Aquino, Catena aurea in Matthaeum (cmt*.html) e Super Matthaeum (reportationes cma*/cml*, inserções xmt*), Corpus Thomisticum.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mt-lat-tomas.py"""
import html, importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('mt-lat-comum')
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
por = {}
for n in 'cmt01 cmt03 cmt05 cmt10 cmt11 cmt13 cmt17 cmt21 cmt26'.split():
    p = re.split(r'<DIV CLASS="C">\s*Caput\s+(\d+)\s*</DIV>', ler(n))
    for k in range(1, len(p), 2):
        por.setdefault(int(p[k]), []).append((limpar(p[k + 1]), 'a Catena inteira do capítulo'))
print('catena faltam', sorted(set(C.CAPS) - set(por)))
T.gravar('tomas-catena-aurea-in-matthaeum', 'Santo Tomás de Aquino (1225–1274)', 'Catena aurea in Matthaeum', por,
         'Corpus Thomisticum (texto de Marietti/R. Busa revisto por E. Alarcón)', 'https://www.corpusthomisticum.org/cmt01.html',
         'Antologia dos Padres, versículo a versículo: cada excerto traz o nome do autor. [nnnnn] = parágrafo; _x_ = itálico.')

# Lectura: título de cada parte com o capítulo
por, vistos = {}, {}
ARQ = [('cma00', 'Petri de Andria'), ('cma01', 'Petri de Andria'), ('cma03', 'Petri de Andria'), ('cma0500', 'Petri de Andria'), ('cma0510', 'Petri de Andria'),
       ('cma0609', 'Petri de Andria'), ('cml0609', 'Leodegarii Bissuntini'), ('cml0619', 'Leodegarii Bissuntini'), ('cml13', 'Leodegarii Bissuntini'),
       ('cml17', 'Leodegarii Bissuntini'), ('cml21', 'Leodegarii Bissuntini'), ('cml26', 'Leodegarii Bissuntini'),
       ('xmt0511', 'inserções de Pedro de Scala'), ('xmt0523', 'inserções de Pedro de Scala'), ('xmt0616', 'inserções de Pedro de Scala')]
for n, rep in ARQ:
    t = ler(n)
    p = re.split(r'<DIV CLASS="C">\s*Caput\s+(\d+)[^<]*</DIV>', t)
    if len(p) == 1:
        m = re.match(r'[a-z]+(\d\d)', n)
        c = int(m.group(1)) if m and int(m.group(1)) else 1
        corpo = limpar(t[t.find('<DIV CLASS="centro">'):] if '<DIV CLASS="centro">' in t else t[t.find('<BODY'):])
        por.setdefault(c, []).append((f'===== {n}.html, {rep} =====\n\n{corpo}', f'{rep} ({n})'))
        print(n, 'sem título Caput, vai ao', c, len(corpo))
        continue
    for k in range(1, len(p), 2):
        c = int(p[k])
        por.setdefault(c, []).append((f'===== {n}.html, {rep} =====\n\n{limpar(p[k + 1])}', f'{rep} ({n})'))
    print(n, p[1::2])
print('lectura faltam', sorted(set(C.CAPS) - set(por)))
for c in set(C.CAPS) - set(por):
    C.ausente(c, 'lat', 'Santo Tomás, Super Matthaeum: o capítulo não está nas reportationes do Corpus Thomisticum (lacuna).')
T.gravar('tomas-super-matthaeum', 'Santo Tomás de Aquino (1225–1274)', 'Super Evangelium Matthaei lectura', por,
         'Corpus Thomisticum (reportationes de Pedro de Andria e Leodegário de Besançon; inserções de Pedro de Scala)', 'https://www.corpusthomisticum.org/cma00n.html',
         'Há duas reportationes; onde se sobrepõem as duas estão no arquivo, cada bloco marcado. As partes xmt* são inserções de Pedro de Scala, não de Tomás.')
for c in C.CAPS:
    C.pista(c, 'lat', 'Opus imperfectum in Matthaeum (pseudo-Crisóstomo, PG 56; obra incompleta, de memória: conferir se trata este capítulo). Uso: só pista (autor ariano; não vai ao site).')
T.extras()
