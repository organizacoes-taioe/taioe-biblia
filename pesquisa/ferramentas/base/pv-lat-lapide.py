"""Cornélio a Lápide (1567–1637), *Commentaria in Proverbia Salomonis* (Comm. in Sacram Scripturam, t. III, ed. Viviès, Paris), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/pv-lat-lapide.py

OCR do Google Books/archive.org (https://archive.org/details/bub_gb_c_zard4mK88C; cache lapide_t3_djvu.txt). Cada capítulo abre com «CAPUT … / SYNOPSIS CAPITIS»
(31 cabeçalhos, OCR estropiado em alguns: «CAPUT Q» = IV, «VI» = XX, «VICES» = XXI). O cap. 1 inclui o Argumentum, a lista de Commentatores
e os Parallela (l. 65–1384). O fim é o INDEX do volume (l. ~112327). OCR em duas colunas misturadas linha a linha em algumas páginas: conferir.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_sp = importlib.util.spec_from_file_location('H', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pv-lat-comum.py'))
H = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(H)
URL = 'https://archive.org/details/bub_gb_c_zard4mK88C'
GRUPO = 'lat-lapide'
p = C.baixar('https://archive.org/download/bub_gb_c_zard4mK88C/bub_gb_c_zard4mK88C_djvu.txt', 'lapide_t3_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
cab = [i for i, l in enumerate(L) if re.match(r'^\s*CAPUT\s', l)]
assert len(cab) == 31, len(cab)
A0 = next(i for i in range(40, 200) if 'PROVERBIA' in L[i] and 'SALOMONIS' in L[i]) - 4
A1 = next(i for i in range(cab[-1], len(L)) if L[i].strip() == 'INDEX')
print('linhas', A0, A1, cab[:3], cab[-1])
for k, cap in enumerate(C.CAPS):
    a = A0 if cap == 1 else cab[k]
    b = cab[k + 1] if k < 30 else A1
    corpo = H.texto(L, a, b)
    campos = {'Autor': 'Cornélio a Lápide, S.J. (1567–1637)', 'Obra': 'Commentaria in Proverbia Salomonis' + (' (com Argumentum, Commentatores e Parallela)' if cap == 1 else ''),
              'Passagem': f'Pr {cap}, comentário versículo a versículo (Synopsis capitis + comentário)', 'Edição': 'Commentaria in Sacram Scripturam, t. III, ed. Viviès (Paris), 1854; cap. ' + str(cap),
              'Fonte': URL, 'Cobre': 'o capítulo inteiro, com a Synopsis; corte exato pelo cabeçalho CAPUT (cap. 1: começa no título do tomo/Argumentum)',
              'Oriental': 'não', 'Língua': 'la'}
    C.gravar(cap, 'lapide-commentaria-in-proverbia', 'Cornélio a Lápide, Commentaria in Proverbia Salomonis', campos, corpo,
             'OCR razoável do Google Books, com colunas às vezes misturadas e erros de letra («m» por «ni», «s» longo): conferir antes de citar. Lápide cita os Padres e as línguas originais; as notas vêm no corpo. ' + C.NUMERACAO)
    print('Pr', cap, a, b, len(corpo))
C.gravar_extras(GRUPO)
C.finalizar()
H.registrar(C, 'pv-lat-lapide.py', 'Lápide, Commentaria in Proverbia (archive.org bub_gb_c_zard4mK88C)', ['lapide-commentaria-in-proverbia'], 'OCR razoável; corte exato pelos cabeçalhos CAPUT; duas colunas misturadas em alguns pontos')
