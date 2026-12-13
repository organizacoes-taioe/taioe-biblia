"""Ruperto de Deutz, De Trinitate et operibus eius, «In libros Regum» L. III (L. III caput 1–32 e L. V caput 1–15; PL 167), por capítulo de 1 Reis.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1rs-lat-ruperto.py

Texto 10873 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrOp; o mesmo cache de 1–2 Sm). O «IN LIBROS REGUM LIBER TERTIUS» tem 32 caput, que vão de 1 Rs 1 a 1 Rs 11 (Ruperto passa então ao «In librum Psalmorum»):
1–4 = 1 Rs 1 (Salomão sucede Davi: Adonias, Natã e Betsabeia); 5 = 1 Rs 2 (Abisag; morte de Adonias); 6–13 = 1 Rs 6 (templo, medidas, pórtico, janelas, andares, oráculo, querubins, sete anos); 14–25 = 1 Rs 7 (casa do bosque do Líbano,
pórticos, casa da filha do Faraó, Hiram, as duas colunas, o mar, os bois, as bases, os vasos); 26–29 = 1 Rs 8 (dedicação: nuvem, oração de Salomão); 30 = 1 Rs 9–10 (Ofir; rainha de Sabá); 31 = 1 Rs 10 (o trono de marfim); 32 = 1 Rs 11 (mulheres estrangeiras).
Capítulos 3–5 (sabedoria, julgamento, Hiram e a madeira), 12–22 de 1 Rs não têm trecho. Faixas lidas nos títulos dos caput; corte exato pelos «CAPUT».
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrOp'
GRUPO = 'lat-ruperto'
L = C.cc_linhas(10873)
b0 = next(i for i, l in enumerate(L) if re.match(r'^\s+IN LIBROS REGUM LIBER TERTIUS', l))
c0 = next(i for i, l in enumerate(L) if i > b0 and re.match(r'^\s+IN LIBRUM PSALMORUM', l))
cap3 = [i for i in range(b0, c0) if re.match(r'^\s+CAPUT\.? ', L[i])]
assert len(cap3) == 32, len(cap3)
bounds = cap3 + [c0]
seg = {k: (a, b) for k, (a, b) in enumerate(zip(bounds, bounds[1:]), 1)}
seg[1] = (b0, seg[1][1])
GR = {1: [[1, 2, 3, 4]], 2: [[5]], 6: [list(range(6, 14))], 7: [list(range(14, 26))], 8: [[26, 27, 28, 29]], 9: [[30]], 10: [[30, 31]], 11: [[32]]}
# L. V (que no Corpus se chama «IN LIBROS REGUM LIBER QUINTUS»): caput 1–15 são 1 Rs 11–21; 16 em diante, 2 Rs (Elias levado ao céu)
v0 = next(i for i, l in enumerate(L) if re.match(r'^\s+IN LIBROS REGUM LIBER QUINTUS', l))
capv = [i for i in range(v0, v0 + 3000) if re.match(r'^\s+CAPUT\.? ', L[i])][:16]
assert len(capv) == 16 and 'Helia' in L[capv[14]] + L[capv[14] + 1] and 'Quid in mysterio' in L[capv[15]] + L[capv[15] + 1], capv
segv = {k: (a, b) for k, (a, b) in enumerate(zip(capv, capv[1:] + [capv[15]]), 1)}
segv[1] = (v0, segv[1][1])
GV = {11: [[1, 2, 3, 4, 5]], 12: [[6]], 17: [[7, 8]], 18: [[9]], 19: [[10, 11, 12, 13], [15]], 21: [[14]]}
for cap in C.CAPS:
    grupos = [('L. III', seg, g) for g in GR.get(cap, [])] + [('L. V', segv, g) for g in GV.get(cap, [])]
    if not grupos:
        C.ausente(cap, GRUPO, f'Ruperto de Deutz, De Trinitate, In libros Regum: nenhum trecho próprio sobre 1 Rs {cap} (L. III cobre 1 Rs 1–2 e 6–11; L. V cobre 11–12, 17–19 e 21).')
        continue
    pedacos, rotulos = [], []
    for liv, sg_, ks in grupos:
        pedacos.append(C.cortar(L, sg_[ks[0]][0], sg_[ks[-1]][1]))
        rotulos.append(f'{liv}, caput {ks[0]}' + (f'–{ks[-1]}' if len(ks) > 1 else ''))
    corpo = '\n\n[…]\n\n'.join(pedacos)
    campos = {
        'Autor': 'Ruperto de Deutz (c. 1075–1129)',
        'Obra': 'De Trinitate et operibus eius, In libros Regum (L. III, caput 1–32 e L. V, caput 1–15)',
        'Passagem': f'1 Rs {cap}; ' + '; '.join(rotulos),
        'Edição': C.edicao_pl(167, corpo),
        'Fonte': URL,
        'Cobre': 'a leitura mística (Cristo e a Igreja) do capítulo (' + '; '.join(rotulos) + '); corte exato pelos «CAPUT», atribuição ao capítulo bíblico pelos títulos' + ('; o L. III caput 30 trata de 1 Rs 9,26-28 e 10,1-13 juntos' if cap in (9, 10) else '') + ('; dois trechos separados por […]' if len(grupos) > 1 else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'ruperto-de-trinitate-in-libros-regum-iii-v', 'Ruperto de Deutz, De Trinitate et operibus eius, In libros Regum (III Reg.)', campos, corpo,
             'Os «caput» de Ruperto seguem a história, não os capítulos da Bíblia. O L. III (32 caput) vai de 1 Rs 1 a 11 e o L. V (15 caput úteis; o Corpus o chama «liber quintus») de 1 Rs 11 a 21; o L. V caput 15 (o manto de Elias sobre Eliseu, 1 Rs 19,19) vem depois do caput 14 (Nabot). Texto da PL revisto no Corpus Corporum, com colunas «[col. …]».')
    print('1 Rs', cap, rotulos)
C.pista(22, GRUPO, 'Ruperto de Deutz, In libros Regum: nenhum caput sobre 1 Rs 22 (Miqueias); o L. V passa de Nabot (1 Rs 21) a Elias levado ao céu (2 Rs 2). Conferir o L. IV («IN LIBROS REGUM LIBER QUARTUS»), se existir no Corpus 10873.')
C.gravar_extras(GRUPO)
C.finalizar()
