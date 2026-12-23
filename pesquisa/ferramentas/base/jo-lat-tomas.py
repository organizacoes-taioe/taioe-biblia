"""Santo Tomás de Aquino, Expositio super Iob ad litteram (Corpus Thomisticum, ed. Leonina 1965), por capítulo de Jó.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jo-lat-tomas.py

Páginas cio00 (prólogo), cio01 (cap. 1–2), cio03, cio15, cio22, cio32, cio38, cio42; cada parágrafo é <P TITLE="Super Iob, cap. N">,
já por capítulo (numeração da Vulgata; o prólogo vai no cap. 1).
"""
import os, re, html, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jo-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
GRUPO = 'lat-b-tomas'
PAGS = ['00', '01', '03', '15', '22', '32', '38', '42']
por = {}
pag_de = {}
for n in PAGS:
    p = C.baixar(f'https://www.corpusthomisticum.org/cio{n}.html', f'tomas_cio{n}.html', minimo=2000)
    t = open(p, encoding='iso-8859-1', errors='replace').read()
    for m in re.finditer(r'<P TITLE="Super Iob, (cap\. (\d+)|pr\.)">(.*?)</P>', t, flags=re.S):
        cap = int(m.group(2)) if m.group(2) else 1
        corpo = m.group(3)
        corpo = re.sub(r'<A NAME="(\d+)"><SPAN CLASS="ref">\[\d+\] Super Iob[^<]*</SPAN></A>', r'[\1]', corpo)
        corpo = re.sub(r'</?I>', '_', corpo)
        corpo = html.unescape(re.sub(r'<[^>]+>', '', corpo)).strip()
        pag_de[cap] = n
        por.setdefault(cap, []).append(((0 if not m.group(2) else 1), corpo))
for n in C.CAPS:
    partes = por.get(n)
    if not partes:
        C.ausente(n, GRUPO, 'Tomás de Aquino, Expositio super Iob: sem texto neste capítulo no Corpus Thomisticum')
        continue
    corpo = '\n\n'.join(c for _, c in partes)
    campos = {'Autor': 'Santo Tomás de Aquino (1225–1274)',
              'Obra': 'Expositio super Iob ad litteram' + (' (com o prólogo)' if n == 1 else ''),
              'Passagem': f'Jó {n} (cap. {n} da expositio, numeração da Vulgata)',
              'Edição': 'ed. Leonina, Roma 1965 (Corpus Thomisticum; texto de R. Busa)',
              'Fonte': f'https://www.corpusthomisticum.org/cio{pag_de[n]}.html',
              'Cobre': 'o capítulo inteiro (exposição literal por lições, versículo a versículo)', 'Oriental': 'não', 'Língua': 'la'}
    C.gravar(n, 'tomas-expositio-super-iob', 'Santo Tomás de Aquino, Expositio super Iob ad litteram', campos, corpo,
             'Corte pelo próprio «Super Iob, cap. N» do Corpus Thomisticum (numeração da Vulgata; conferir 40–41, onde a NV difere). Marcas [nnnnn] = número de parágrafo do Corpus; _x_ = itálico (citação bíblica).')
    print(n, len(corpo))
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'jo-lat-tomas.py', 'Tomás de Aquino, Expositio super Iob ad litteram (Corpus Thomisticum)', ['tomas-expositio-super-iob'], 'corte exato; numeração Vg')
