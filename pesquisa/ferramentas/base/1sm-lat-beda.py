"""Beda, In primam partem Samuhelis libri IV (Allegorica expositio in Samuelem; PL 91, 499–714; CCSL 119), por capítulo de I Samuel.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-lat-beda.py

Texto 8459 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.Beda.AlExInS). 4 livros (12 + 11 + 10 + 10 «CAPUT» de Beda, que NÃO coincidem com os capítulos bíblicos): cada «caput» tem uma faixa de
capítulos de 1 Sm lida no título (tabela FAIXAS); dentro dela, programação dinâmica (4-gramas da Nova Vulgata + palavras-chave). Aproximado (±6 linhas) nas fronteiras e onde a faixa tem 2 capítulos.
Grava 1samuel/<ccc>/base/beda-in-primam-partem-samuhelis.md.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1sm-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://mlat.uzh.ch/browser/cps_2.Beda.AlExInS'
GRUPO = 'lat-beda'
L = C.cc_linhas(8459)
FAIXAS = [(1, 1), (1, 1), (1, 1), (2, 2), (2, 2), (2, 2), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (6, 7),
          (7, 8), (9, 10), (10, 10), (11, 11), (12, 12), (13, 13), (13, 13), (13, 14), (14, 14), (14, 14), (15, 15),
          (16, 16), (17, 17), (18, 18), (18, 18), (19, 19), (19, 19), (20, 20), (21, 21), (21, 22), (22, 22),
          (23, 23), (23, 23), (24, 24), (25, 25), (26, 26), (27, 27), (28, 28), (29, 29), (30, 30), (31, 31)]
capi = [(i, l.strip()) for i, l in enumerate(L) if re.match(r'^\s+CAPUT ', l)]
assert len(capi) == len(FAIXAS) == 43, len(capi)
lim = [(0, 1, 1)]
liv = [i for i, l in enumerate(L) if re.match(r'^\s+LIBER (SECUNDUS|TERTIUS|QUARTUS)', l)]
for i, (ic, _) in enumerate(capi):
    lim.append((ic, *FAIXAS[i]))
for k, iv in enumerate(liv):
    j = (12, 23, 33)[k]
    lim.append((iv, *FAIXAS[j]))
lim.sort()
cadeia, blocos, n_ref = G.cortar_por_lema(C, L, 0, len(L), N=31, limites=lim, usar_kw=True)
por = G.por_capitulo(blocos, cadeia)
rotulos = []
liv_n = 'I'
for i, l in enumerate(L):
    m = re.match(r'^\s+LIBER (\w+)', l)
    if m:
        liv_n = {'PRIMUS': 'I', 'SECUNDUS': 'II', 'TERTIUS': 'III', 'QUARTUS': 'IV'}[m.group(1)]
    m = re.match(r'^\s+CAPUT (\w+)\.', l)
    if m:
        rotulos.append((i, f'L. {liv_n}, caput ' + ('I' if m.group(1) == 'PRIMUM' else m.group(1))))
narq = 0
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Beda, In primam partem Samuhelis: nenhum trecho sobre 1 Sm {cap}.')
        continue
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    rots = [t for i, t in rotulos if a - 4 <= i < b - 3]
    campos = {
        'Autor': 'Beda, o Venerável (672/3–735)',
        'Obra': 'In primam partem Samuhelis, id est usque ad mortem Saulis, libri IV (Allegorica expositio in Samuelem)',
        'Passagem': f'1 Sm {cap}; ' + (rots[0] + (' a ' + rots[-1] if len(rots) > 1 else '') if rots else 'continuação de caput de Beda'),
        'Edição': C.edicao_pl(91, corpo) + '; CCSL 119 (Hurst)',
        'Fonte': URL,
        'Cobre': 'o comentário (literal e alegórico) ao capítulo; aproximado (conferir na fonte), ±6 linhas nas fronteiras',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte aproximado por 4-gramas da Nova Vulgata, palavras-chave e as faixas de capítulo lidas nos títulos dos 43 «caput» de Beda (que não coincidem com os capítulos bíblicos; o trecho pode abrir ou fechar com o capítulo vizinho). '
            'Texto da PL revisto no Corpus Corporum, com colunas «[col. …]».')
    C.gravar(cap, 'beda-in-primam-partem-samuhelis', 'Beda, In primam partem Samuhelis libri IV', campos, corpo, nota)
    narq += 1
    print(f'1 Sm {cap:2d}: linhas {a}-{b}', rots[:1], rots[-1:])
print(narq, 'arquivos')
C.pista(31, GRUPO, 'Beda, In primam partem Samuhelis termina na morte de Saul (1 Sm 31): a segunda parte (2 Sm) não foi escrita por ele.')
C.gravar_extras(GRUPO)
C.finalizar()
