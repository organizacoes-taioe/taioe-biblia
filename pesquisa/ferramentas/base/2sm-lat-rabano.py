"""Rábano Mauro, Commentaria in libros Regum (= «Commentariorum in libros IV Regum», PL 109, 9–280), Livro II (= II Samuel), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-lat-rabano.py

Texto 8905 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RabMau.CoInLiR3). O «IN LIBRUM II» tem 24 «CAPUT» que seguem os capítulos de 2 Sm um a um (Rábano XVI e XVII continuam a revolta de Absalão: o XVI vai
com 2 Sm 16 e o XVII com 2 Sm 17). Corte exato pelos «CAPUT», sem programação dinâmica; começa em «IN LIBRUM II.» e termina em «IN LIBRUM III.».
Rábano é compilação (Beda, Isidoro, Agostinho, Jerônimo, Josefo; marcas «(Ex Isidoro.)» ficam no texto).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2sm-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://mlat.uzh.ch/browser/cps_2.RabMau.CoInLiR3'
GRUPO = 'lat-rabano'
L = C.cc_linhas(8905)
ini = next(i for i, l in enumerate(L) if re.match(r'^\s+IN LIBRUM II\.', l))
fim = next(i for i, l in enumerate(L) if i > ini and re.match(r'^\s+IN LIBRUM III\.', l))
caps = [i for i, l in enumerate(L) if ini < i < fim and re.match(r'^\s+CAPUT ', l)]
assert len(caps) == 24, len(caps)
bounds = caps + [fim]
por = {k: (a, b) for k, (a, b) in enumerate(zip(bounds, bounds[1:]), 1)}
por[1] = (ini, por[1][1])
for cap in C.CAPS:
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Rábano Mauro (c. 780–856)',
        'Obra': 'Commentaria in libros Regum (Commentariorum in libros IV Regum), Livro II',
        'Passagem': f'2 Sm {cap} (caput {cap} do L. II de Rábano)',
        'Edição': C.edicao_pl(109, corpo),
        'Fonte': URL,
        'Cobre': 'o comentário ao capítulo, inteiro (corte exato pelo «CAPUT» de Rábano)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Compilação alegórica de Rábano (marcas «(Ex Isidoro.)», «(Ex Beda.)» e notas «(CAP. N.)» de Migne ficam no texto). '
            'Rábano segue Beda e Isidoro de perto; por isso este texto repete o que está nos outros. Texto da PL revisto no Corpus Corporum, com colunas «[col. …]».')
    C.gravar(cap, 'rabano-commentaria-in-libros-regum-l2', 'Rábano Mauro, Commentaria in libros Regum (Livro II)', campos, corpo, nota)
    print(f'2 Sm {cap:2d}: linhas {a}-{b} ({b - a})')
C.gravar_extras(GRUPO)
C.finalizar()
