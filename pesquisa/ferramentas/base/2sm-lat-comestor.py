"""Pedro Comestor, Historia scholastica, «Historia libri II Regum» (PL 198), por capítulo de II Samuel.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-lat-comestor.py

Texto 11575 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.PetCom.HisSch; 2 MB; o mesmo cache de I Samuel). A seção «HISTORIA LIBRI II REGUM» (23 «CAP.») reconta 2 Sm de modo corrido, com glosas dos Padres e de Josefo.
Corte: cada «CAP.» tem uma faixa de capítulos de 2 Sm lida no título (tabela FX); a programação dinâmica (4-gramas da Nova Vulgata + palavras-chave) decide DENTRO da faixa. Aproximado (±6 linhas).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2sm-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://mlat.uzh.ch/browser/cps_2.PetCom.HisSch'
GRUPO = 'lat-comestor'
L = C.cc_linhas(11575)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s*HISTORIA LIBRI II REGUM', l))
a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s*HISTORIA LIBRI III REGUM', l))
capi = [(i, L[i].strip()) for i in range(a0, a1) if re.match(r'^\s*CAP\. [IVXL]+\.', L[i])]
assert len(capi) == 23, len(capi)
FX = [(1, 1), (2, 2), (2, 3), (3, 3), (3, 3), (4, 5), (5, 5), (5, 5), (6, 6), (7, 8), (9, 10), (11, 12), (13, 13), (13, 14), (15, 16),
      (16, 17), (18, 18), (19, 19), (19, 20), (21, 21), (21, 21), (22, 23), (24, 24)]
lim = [(a0, 1, 1)] + [(i - 3, *FX[k]) for k, (i, t) in enumerate(capi)]
cadeia, blocos, n_ref = G.cortar_por_lema(C, L, a0, a1, N=24, limites=lim, usar_kw=True)
por = G.por_capitulo(blocos, cadeia)
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Pedro Comestor, Historia libri II Regum: nenhum trecho próprio sobre 2 Sm {cap}.')
        continue
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    rots = [t for i, t in capi if a - 4 <= i < b - 3]
    campos = {
        'Autor': 'Pedro Comestor (c. 1100–1178)',
        'Obra': 'Historia scholastica, Historia libri II Regum',
        'Passagem': f'2 Sm {cap}; ' + (re.match(r'(CAP\. [IVXL]+)', rots[0]).group(1) + (' a ' + re.match(r'(CAP\. [IVXL]+)', rots[-1]).group(1) if len(rots) > 1 else '') if rots else 'continuação de capítulo de Comestor'),
        'Edição': C.edicao_pl(198, corpo),
        'Fonte': URL,
        'Cobre': 'o relato e as glosas ao capítulo; aproximado (conferir na fonte), ±6 linhas nas fronteiras',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'comestor-historia-libri-ii-regum', 'Pedro Comestor, Historia scholastica, Historia libri II Regum', campos, corpo,
             'Reconto histórico com glosas (Josefo, Jerônimo, Agostinho, Beda); os 23 «CAP.» não coincidem com os capítulos bíblicos. Corte aproximado por 4-gramas da Nova Vulgata, palavras-chave e faixas lidas nos títulos. Texto da PL revisto no Corpus Corporum.')
    print('2 Sm', cap, a, b, [r[:10] for r in rots[:1]], [r[:10] for r in rots[-1:]])
C.gravar_extras(GRUPO)
C.finalizar()
