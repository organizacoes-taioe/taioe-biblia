"""Pedro Comestor, Historia scholastica, «Historia libri III Regum» (PL 198, 1363–1394), por capítulo de 1 Reis.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1rs-lat-comestor.py

Texto 11575 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.PetCom.HisSch; 2 MB; o mesmo cache de 1–2 Sm). A seção «HISTORIA LIBRI III REGUM» tem 40 «CAP.» (o XXV vem sem ponto) com títulos temáticos
(unção de Salomão, morte de Davi, templo, átrios, dedicação, Rainha de Sabá, divisão do reino, Elias, Nabot…). Corte exato pelos «CAP.»; cada «CAP.» é posto no(s) capítulo(s) de 1 Rs a que o título se refere (tabela MAPA);
um «CAP.» que trata de dois capítulos vai inteiro aos dois.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.PetCom.HisSch'
GRUPO = 'lat-comestor'
L = C.cc_linhas(11575)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s*HISTORIA LIBRI III REGUM', l))
a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s*HISTORIA LIBRI IV REGUM', l))
capi = [(i, L[i].strip()) for i in range(a0, a1) if re.match(r'^\s*CAP\. [IVXL]+\b', L[i])]
assert len(capi) == 40, len(capi)
bounds = [i for i, t in capi] + [a1]
seg = {k: (a, b) for k, (a, b) in enumerate(zip(bounds, bounds[1:]), 1)}
seg[1] = (a0, seg[1][1])
MAPA = {1: [1, 2], 2: [3, 4], 3: [5, 6], 4: [7], 5: [7, 8], 6: [9, 10, 11, 12, 13], 7: list(range(14, 21)) + [22, 23], 8: [21], 9: [24, 25], 10: [25, 26], 11: [27],
        12: [28, 29], 13: [29], 14: [30], 15: [31, 32], 16: [32, 33, 34], 17: [34], 18: [35], 19: [36], 20: [37, 38], 21: [39], 22: [40]}
ROM = lambda n: next(t for i, t in capi if re.match(rf'CAP\. {n}\b', t)) if False else None
def rot(k):
    return re.match(r'(CAP\. [IVXL]+)', capi[k - 1][1]).group(1)
for cap in C.CAPS:
    ks = MAPA.get(cap)
    if not ks:
        C.ausente(cap, GRUPO, f'Pedro Comestor, Historia libri III Regum: nenhum trecho próprio sobre 1 Rs {cap}.')
        continue
    corpo = '\n\n[…]\n\n'.join(C.cortar(L, *seg[k]) for k in ks) if ks != list(range(ks[0], ks[-1] + 1)) else C.cortar(L, seg[ks[0]][0], seg[ks[-1]][1])
    campos = {
        'Autor': 'Pedro Comestor (c. 1100–1178)',
        'Obra': 'Historia scholastica, Historia libri III Regum',
        'Passagem': f'1 Rs {cap}; ' + rot(ks[0]) + (' a ' + rot(ks[-1]) if len(ks) > 1 else ''),
        'Edição': C.edicao_pl(198, corpo),
        'Fonte': URL,
        'Cobre': 'o relato e as glosas ao capítulo, pelos «CAP.» de Comestor cujo título trata dele (corte exato pelos «CAP.», atribuição pelos títulos; um «CAP.» que trata de dois capítulos vai aos dois)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'comestor-historia-libri-iii-regum', 'Pedro Comestor, Historia scholastica, Historia libri III Regum', campos, corpo,
             'Reconto histórico com glosas (Josefo, Jerônimo, Agostinho, Beda); os 40 «CAP.» não coincidem com os capítulos bíblicos (a ordem do templo e dos átrios mistura 1 Rs 6 e 7). Texto da PL revisto no Corpus Corporum.')
    print('1 Rs', cap, [rot(k) for k in ks][:1], [rot(k) for k in ks][-1:])
C.gravar_extras(GRUPO)
C.finalizar()
