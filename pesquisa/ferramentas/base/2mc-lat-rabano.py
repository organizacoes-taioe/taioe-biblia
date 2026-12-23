"""Rábano Mauro, Commentaria in libros Machabaeorum (PL 109, 1125–1256), livro II, por capítulo de II Macabeus.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2mc-lat-rabano.py

Texto 8904 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RabMau.CoInLiM; mesmo arquivo do livro I, no cache 1macabeus). «IN LIBRUM SECUNDUM» (linha ~5061 até o fim)
traz 15 «CAPUT» (capítulos da Vulgata, iguais aos nossos). Corte exato pelos «CAPUT». O cap. 1 leva o preâmbulo de «IN LIBRUM SECUNDUM», se houver, e o cap. 2 («Sequitur ut supra») é curto.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2mc-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
IDNO = 8904
URL = C.cc_url(IDNO)
GRUPO = 'lat-rabano'
L = C.cc_linhas(IDNO)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+IN LIBRUM SECUNDUM', l))
ini = [i for i in range(a0, len(L)) if re.match(r'^\s+CAPUT [IVXL]+\b|^\s+CAPUT PRIMUM', L[i])]
assert len(ini) == 15, len(ini)
fins = ini[1:] + [len(L)]
seg = {k: (a, b) for k, (a, b) in enumerate(zip(ini, fins), 1)}
seg[1] = (a0, seg[1][1])
for cap in C.CAPS:
    a, b = seg[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Rábano Mauro (c. 780–856)',
        'Obra': 'Commentaria in libros Machabaeorum, livro II',
        'Passagem': f'2 Mc {cap} (CAPUT {cap}; Vulgata)',
        'Edição': C.edicao_pl(109, corpo),
        'Fonte': URL,
        'Cobre': 'o comentário ao capítulo, inteiro (versículo a versículo, literal e alegórico); corte exato pelos «CAPUT»' + ('; o texto é curto: o comentário remete ao cap. 1 («Sequitur ut supra»)' if cap == 2 else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Comentário principal latino a II Macabeus (c. 840): leitura histórica e alegórica (os sete irmãos e a mãe como figura dos mártires e da Igreja, a oração pelos mortos, Onias e Jeremias); '
            'cita Josefo, Jerônimo, Beda, Agostinho, Gregório. ' + C.NUMERACAO + ' Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'rabano-commentaria-in-libros-machabaeorum-ii', 'Rábano Mauro, Commentaria in libros Machabaeorum (livro II)', campos, corpo, nota)
    print(f'2 Mc {cap}: {b - a} linhas')
C.gravar_extras(GRUPO)
C.finalizar()
curtas = [c for c in C.CAPS if seg[c][1] - seg[c][0] < 40]
G.registrar(C, '2mc-lat-rabano.py', 'Rábano Mauro, Commentaria in libros Machabaeorum, livro II (PL 109, Corpus 8904)', ['rabano-commentaria-in-libros-machabaeorum-ii'],
            'corte exato pelos CAPUT; curtos (<40 linhas): ' + (', '.join(map(str, curtas)) or 'nenhum'))
