"""Angelômo de Luxeuil, Enarrationes in libros Regum, «In librum secundum» (= II Samuel; PL 115), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-lat-angelomo.py

Texto 9034 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.AngLux.EnInLiR). O L. II tem 23 «CAPUT» (o XIV e o XV vêm num só: «CAPUT XIV et XV») que seguem os capítulos de 2 Sm.
Corte: pelos «CAPUT»; dentro do «XIV et XV», programação dinâmica (4-gramas da Nova Vulgata + palavras-chave). Começa na «PRAEFATIO» do livro II (vai com 2 Sm 1) e termina em «IN LIBRUM TERTIUM».
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2sm-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://mlat.uzh.ch/browser/cps_2.AngLux.EnInLiR'
GRUPO = 'lat-angelomo'
L = C.cc_linhas(9034)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+IN LIBRUM SECUNDUM\.', l))
a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+IN LIBRUM TERTIUM', l))
capi = [(i, C.romano('I' if m.group(1) == 'PRIMUM' else m.group(1))) for i in range(a0, a1) for m in [re.match(r'^\s+CAPUT (\w+)(?: et XV)?\.', L[i])] if m]
assert [n for i, n in capi][:3] == [1, 2, 3], capi[:3]
por = {}
fins = [i for i, n in capi[1:]] + [a1]
for (i, n), f in zip(capi, fins):
    if n != 14:
        por[n] = (i, f)
i14, f14 = next((i, f) for (i, n), f in zip(capi, fins) if n == 14)
cadeia, blocos, n_ref = G.cortar_por_lema(C, L, i14, f14, N=24, limites=[(i14, 14, 15)], usar_kw=True)
sub = G.por_capitulo(blocos, cadeia)
por[14] = sub.get(14, (i14, i14))
por[15] = sub.get(15, (f14, f14))
if 15 in sub and 14 in sub:
    por[14] = (i14, sub[14][1]); por[15] = (sub[14][1], f14)
por[1] = (a0, por[1][1])
rot = {i: f'caput {n}' for i, n in capi}
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Angelômo de Luxeuil, Enarrationes in libros Regum (L. II): nenhum trecho próprio sobre 2 Sm {cap}.')
        continue
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    rots = [t for i, t in rot.items() if a - 3 <= i < b - 3]
    campos = {
        'Autor': 'Angelômo de Luxeuil (†c. 855–895)',
        'Obra': 'Enarrationes in libros Regum, In librum secundum',
        'Passagem': f'2 Sm {cap}; ' + (rots[0] + (' a ' + rots[-1] if len(rots) > 1 else '') if rots else 'continuação de caput'),
        'Edição': C.edicao_pl(115, corpo),
        'Fonte': URL,
        'Cobre': 'o comentário (literal e alegórico) ao capítulo; ' + ('inteiro (corte pelo «CAPUT»)' if cap not in (14, 15) else 'aproximado (conferir na fonte), ±6 linhas nas fronteiras (o «CAPUT XIV et XV» de Angelômo cobre dois capítulos)'),
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'angelomo-enarrationes-in-libros-regum-l2', 'Angelômo de Luxeuil, Enarrationes in libros Regum (Livro II)', campos, corpo,
             'Compilação de Padres (Jerônimo, Agostinho, Gregório, Beda, Isidoro, Josefo); o texto da PL tem notas de Migne numeradas. Texto revisto no Corpus Corporum, com colunas «[col. …]».')
    print('2 Sm', cap, a, b, b - a, rots[:1], rots[-1:])
C.gravar_extras(GRUPO)
C.finalizar()
