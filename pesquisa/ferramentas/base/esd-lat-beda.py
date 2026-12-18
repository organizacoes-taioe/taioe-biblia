"""Beda, Allegorica expositio in Esdram et Nehemiam (PL 91, 807–924; «In Ezram et Neemiam»), por capítulo de Esdras.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/esd-lat-beda.py

Texto 8457 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.Beda.AlExInE). Três livros; L. I–II (praefatio, «CAPUT PRIMUM»–«CAPUT XIV») comentam Esd 1–10; L. III (CAPUT XV–XXXVII) é Neemias (fora).
Os «capita» de Beda não coincidem com os capítulos bíblicos (ele divide a seu modo): mapa fixo abaixo, conferido pelo título de cada caput e pelo lema (4-gramas da NV);
onde um caput cobre dois capítulos (IV: Esd 3,8–4,5; XIII: Esd 9,6–10,x) o corte é por programação dinâmica (aproximado).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'esd-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

IDNO = 8457
URL = 'https://mlat.uzh.ch/browser/cps_2.Beda.AlExInE'
GRUPO = 'lat-beda'
L = C.cc_linhas(IDNO)
cab = [i for i, l in enumerate(L) if re.match(r'^\s*CAPUT ', l)]
fim = next(i for i, l in enumerate(L) if re.match(r'^\s*LIBER TERTIUS', l))
assert L[cab[0]].split()[1].startswith('PRIM') and C.romano(L[cab[13]].split()[1].rstrip('.')) == 14 and L[cab[14]].find('XV') >= 0, [L[i][:20] for i in cab[:15]]
blocos = [(cab[k], cab[k + 1] if k + 1 < 14 else fim) for k in range(14)]   # caput I..XIV
MAPA = {1: (1, 1), 2: (2, 2), 3: (3, 3), 4: (3, 4), 5: (4, 4), 6: (5, 5), 7: (6, 6), 8: (6, 6), 9: (7, 7), 10: (8, 8), 11: (8, 8), 12: (9, 9), 13: (9, 10), 14: (10, 10)}
pedacos = {c: [] for c in C.CAPS}   # cap -> [(rotulo, a, b)]
ini_prefacio = next(i for i, l in enumerate(L) if re.match(r'^\s*PRAEFATIO', l))
pedacos[1].append(('Praefatio e proêmio do Liber primus', ini_prefacio, cab[0]))
for k, (a, b) in enumerate(blocos, 1):
    lo, hi = MAPA[k]
    if lo == hi:
        pedacos[lo].append((f'Caput {k}', a, b))
    else:
        sub = G.dividir_n(C, L, a, b, lo, hi)
        for c in range(lo, hi + 1):
            if c in sub:
                pedacos[c].append((f'Caput {k} (parte; corte aproximado)', sub[c][0], sub[c][1]))
for cap in C.CAPS:
    ps = pedacos[cap]
    if not ps:
        C.ausente(cap, GRUPO, f'Beda, In Ezram et Neemiam: nenhum trecho atribuído a Esd {cap}.')
        continue
    corpo = '\n\n[…]\n\n'.join(C.cortar(L, a, b) for _, a, b in ps)
    rot = '; '.join(r for r, _, _ in ps)
    campos = {
        'Autor': 'Beda, o Venerável (c. 673–735)',
        'Obra': 'Allegorica expositio in Esdram et Nehemiam («In Ezram et Neemiam», CPL 1566), L. I–II',
        'Passagem': f'Esd {cap} (Beda: {rot})',
        'Edição': C.edicao_pl(91, corpo),
        'Fonte': URL,
        'Cobre': 'o comentário alegórico de Beda ao capítulo, inteiro; os «capita» são de Beda (L. I: caput 1–5; L. II: 6–14), não os bíblicos',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Beda divide o livro em capita próprios, com sumário no começo de cada um; em Esd 3 e 4, e em 9 e 10, um mesmo caput de Beda cobre dois capítulos bíblicos e o corte é aproximado. '
            'Texto da PL revisto no Corpus Corporum; o Corpus numera os capita de Neemias seguidos (XV–XXXVII), aqui fora.')
    C.gravar(cap, 'beda-in-ezram-et-neemiam', 'Beda, Allegorica expositio in Esdram et Nehemiam', campos, corpo, nota)
    print(f'Esd {cap}: {rot}; {sum(b - a for _, a, b in ps)} linhas')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'esd-lat-beda.py', 'Beda, In Ezram et Neemiam (PL 91, Corpus 8457)', ['beda-in-ezram-et-neemiam'],
            'capita de Beda não coincidem com os capítulos: Esd 3/4 e 9/10 cortados por DP (aproximado); Esd 8 só com 245 linhas')
