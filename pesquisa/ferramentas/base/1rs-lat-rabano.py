"""Rábano Mauro, Commentaria in libros Regum (= «Commentariorum in libros IV Regum», PL 109, 9–280), Livro III (= 1 Reis), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1rs-lat-rabano.py

Texto 8905 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RabMau.CoInLiR3). O «IN LIBRUM III.» tem 22 «CAPUT» que seguem a Vulgata (III Regum) até o XIII; o XIV (Sesac, Roboão e Asa) cobre 1 Rs 14–15 (DP); o XV (Jehu, filho de Hanani) = 1 Rs 16; o XVI (Elias
escondido no Carit) e o XVII (a viúva de Sarepta) são ambos 1 Rs 17; do XVIII ao XXII, um a um. Corte pelos «CAPUT»; só o XIV é decidido por programação dinâmica (4-gramas da Nova Vulgata + palavras-chave).
Rábano é compilação (Beda, Isidoro, Agostinho, Jerônimo, Josefo; marcas «(Ex Isidoro.)» ficam no texto).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1rs-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

G.corrigir_kw(C)
URL = 'https://mlat.uzh.ch/browser/cps_2.RabMau.CoInLiR3'
GRUPO = 'lat-rabano'
L = C.cc_linhas(8905)
ini = next(i for i, l in enumerate(L) if re.match(r'^\s+IN LIBRUM III\.', l))
fim = next(i for i, l in enumerate(L) if i > ini and re.match(r'^\s+IN LIBRUM IV\.', l))
caps = [i for i in range(ini, fim) if re.match(r'^\s+CAPUT ', L[i])]
assert len(caps) == 22, len(caps)
bounds = caps + [fim]
seg = {k: (a, b) for k, (a, b) in enumerate(zip(bounds, bounds[1:]), 1)}
seg[1] = (ini, seg[1][1])
por = {c: (seg[c][0], seg[c][1]) for c in range(1, 14)}
por[5] = (seg[4][0], seg[5][1])  # o CAPUT IV de Rábano (Vg 4,21-34 = hebr. 5,1-14) e o V (Hiram) são 1 Rs 5 (NV); Vg 4,1-20 não é comentado
del por[4]
i14, f14 = seg[14]
cad, bl, _ = G.cortar_por_lema(C, L, i14, f14, N=22, limites=[(i14, 14, 15)], usar_kw=True)
sub = G.por_capitulo(bl, cad)
if 14 in sub and 15 in sub:
    cut = sub[14][1]
    por[14], por[15] = (i14, cut), (cut, f14)
else:
    por[14] = (i14, f14)
por[16] = seg[15]
por[17] = (seg[16][0], seg[17][1])
for c in range(18, 23):
    por[c] = seg[c]
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Rábano Mauro, In libros Regum (L. III): nenhum trecho próprio sobre 1 Rs {cap}.')
        continue
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    rots = [re.match(r'\s*(CAPUT \w+)', L[i]).group(1) for i in caps if a - 2 <= i < b - 2]
    campos = {
        'Autor': 'Rábano Mauro (c. 780–856)',
        'Obra': 'Commentaria in libros Regum (Commentariorum in libros IV Regum), Livro III',
        'Passagem': f'1 Rs {cap} (Rábano, L. III, ' + (', '.join(rots) if rots else 'continuação de caput') + ')',
        'Edição': C.edicao_pl(109, corpo),
        'Fonte': URL,
        'Cobre': 'o comentário ao capítulo, inteiro' + ('; os «CAPUT IV» (5,1-14 hebr. = Vg 4,21-34: poder e sabedoria de Salomão) e V (Hiram) juntos' if cap == 5 else '') + ('; aproximado (conferir na fonte), ±6 linhas na fronteira 1 Rs 14/15 (um só «CAPUT XIV» de Rábano)' if cap in (14, 15) else ' (corte exato pelo «CAPUT»)'),
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Compilação alegórica de Rábano (marcas «(Ex Isidoro.)», «(Ex Beda.)» e notas «(CAP. N.)» de Migne ficam no texto). '
            'Rábano segue Beda e Isidoro de perto; por isso este texto repete o que está nos outros. Texto da PL revisto no Corpus Corporum, com colunas «[col. …]».')
    C.gravar(cap, 'rabano-commentaria-in-libros-regum-l3', 'Rábano Mauro, Commentaria in libros Regum (Livro III)', campos, corpo, nota)
    print(f'1 Rs {cap:2d}: linhas {a}-{b} ({b - a})', rots)
C.gravar_extras(GRUPO)
C.finalizar()
