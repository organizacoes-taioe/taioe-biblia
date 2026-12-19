"""Beda, Allegorica expositio in Esdram et Nehemiam (PL 91, 807–924; «In Ezram et Neemiam»), L. III = Neemias, por capítulo de Neemias.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ne-lat-beda.py

Texto 8457 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.Beda.AlExInE). L. III (CAPUT XV–XXXVII, numerados seguidos dos de Esdras) comenta Neemias 1–13.
Os «capita» de Beda não coincidem com os capítulos bíblicos: mapa fixo abaixo, conferido pelo título de cada caput e pelo lema (4-gramas da NV); onde um caput cobre dois
capítulos o corte é por programação dinâmica (aproximado). O OCR do Corpus perdeu o cabeçalho de XXXI (aparece como «XXXI.» recuado). Esdras (L. I–II) fica com o esd-lat-beda.py.
Numeração: Beda cita pela Vulgata (Vg 4,1-6 = hebr. 3,33-38; Vg 9,38 = hebr. 10,1): gravado no capítulo da NV.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ne-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

IDNO = 8457
URL = 'https://mlat.uzh.ch/browser/cps_2.Beda.AlExInE'
GRUPO = 'lat-beda'
L = C.cc_linhas(IDNO)
ini3 = next(i for i, l in enumerate(L) if re.match(r'^\s*LIBER TERTIUS', l))
cab = {}
for i in range(ini3, len(L)):
    m = re.match(r'^\s*(?:CAPUT\s+)?([XVI]+)\.\s', L[i])
    if m and C.romano(m.group(1)) not in cab and 15 <= C.romano(m.group(1)) <= 37:
        cab[C.romano(m.group(1))] = i
assert sorted(cab) == list(range(15, 38)), sorted(cab)
ks = sorted(cab)
blocos = {k: (cab[k], cab[k + 1] if k < 37 else len(L)) for k in ks}
MAPA = {15: (1, 1), 16: (2, 2), 17: (2, 2), 18: (3, 3), 19: (4, 4), 20: (4, 4), 21: (5, 5), 22: (5, 5), 23: (6, 6), 24: (6, 7), 25: (7, 7),
        26: (7, 8), 27: (8, 8), 28: (9, 9), 29: (9, 9), 30: (10, 10), 31: (11, 12), 32: (12, 12), 33: (12, 13), 34: (13, 13), 35: (13, 13), 36: (13, 13), 37: (13, 13)}
pedacos = {c: [] for c in C.CAPS}
pedacos[1].append(('Liber III (cabeçalho)', ini3, cab[15]))
for k in ks:
    a, b = blocos[k]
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
        C.ausente(cap, GRUPO, f'Beda, In Ezram et Neemiam L. III: nenhum trecho atribuído a Ne {cap}.')
        continue
    corpo = '\n\n[…]\n\n'.join(C.cortar(L, a, b) for _, a, b in ps)
    rot = '; '.join(r for r, _, _ in ps)
    campos = {
        'Autor': 'Beda, o Venerável (c. 673–735)',
        'Obra': 'Allegorica expositio in Esdram et Nehemiam («In Ezram et Neemiam», CPL 1566), L. III (Neemias)',
        'Passagem': f'Ne {cap} (Beda: {rot})',
        'Edição': C.edicao_pl(91, corpo),
        'Fonte': URL,
        'Cobre': 'o comentário alegórico de Beda ao capítulo; os «capita» são de Beda (L. III: caput XV–XXXVII, numerados em seguida aos de Esdras), não os bíblicos',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Beda divide Neemias em capita próprios, com sumário no começo de cada um; onde um mesmo caput cobre dois capítulos bíblicos (24, 26, 31, 33) o corte é aproximado. '
            'Beda cita pela Vulgata (Vg 4,1-6 = hebr. 3,33-38; Vg 9,38 = 10,1): aqui no capítulo da NV; por isso o começo do caput XIX (Vg 4,1-6) pertence, na NV, a Ne 3,33-38 e está gravado em Ne 4. Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'beda-in-ezram-et-neemiam', 'Beda, Allegorica expositio in Esdram et Nehemiam (L. III)', campos, corpo, nota)
    print(f'Ne {cap}: {rot}; {sum(b - a for _, a, b in ps)} linhas')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'ne-lat-beda.py', 'Beda, In Ezram et Neemiam L. III (PL 91, Corpus 8457)', ['beda-in-ezram-et-neemiam'],
            'capita de Beda não coincidem com os capítulos; Ne 6/7, 7/8, 11/12, 12/13 cortados por DP (aproximado)')
