"""Angelômo de Luxeuil, Enarrationes in libros Regum, «In librum primum» (= I Samuel; PL 115, 243–), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-lat-angelomo.py

Texto 9034 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.AngLux.EnInLiR; o cc_id acha o texto: cps_2.AngLux.EnInLiR). O L. I tem «CAPUT» que seguem os capítulos de 1 Sm (faltam no Corpus os títulos IX, X, XXVIII, XXIX e XXX: o texto do VIII cobre 1 Sm 8–10, o do XXVII, 1 Sm 27–30).
Corte: pelos «CAPUT»; dentro do VIII e do XXVII, programação dinâmica (4-gramas da Nova Vulgata + palavras-chave). Começa na «PRAEFATIO» do livro I (vai com 1 Sm 1) e termina em «IN LIBRUM SECUNDUM».
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1sm-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://mlat.uzh.ch/browser/cps_2.AngLux.EnInLiR'
GRUPO = 'lat-angelomo'
L = C.cc_linhas(9034)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+IN LIBRUM PRIMUM\.', l))
a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+IN LIBRUM SECUNDUM', l))
capi = [(i, C.romano('I' if m.group(1) == 'PRIMUM' else m.group(1))) for i in range(a0, a1) for m in [re.match(r'^\s+CAPUT (\w+)\.', L[i])] if m]
assert [n for i, n in capi][:3] == [1, 2, 3], capi[:3]
lim = [(a0, 1, 1)]
for i, n in capi:
    lim.append((i, n, n) if n not in (8, 27) else (i, n, {8: 10, 27: 30}[n]))
cadeia, blocos, n_ref = G.cortar_por_lema(C, L, a0, a1, N=31, limites=lim, usar_kw=True)
por = G.por_capitulo(blocos, cadeia)
por[1] = (a0, por[1][1])
rot = {i: f'caput {n}' for i, n in capi}
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Angelômo de Luxeuil, Enarrationes in libros Regum (L. I): nenhum trecho próprio sobre 1 Sm {cap}.')
        continue
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    rots = [t for i, t in rot.items() if a - 3 <= i < b - 3]
    campos = {
        'Autor': 'Angelômo de Luxeuil (†c. 855–895)',
        'Obra': 'Enarrationes in libros Regum, In librum primum',
        'Passagem': f'1 Sm {cap}; ' + (rots[0] + (' a ' + rots[-1] if len(rots) > 1 else '') if rots else 'continuação de caput'),
        'Edição': C.edicao_pl(115, corpo),
        'Fonte': URL,
        'Cobre': 'o comentário (literal e alegórico) ao capítulo; ' + ('inteiro (corte pelo «CAPUT»)' if cap not in range(8, 11) and cap not in range(27, 31) else 'aproximado (conferir na fonte), ±6 linhas nas fronteiras (o «CAPUT» de Angelômo cobre vários capítulos)'),
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'angelomo-enarrationes-in-libros-regum-l1', 'Angelômo de Luxeuil, Enarrationes in libros Regum (Livro I)', campos, corpo,
             'Compilação de Padres (Jerônimo, Agostinho, Gregório, Beda, Isidoro, Josefo); o texto da PL tem notas de Migne numeradas. Texto revisto no Corpus Corporum, com colunas «[col. …]».')
    print('1 Sm', cap, a, b, b - a, rots[:1], rots[-1:])
C.gravar_extras(GRUPO)
C.finalizar()
