"""Angelômo de Luxeuil, Enarrationes in libros Regum, «In librum quartum» (= 2 Reis; PL 115), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2rs-lat-angelomo.py

Texto 9034 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.AngLux.EnInLiR). O L. IV tem 21 títulos «CAPUT» (faltam VIII, X, XXI e XXII: o texto do Corpus os engole no VII, no IX e no XX), numeração da Vulgata (= NV).
Corte: pelos «CAPUT»; programação dinâmica (4-gramas da Nova Vulgata + palavras-chave) dentro do VII (7–8), do IX (9–10) e do XX (20–22). Começa na «PRAEFATIO» do livro IV (vai com 2 Rs 1) e vai ao fim do texto.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2rs-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://mlat.uzh.ch/browser/cps_2.AngLux.EnInLiR'
GRUPO = 'lat-angelomo'
L = C.cc_linhas(9034)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+IN LIBRUM QUARTUM', l))
a1 = len(L)
capi = [(i, C.romano('I' if m.group(1) == 'PRIMUM' else m.group(1))) for i in range(a0, a1) for m in [re.match(r'^\s+CAPUT (\w+)\.?', L[i])] if m]
assert len(capi) == 21, len(capi)
fins = [i for i, n in capi[1:]] + [a1]
seg = {n: (i, f) for (i, n), f in zip(capi, fins)}
por = {n: seg[n] for n in seg if n not in (7, 9, 20)}
for n, (lo, hi) in ((7, (7, 8)), (9, (9, 10)), (20, (20, 22))):
    por.update(G.dividir_n(C, L, seg[n][0], seg[n][1], lo, hi))
por[1] = (a0, por[1][1])
rot = {i: f'caput {n}' for i, n in capi}
aprox = {7, 8, 9, 10, 20, 21, 22}
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Angelômo de Luxeuil, Enarrationes in libros Regum (L. IV): nenhum trecho próprio sobre 2 Rs {cap}.')
        continue
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    rots = [t for i, t in rot.items() if a - 3 <= i < b - 3]
    campos = {
        'Autor': 'Angelômo de Luxeuil (†c. 855–895)',
        'Obra': 'Enarrationes in libros Regum, In librum quartum',
        'Passagem': f'2 Rs {cap}; ' + (rots[0] + (' a ' + rots[-1] if len(rots) > 1 else '') if rots else 'continuação de caput'),
        'Edição': C.edicao_pl(115, corpo),
        'Fonte': URL,
        'Cobre': 'o comentário (literal e alegórico) ao capítulo; ' + ('aproximado (conferir na fonte), ±6 linhas nas fronteiras (o texto do Corpus junta capítulos sob um só «CAPUT»)' if cap in aprox else 'inteiro (corte pelo «CAPUT»)'),
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'angelomo-enarrationes-in-libros-regum-l4', 'Angelômo de Luxeuil, Enarrationes in libros Regum (Livro IV)', campos, corpo,
             'Compilação de Padres (Jerônimo, Agostinho, Gregório, Beda, Isidoro, Josefo); o texto da PL tem notas de Migne numeradas. Texto revisto no Corpus Corporum, com colunas «[col. …]». Numeração do livro: Vulgata (hebr. 12,1 = Vg 11,21).')
    print('2 Rs', cap, a, b, b - a, rots[:1], rots[-1:])
C.gravar_extras(GRUPO)
C.finalizar()
