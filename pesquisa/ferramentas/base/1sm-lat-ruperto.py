"""Ruperto de Deutz, De Trinitate et operibus eius, «In libros Regum» (L. I, 28 «caput», e L. II, caput 1–19; PL 167, 1119–), por capítulo de I Samuel.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-lat-ruperto.py

Texto 10873 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrOp; cache de Juízes). Os «Libros Regum» de Ruperto são os livros I–II do «In libros Regum» (o I tem 28 caput, de 1 Sm 1 a 16;
o II tem 39, dos quais os 19 primeiros tratam de 1 Sm 16–31; os demais, de 2 Sm). Faixas de capítulos lidas nos títulos (tabelas FX1/FX2); programação dinâmica dentro das faixas
(4-gramas da Nova Vulgata + palavras-chave). No L. II os caput 16 (o egípcio, 1 Sm 30), 17 (a pitonisa, 28), 18 (Davi fora da batalha, 29) e 19 (morte de Saul, 31) vão direto, pois a ordem de Ruperto não é a da Bíblia. Aproximado (±6 linhas).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1sm-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrOp'
GRUPO = 'lat-ruperto'
L = C.cc_linhas(10873)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+IN LIBROS REGUM \d*\s*$', l))
b0 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+IN LIBROS REGUM LIBER SECUNDUS', l))
c0 = next(i for i, l in enumerate(L) if i > b0 and re.match(r'^\s+IN LIBROS REGUM LIBER TERTIUS', l))
cap1 = [i for i in range(a0, b0) if re.match(r'^\s+CAPUT ', L[i])]
cap2 = [i for i in range(b0, c0) if re.match(r'^\s+CAPUT ', L[i])]
assert len(cap1) == 28 and len(cap2) == 39, (len(cap1), len(cap2))
FX1 = [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (4, 4), (5, 5), (6, 6), (6, 6), (7, 7), (8, 8),
       (9, 11), (13, 15), (15, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16), (16, 16)]
FX2 = [(16, 17), (16, 16), (17, 17), (17, 17), (17, 17), (17, 18), (18, 19), (18, 23), (19, 24), (19, 26), (22, 24), (21, 27), (25, 25), (25, 25), (25, 26)]
lim1 = [(a0, 1, 1)] + [(i, *FX1[k]) for k, i in enumerate(cap1)]
cad1, bl1, _ = G.cortar_por_lema(C, L, a0, b0, N=16, limites=lim1, usar_kw=True)
lim2 = [(b0, 16, 17)] + [(i, *FX2[k]) for k, i in enumerate(cap2[:15])]
cad2, bl2, _ = G.cortar_por_lema(C, L, b0, cap2[15], N=26, limites=lim2, usar_kw=True, capmin=16)
por = {}
for tag, bl, cad in (('L. I', bl1, cad1), ('L. II', bl2, cad2)):
    for c, (a, b) in G.por_capitulo(bl, cad).items():
        por.setdefault(c, []).append((tag, a, b))
por.setdefault(30, []).append(('L. II', cap2[15], cap2[16]))
por.setdefault(28, []).append(('L. II', cap2[16], cap2[17]))
por.setdefault(29, []).append(('L. II', cap2[17], cap2[18]))
por.setdefault(31, []).append(('L. II', cap2[18], cap2[19]))
rot = {}
for i, k in zip(cap1, range(1, 29)):
    rot[i] = f'L. I, caput {k}'
for i, k in zip(cap2, range(1, 40)):
    rot[i] = f'L. II, caput {k}'
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Ruperto de Deutz, De Trinitate, In libros Regum: nenhum trecho próprio sobre 1 Sm {cap}.')
        continue
    pedacos, rots = [], []
    for tag, a, b in sorted(por[cap], key=lambda x: x[1]):
        pedacos.append(C.cortar(L, a, b))
        rots += [t for i, t in rot.items() if a - 3 <= i < b - 3]
    corpo = '\n\n[…]\n\n'.join(pedacos)
    campos = {
        'Autor': 'Ruperto de Deutz (c. 1075–1129)',
        'Obra': 'De Trinitate et operibus eius, In libros Regum (L. I–II)',
        'Passagem': f'1 Sm {cap}; ' + (rots[0] + (' a ' + rots[-1] if len(rots) > 1 else '') if rots else 'continuação de caput'),
        'Edição': C.edicao_pl(167, corpo),
        'Fonte': URL,
        'Cobre': 'a leitura mística (Cristo e a Igreja) do capítulo; aproximado (conferir na fonte), ±6 linhas nas fronteiras',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'ruperto-de-trinitate-in-libros-regum', 'Ruperto de Deutz, De Trinitate et operibus eius, In libros Regum', campos, corpo,
             'Os «caput» de Ruperto seguem a história, mas não coincidem com os capítulos bíblicos (o L. II mistura 1 Sm 16–31 e 2 Sm 1–24). Corte aproximado por 4-gramas da Nova Vulgata, palavras-chave e faixas lidas nos títulos. Texto da PL revisto no Corpus Corporum.')
    print('1 Sm', cap, [(t, a, b) for t, a, b in por[cap]], rots[:1], rots[-1:])
C.gravar_extras(GRUPO)
C.finalizar()
