"""Rábano Mauro, Commentaria in libros Machabaeorum (PL 109, 1125–1256; só o livro I), por capítulo de I Macabeus.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1mc-lat-rabano.py

Texto 8904 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RabMau.CoInLiM). «IN LIBRUM PRIMUM» traz 16 «CAPUT» (capítulos da Vulgata, iguais aos nossos);
«IN LIBRUM SECUNDUM» (II Mac) fica de fora. Corte exato pelos «CAPUT». O cap. 1 leva também o «Prologus ad Ludovicum regem» e o «Prologus alter».
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1macabeus_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1mc-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
IDNO = 8904
URL = C.cc_url(IDNO)
GRUPO = 'lat-rabano'
L = C.cc_linhas(IDNO)
fim = next(i for i, l in enumerate(L) if re.match(r'^\s+IN LIBRUM SECUNDUM', l))
ini = [i for i, l in enumerate(L[:fim]) if re.match(r'^\s+CAPUT [IVXL]+|^\s+CAPUT PRIMUM', l)]
assert len(ini) == 16, len(ini)
fins = ini[1:] + [fim]
seg = {k: (a, b) for k, (a, b) in enumerate(zip(ini, fins), 1)}
seg[1] = (0, seg[1][1])
for cap in C.CAPS:
    a, b = seg[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Rábano Mauro (c. 780–856)',
        'Obra': 'Commentaria in libros Machabaeorum, livro I',
        'Passagem': f'1 Mc {cap} (CAPUT {cap}; Vulgata)' + (' (com o Prologus ad Ludovicum regem e o Prologus alter)' if cap == 1 else ''),
        'Edição': C.edicao_pl(109, corpo),
        'Fonte': URL,
        'Cobre': 'o comentário ao capítulo, inteiro (versículo a versículo, literal e alegórico); corte exato pelos «CAPUT»',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Comentário principal latino a I Macabeus (c. 840, dedicado a Luís, o Germânico): leitura histórica e alegórica (Judas e os Macabeus como figuras de Cristo e dos mártires); '
            'cita Josefo, Jerônimo, Beda, Agostinho, Gregório. ' + C.NUMERACAO + ' Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'rabano-commentaria-in-libros-machabaeorum-i', 'Rábano Mauro, Commentaria in libros Machabaeorum (livro I)', campos, corpo, nota)
    print(f'1 Mc {cap}: {b - a} linhas')
C.gravar_extras(GRUPO)
C.finalizar()
curtas = [c for c in C.CAPS if seg[c][1] - seg[c][0] < 40]
G.registrar(C, '1mc-lat-rabano.py', 'Rábano Mauro, Commentaria in libros Machabaeorum, livro I (PL 109, Corpus 8904)', ['rabano-commentaria-in-libros-machabaeorum-i'],
            'corte exato pelos CAPUT; curtos (<40 linhas): ' + (', '.join(map(str, curtas)) or 'nenhum'))
