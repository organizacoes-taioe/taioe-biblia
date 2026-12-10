"""Rábano Mauro, Commentaria in libros Regum (= «Commentariorum in libros IV Regum», PL 109, 9–280), Livro I (= I Samuel), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-lat-rabano.py

Texto 8905 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RabMau.CoInLiR3). O «In librum primum» tem 31 «CAPUT» que seguem os capítulos de 1 Sm um a um (a numeração de Rábano: seu cap. XXIX é a pitonisa
= 1 Sm 28, seu XXVIII é só a repetição da morte de Samuel (1 Sm 25,1 / 28,3); não há trecho próprio de 1 Sm 29 (Aquis, Afec)). Corte exato pelos «CAPUT», sem programação dinâmica; começa em «INCIPIUNT COMMENTARIA IN LIBROS IV REGUM»
(o prólogo e as cartas dedicatórias a Haimo e ao rei Lotário ficam de fora: tratam dos quatro livros) e termina no «CAPUT PRIMUM» do livro II (= 2 Sm). Rábano é compilação (Beda, Isidoro, Agostinho, Jerônimo, Josefo; marcas «(Ex Isidoro.)» ficam no texto).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1sm-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://mlat.uzh.ch/browser/cps_2.RabMau.CoInLiR3'
GRUPO = 'lat-rabano'
L = C.cc_linhas(8905)
ini = next(i for i, l in enumerate(L) if re.search(r'INCIPIUNT COMMENTARIA IN LIBROS IV REGUM', l))
caps = [i for i, l in enumerate(L) if i >= ini and re.match(r'^\s+CAPUT ', l)]
fim = next(i for k, i in enumerate(caps) if k > 0 and re.match(r'^\s+CAPUT PRIMUM', L[i]))
caps = [i for i in caps if i < fim]
assert len(caps) == 31, len(caps)
MAPA = {k: k for k in range(1, 32)}
MAPA[29] = 28   # «De pythonissa»; o XXVIII de Rábano (Samuel morto de novo) vai também a 1 Sm 28
bounds = caps + [fim]
por = {}
for k, (a, b) in enumerate(zip(bounds, bounds[1:]), 1):
    c = MAPA[k]
    por[c] = (por[c][0], b) if c in por else (a, b)
por[1] = (ini, por[1][1])
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Rábano Mauro, Commentaria in libros Regum (L. I): sem caput próprio para 1 Sm {cap} (Aquis e a exclusão de Davi, 1 Sm 29: o comentário passa da pitonisa, caput XXIX, à vitória sobre Amalec, caput XXX).')
        continue
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    ks = [k for k in range(1, 32) if MAPA[k] == cap]
    campos = {
        'Autor': 'Rábano Mauro (c. 780–856)',
        'Obra': 'Commentaria in libros Regum (Commentariorum in libros IV Regum), Livro I',
        'Passagem': f'1 Sm {cap} (caput ' + ' e '.join(str(k) for k in ks) + ' do L. I de Rábano)',
        'Edição': C.edicao_pl(109, corpo),
        'Fonte': URL,
        'Cobre': 'o comentário ao capítulo, inteiro (corte exato pelo «CAPUT» de Rábano)' + ('; o caput XXVIII (repetição da morte de Samuel) e o XXIX (a pitonisa)' if cap == 28 else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Compilação alegórica de Rábano (marcas «(Ex Isidoro.)», «(Ex Beda.)» e notas «(CAP. N.)» de Migne ficam no texto). '
            'Rábano segue Beda e Isidoro de perto; por isso este texto repete o que está nos outros. Texto da PL revisto no Corpus Corporum, com colunas «[col. …]».')
    C.gravar(cap, 'rabano-commentaria-in-libros-regum-l1', 'Rábano Mauro, Commentaria in libros Regum (Livro I)', campos, corpo, nota)
    print(f'1 Sm {cap:2d}: linhas {a}-{b} ({b - a})')
C.gravar_extras(GRUPO)
C.finalizar()
