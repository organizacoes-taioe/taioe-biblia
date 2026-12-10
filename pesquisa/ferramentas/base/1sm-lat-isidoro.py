"""Santo Isidoro de Sevilha, Quaestiones in Vetus Testamentum, «In Regum primum» (PL 83, 391–), por capítulo de I Samuel.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-lat-isidoro.py

Texto 21433 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.IsiHis.QuInVeT; o mesmo de Josué/Juízes, cache de Juízes). O «IN REGUM PRIMUM» tem 21 «caput» alegóricos próprios (I–XVIII por programação dinâmica com faixas de capítulo
lidas nos títulos; XIX = Amalec, 1 Sm 30; XX = a pitonisa, 28; XXI = a morte de Saul, 31). Aproximado (±6 linhas) nas fronteiras. Os 21 caput coincidem com os 19 do Pseudo-Beda (que depende dele).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1sm-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://mlat.uzh.ch/browser/cps_2.IsiHis.QuInVeT'
GRUPO = 'lat-isidoro'
L = C.cc_linhas(21433)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+IN REGUM PRIMUM\.', l))
a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+IN REGUM SECUNDUM', l))
capi = [i for i in range(a0, a1) if re.match(r'^\s+CAPUT ', L[i])]
assert len(capi) == 21, len(capi)
FX = [(1, 2), (2, 2), (4, 6), (7, 7), (9, 10), (14, 14), (15, 15), (15, 16), (16, 16), (17, 18), (18, 18), (18, 19), (19, 19), (19, 20), (21, 21), (21, 22), (24, 24), (26, 26)]
lim = [(a0, 1, 1)] + [(i, *FX[k]) for k, i in enumerate(capi[:18])]
cadeia, blocos, n_ref = G.cortar_por_lema(C, L, a0, capi[18], N=31, limites=lim, usar_kw=True)
por = G.por_capitulo(blocos, cadeia)
por[30] = (capi[18], capi[19])
por[28] = (capi[19], capi[20])
por[31] = (capi[20], a1)
rom = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII', 'XIV', 'XV', 'XVI', 'XVII', 'XVIII', 'XIX', 'XX', 'XXI']
rot = {i: f'caput {r}' for i, r in zip(capi, rom)}
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Isidoro, Quaestiones in Vetus Testamentum, In Regum primum: nenhum trecho próprio sobre 1 Sm {cap}.')
        continue
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    rots = [t for i, t in rot.items() if a - 3 <= i < b - 3]
    campos = {
        'Autor': 'Santo Isidoro de Sevilha (c. 560–636)',
        'Obra': 'Quaestiones in Vetus Testamentum, In Regum primum (21 caput)',
        'Passagem': f'1 Sm {cap}; ' + (rots[0] + (' a ' + rots[-1] if len(rots) > 1 else '') if rots else 'continuação de caput'),
        'Edição': C.edicao_pl(83, corpo),
        'Fonte': URL,
        'Cobre': 'a exposição alegórica ao capítulo; aproximado (conferir na fonte), ±6 linhas nas fronteiras',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'isidoro-quaestiones-in-regum-primum', 'Santo Isidoro, Quaestiones in Vetus Testamentum, In Regum primum', campos, corpo,
             'Os «caput» de Isidoro seguem a história, mas não coincidem com os capítulos bíblicos. Corte aproximado por 4-gramas da Nova Vulgata e palavras-chave; o texto traz as numerações internas de parágrafo e as notas de Migne. Texto da PL revisto no Corpus Corporum.')
    print('1 Sm', cap, a, b, rots[:1], rots[-1:])
C.gravar_extras(GRUPO)
C.finalizar()
