"""Angelômo de Luxeuil, Enarrationes in libros Regum, «In librum tertium» (= 1 Reis; PL 115), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1rs-lat-angelomo.py

Texto 9034 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.AngLux.EnInLiR). O L. III tem 19 títulos «CAPUT» (faltam XI, XII e XV: o texto do Corpus os engole no X e no XIV), com a numeração da Vulgata (= NV, menos o 4/5).
Corte: pelos «CAPUT»; programação dinâmica (4-gramas da Nova Vulgata + palavras-chave) dentro do «CAPUT IV» (1 Rs 4 / 5), do X (10–12) e do XIV (14–15). Começa na «PRAEFATIO» do livro III (vai com 1 Rs 1) e termina em «IN LIBRUM QUARTUM».
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1rs-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
G.corrigir_kw(C)

URL = 'https://mlat.uzh.ch/browser/cps_2.AngLux.EnInLiR'
GRUPO = 'lat-angelomo'
L = C.cc_linhas(9034)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+IN LIBRUM TERTIUM\.', l))
a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+IN LIBRUM QUARTUM', l))
capi = [(i, C.romano('I' if m.group(1) == 'PRIMUM' else m.group(1))) for i in range(a0, a1) for m in [re.match(r'^\s+CAPUT (\w+)\.', L[i])] if m]
assert len(capi) == 19, len(capi)
fins = [i for i, n in capi[1:]] + [a1]
seg = {n: (i, f) for (i, n), f in zip(capi, fins)}
por = {n: seg[n] for n in seg if n not in (4, 5, 10, 14)}
# caput IV (Vg 4) e V (Vg 5 = hebr. 5,15-32): o IV leva também hebr. 5,1-14 (= Vg 4,21-34)
cut = G.dividir(C, L, seg[4][0], seg[4][1], 4, 5)
if cut > seg[4][0]:
    por[4] = (seg[4][0], cut)
por[5] = (cut, seg[5][1])
cut = G.dividir(C, L, seg[10][0], seg[10][1], 10, 11)
c2 = G.dividir(C, L, cut, seg[10][1], 11, 12) if cut < seg[10][1] else seg[10][1]
for n, (x, y) in ((10, (seg[10][0], cut)), (11, (cut, c2)), (12, (c2, seg[10][1]))):
    if y > x:
        por[n] = (x, y)
cut = G.dividir(C, L, seg[14][0], seg[14][1], 14, 15)
for n, (x, y) in ((14, (seg[14][0], cut)), (15, (cut, seg[14][1]))):
    if y > x:
        por[n] = (x, y)
por[1] = (a0, por[1][1])
rot = {i: f'caput {n}' for i, n in capi}
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Angelômo de Luxeuil, Enarrationes in libros Regum (L. III): nenhum trecho próprio sobre 1 Rs {cap}.')
        continue
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    rots = [t for i, t in rot.items() if a - 3 <= i < b - 3]
    aprox = cap in (4, 5, 10, 11, 12, 14, 15)
    campos = {
        'Autor': 'Angelômo de Luxeuil (†c. 855–895)',
        'Obra': 'Enarrationes in libros Regum, In librum tertium',
        'Passagem': f'1 Rs {cap}; ' + (rots[0] + (' a ' + rots[-1] if len(rots) > 1 else '') if rots else 'continuação de caput'),
        'Edição': C.edicao_pl(115, corpo),
        'Fonte': URL,
        'Cobre': 'o comentário (literal e alegórico) ao capítulo; ' + ('aproximado (conferir na fonte), ±6 linhas nas fronteiras (o texto do Corpus junta capítulos sob um só «CAPUT»)' if aprox else 'inteiro (corte pelo «CAPUT»)'),
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'angelomo-enarrationes-in-libros-regum-l3', 'Angelômo de Luxeuil, Enarrationes in libros Regum (Livro III)', campos, corpo,
             'Compilação de Padres (Jerônimo, Agostinho, Gregório, Beda, Isidoro, Josefo); o texto da PL tem notas de Migne numeradas. Texto revisto no Corpus Corporum, com colunas «[col. …]». Numeração do livro: Vulgata (hebr. 5,1-14 = Vg 4,21-34).')
    print('1 Rs', cap, a, b, b - a, rots[:1], rots[-1:])
C.gravar_extras(GRUPO)
C.finalizar()
