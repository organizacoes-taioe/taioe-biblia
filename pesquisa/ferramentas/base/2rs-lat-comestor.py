"""Pedro Comestor, Historia scholastica, «Historia libri IV Regum» (PL 198, ~1394–1430), por capítulo de 2 Reis.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2rs-lat-comestor.py

Texto 11575 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.PetCom.HisSch; o mesmo de 1 Rs). A seção «HISTORIA LIBRI IV REGUM» tem 47 «CAP.» com títulos temáticos (Ocozias, rapto de Elias, o sal de Eliseu, os três reis, o óleo, a sunamita,
Naamã, o machado, a fome em Samaria, Jehu, Atalia e Joás, Ezequias, a inventio do Deuteronômio, Josias, Sedecias, os cercos e a ruína de Jerusalém; o último, «Sedatio contrarietatum», concilia as datas). Corte exato pelos «CAP.»;
cada «CAP.» é posto no(s) capítulo(s) de 2 Rs a que o título se refere (tabela MAPA); um «CAP.» que trata de dois capítulos vai inteiro aos dois. A seção termina em «HISTORIA LIBRI TOBIAE».
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.PetCom.HisSch'
GRUPO = 'lat-comestor'
L = C.cc_linhas(11575)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s*HISTORIA LIBRI IV REGUM', l))
a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s*HISTORIA LIBRI TOBIAE', l))
capi = [(i, L[i].strip()) for i in range(a0, a1) if re.match(r'^\s*CAP\. [IVXL]+\b', L[i])]
assert len(capi) == 47, len(capi)
bounds = [i for i, t in capi] + [a1]
seg = {k: (a, b) for k, (a, b) in enumerate(zip(bounds, bounds[1:]), 1)}
seg[1] = (a0, seg[1][1])
MAPA = {1: [1], 2: [2, 3], 3: [4], 4: [5, 6, 7], 5: [8], 6: [9, 10], 7: [10], 8: [11, 12, 13], 9: [14], 10: [15], 11: [16], 12: [17], 13: [18],
        14: [19, 20], 15: [21, 22, 23, 24], 16: [25], 17: [26], 18: [27], 19: [28, 29], 20: [30, 31], 21: [32, 33, 34], 22: [34, 35, 36], 23: [37, 38],
        24: [39, 40, 42, 47], 25: [40, 41, 42, 43, 44, 45, 46, 47]}
def rot(k):
    return re.match(r'(CAP\. [IVXL]+)', capi[k - 1][1]).group(1)
for cap in C.CAPS:
    ks = MAPA.get(cap)
    if not ks:
        C.ausente(cap, GRUPO, f'Pedro Comestor, Historia libri IV Regum: nenhum trecho próprio sobre 2 Rs {cap}.')
        continue
    corpo = '\n\n[…]\n\n'.join(C.cortar(L, *seg[k]) for k in ks) if ks != list(range(ks[0], ks[-1] + 1)) else C.cortar(L, seg[ks[0]][0], seg[ks[-1]][1])
    campos = {
        'Autor': 'Pedro Comestor (c. 1100–1178)',
        'Obra': 'Historia scholastica, Historia libri IV Regum',
        'Passagem': f'2 Rs {cap}; ' + ', '.join(rot(k) for k in ks),
        'Edição': C.edicao_pl(198, corpo),
        'Fonte': URL,
        'Cobre': 'o relato e as glosas ao capítulo, pelos «CAP.» de Comestor cujo título trata dele (corte exato pelos «CAP.», atribuição pelos títulos; um «CAP.» que trata de dois capítulos vai aos dois)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'comestor-historia-libri-iv-regum', 'Pedro Comestor, Historia scholastica, Historia libri IV Regum', campos, corpo,
             'Reconto histórico com glosas (Josefo, Jerônimo, Agostinho, Beda); os 47 «CAP.» não coincidem com os capítulos bíblicos (a ordem mistura reis de Judá e de Israel). Texto da PL revisto no Corpus Corporum.')
    print('2 Rs', cap, [rot(k) for k in ks])
C.gravar_extras(GRUPO)
C.finalizar()
