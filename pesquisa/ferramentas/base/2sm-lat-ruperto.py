"""Ruperto de Deutz, De Trinitate et operibus eius, «In libros Regum» (L. II, caput 20–39; PL 167), por capítulo de II Samuel.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-lat-ruperto.py

Texto 10873 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrOp; o mesmo cache de I Samuel). O L. II do «In libros Regum» tem 39 caput: os 19 primeiros tratam de 2 Sm 16–31 (ver 1sm-lat-ruperto.py) e os 20–39 de 2 Sm
(20–21 o lamento de Davi por Saul = 2 Sm 1; 22 Hebron = 2; 23 Abner = 2–3; 24 Isboset = 4; 25–28 a arca = 6; 29–32 a promessa a Davi = 7; 33 as vitórias = 7–10; 34 Betsabeia = 11–12; 35 a fuga de Absalão = 15–19; 36 Golias e os irmãos = 21;
37–38 os valentes = 23; 39 Urias entre os valentes e o recenseamento = 23–24). Faixas lidas nos títulos (tabela FX); programação dinâmica dentro delas (4-gramas da Nova Vulgata + palavras-chave). Aproximado (±6 linhas).
2 Sm 5, 13, 14, 20 e 22 não têm trecho próprio.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2sm-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrOp'
GRUPO = 'lat-ruperto'
L = C.cc_linhas(10873)
b0 = next(i for i, l in enumerate(L) if re.match(r'^\s+IN LIBROS REGUM LIBER SECUNDUS', l))
c0 = next(i for i, l in enumerate(L) if i > b0 and re.match(r'^\s+IN LIBROS REGUM LIBER TERTIUS', l))
cap2 = [i for i in range(b0, c0) if re.match(r'^\s+CAPUT ', L[i])]
assert len(cap2) == 39, len(cap2)
FX2 = [(1, 1), (1, 1), (2, 2), (2, 3), (4, 4), (6, 6), (6, 6), (6, 6), (6, 6), (7, 7), (7, 7), (7, 7), (7, 7), (7, 10), (11, 12), (15, 19), (21, 21), (23, 23), (23, 23), (23, 24)]
lim2 = [(cap2[19], *FX2[0])] + [(i, *FX2[k]) for k, i in enumerate(cap2[19:])]
cad2, bl2, _ = G.cortar_por_lema(C, L, cap2[19], c0, N=24, limites=lim2, usar_kw=True)
por = {}
for c, (a, b) in G.por_capitulo(bl2, cad2).items():
    por.setdefault(c, []).append(('L. II', a, b))
rot = {}
for i, k in zip(cap2, range(1, 40)):
    rot[i] = f'L. II, caput {k}'
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Ruperto de Deutz, De Trinitate, In libros Regum: nenhum trecho próprio sobre 2 Sm {cap}.')
        continue
    pedacos, rots = [], []
    for tag, a, b in sorted(por[cap], key=lambda x: x[1]):
        pedacos.append(C.cortar(L, a, b))
        rots += [t for i, t in rot.items() if a - 3 <= i < b - 3]
    corpo = '\n\n[…]\n\n'.join(pedacos)
    campos = {
        'Autor': 'Ruperto de Deutz (c. 1075–1129)',
        'Obra': 'De Trinitate et operibus eius, In libros Regum (L. II, caput 20–39)',
        'Passagem': f'2 Sm {cap}; ' + (rots[0] + (' a ' + rots[-1] if len(rots) > 1 else '') if rots else 'continuação de caput'),
        'Edição': C.edicao_pl(167, corpo),
        'Fonte': URL,
        'Cobre': 'a leitura mística (Cristo e a Igreja) do capítulo (caput 20–39 do L. II); aproximado (conferir na fonte), ±6 linhas nas fronteiras',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'ruperto-de-trinitate-in-libros-regum', 'Ruperto de Deutz, De Trinitate et operibus eius, In libros Regum', campos, corpo,
             'Os «caput» de Ruperto seguem a história, mas não coincidem com os capítulos bíblicos (o L. II mistura 1 Sm 16–31 e 2 Sm 1–24; aqui só os caput 20–39). Corte aproximado por 4-gramas da Nova Vulgata, palavras-chave e faixas lidas nos títulos. Texto da PL revisto no Corpus Corporum.')
    print('2 Sm', cap, [(t, a, b) for t, a, b in por[cap]], rots[:1], rots[-1:])
C.gravar_extras(GRUPO)
C.finalizar()
