"""Cardeal Caetano (Tomás de Vio, 1469–1534), In librum Iob commentarii (Roma, Blado, 1535), por capítulo de Jó.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jo-lat-caetano.py

OCR do archive.org (https://archive.org/details/bub_gb_U8le5EYU6b0C; cache jo/caetano_job_1535_djvu.txt). Comentário literal «iuxta hebraicam veritatem»
com tradução latina própria (por isso as frases do lema nem sempre batem com a Vulgata). Vai de «CAPVT PRIMVM» (l. 154; o prefácio ao papa e o prólogo entram no cap. 1)
a «RESPONSIO CAIETANI» (l. 15693, apêndice das 16 passagens atacadas pelos parisienses: fora). Corte por blocos de 40 linhas, DP por vocabulário da NV (H.cortar_vocab): aproximado.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2mc-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
_sp2 = importlib.util.spec_from_file_location('H', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jo-lat-comum.py'))
H = importlib.util.module_from_spec(_sp2); _sp2.loader.exec_module(H)
URL = 'https://archive.org/details/bub_gb_U8le5EYU6b0C'
GRUPO = 'lat-b-caetano'
p = C.baixar('https://archive.org/download/bub_gb_U8le5EYU6b0C/bub_gb_U8le5EYU6b0C_djvu.txt', 'caetano_job_1535_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
a0 = next(i for i in range(120, 200) if 'PRIMVM' in L[i])
a1 = next(i for i in range(15500, 15800) if 'RESPCNSIO' in L[i] or 'RESPONSIO CAIETANI' in L[i])
cadeia, blocos = H.cortar_vocab(C, L, a0 - 54, a1, N=42, tam=40)
por = H.por_capitulo(blocos, cadeia)
print('linhas', a0, a1)
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Caetano, In librum Iob: nenhum trecho atribuído a Jó {cap} (OCR ruim; conferir).')
        continue
    a, b = por[cap]
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {'Autor': 'Cardeal Caetano, Tomás de Vio (1469–1534)',
              'Obra': 'Thomae de Vio Caietani In librum Iob commentarii' + (' (com a epístola ao papa e o prólogo)' if cap == 1 else ''),
              'Passagem': f'Jó {cap} (comentário literal sobre o hebraico, com tradução latina própria)', 'Edição': 'Roma, Antonio Blado, 1535 (digitalização Google Books)', 'Fonte': URL,
              'Cobre': 'o comentário literal ao capítulo; APROXIMADO (conferir na fonte): corte por OCR ruim e pelo vocabulário da NV, que a tradução própria de Caetano pouco repete',
              'Oriental': 'não', 'Língua': 'la'}
    C.gravar(cap, 'caetano-in-librum-iob', 'Cardeal Caetano, In librum Iob commentarii', campos, corpo,
             'OCR ruim (tipo do séc. XVI: «s» longo lido como «f», abreviaturas estropiadas): conferir na imagem antes de citar. Caetano segue o hebraico por tradução própria; o corte pode errar capítulos. ' + C.NUMERACAO + {1: ' ATENÇÃO: cobre também Jó 2.', 17: ' Pode cobrir também Jó 18.', 24: ' Pode cobrir também Jó 25.'}.get(cap, ''))
    print('Jó', cap, a, b, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
H.registrar(C, 'jo-lat-caetano.py', 'Caetano, In librum Iob commentarii (Roma 1535, archive.org bub_gb_U8le5EYU6b0C, l. %d–%d)' % (a0, a1), ['caetano-in-librum-iob'], 'OCR ruim; corte por vocabulário/DP (aproximado): caps. 2, 18 e 25 sem trecho próprio (1 contém 1–2; 17 pode conter 18; 24 pode conter 25)')
