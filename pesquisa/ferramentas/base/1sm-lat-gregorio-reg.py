"""(Pseudo-)Gregório Magno, In librum primum Regum expositionum libri VI (PL 79, 17–468; CCSL 144; hoje atribuído a Pedro de Cava, séc. XII), por capítulo de I Samuel (1–16).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-lat-gregorio-reg.py

Texto 21352 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.GreI.CoInLiI; ~27 mil linhas). Seis livros que citam o texto bíblico em trechos («[n]» com nota «(I Reg. N, v)») e o comentam com leitura alegórica e moral;
cobre só 1 Sm 1–16 (termina em 16,13, o Espírito sobre Davi). Corte: programação dinâmica (4-gramas da Nova Vulgata + palavras-chave + notas «(I Reg. N)» de Migne que concordam com o lema), N=16; aproximado nas fronteiras.
Os capítulos 17–31 ficam como ausentes. Grava 1samuel/<ccc>/base/pseudo-gregorio-in-librum-primum-regum.md.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1sm-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://mlat.uzh.ch/browser/cps_2.GreI.CoInLiI'
GRUPO = 'lat-gregorio-reg'
L = C.cc_linhas(21352)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+LIBER PRIMUS', l))
ini = next(i for i, l in enumerate(L) if re.match(r'^\s+Prooemium', l))
# faixas de capítulos por «caput» da obra, lidas no versículo com que cada um abre (a PL numera os capítulos da obra, não os da Bíblia):
# L. I c.1 = 1,1ss; c.3 = 2,1 (cântico de Ana); L. II c.1–3 = leitura do cântico; L. II c.4 = 2,11 (Samuel serve diante de Heli) até 3; L. III c.1 = 3; c.2 = 4,1; c.3 = 5,1;
# c.4 = 6; c.5 = 7,1 (Cariatiarim); L. IV c.1 = 7–8; c.2 = 8; c.3 = 9,1 (Cis, Saul); c.4 = 9; c.5 = 10,1 (a unção); L. V c.1 = 10–11; c.2 = 12,1; c.3 = 13,1; c.4 = 14,1;
# L. VI c.1 = 15,1; c.2 = 15 (Saul); c.3 = 16,1.
def ln(rx, de=0):
    return next(i for i in range(de, len(L)) if re.match(rx, L[i]))
cap_ini = [i for i, l in enumerate(L) if re.match(r'^\s+CAPUT ', l)]
FX = [(1, 1), (1, 1), (2, 2),            # L. I c.1–3
      (2, 2), (2, 2), (2, 2), (2, 3),    # L. II c.1–4
      (3, 3), (4, 4), (5, 5), (6, 6), (7, 7),   # L. III c.1–5
      (7, 8), (8, 8), (9, 9), (9, 9), (10, 10),  # L. IV c.1–5
      (10, 11), (12, 12), (13, 13), (14, 14),    # L. V c.1–4
      (15, 15), (15, 15), (16, 16)]              # L. VI c.1–3
assert len(FX) == len(cap_ini), (len(FX), len(cap_ini))
lim = [(ini, 1, 1)] + [(i, lo, hi) for i, (lo, hi) in zip(cap_ini, FX)]
cadeia, blocos, n_ref = G.cortar_por_lema(C, L, ini, len(L), N=16, ref_re=r'\s*I Reg\.? ([IVXL]+)\b', limites=lim)
print(n_ref, 'notas-âncora;', len(blocos), 'blocos')
por = G.por_capitulo(blocos, cadeia)
rotulos, liv_n = [], 'I'
NUM = {'PRIMUS': 'I', 'SECUNDUS': 'II', 'TERTIUS': 'III', 'QUARTUS': 'IV', 'QUINTUS': 'V', 'SEXTUS': 'VI'}
for i, l in enumerate(L):
    m = re.match(r'^\s+LIBER (\w+)', l)
    if m and m.group(1) in NUM:
        liv_n = NUM[m.group(1)]
    m = re.match(r'^\s+CAPUT (\w+)\.', l)
    if m:
        rotulos.append((i, f'L. {liv_n}, caput ' + ('I' if m.group(1) == 'PRIMUM' else m.group(1))))
narq = 0
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'(Pseudo-)Gregório Magno, In librum primum Regum: não comenta 1 Sm {cap} (a obra termina em 1 Sm 16,13).')
        continue
    a, b = por[cap]
    if cap == 1:
        a = ini
    corpo = C.cortar(L, a, b)
    rots = [t for i, t in rotulos if a - 4 <= i < b - 3]
    campos = {
        'Autor': '(Pseudo-)Gregório Magno (540–604); hoje atribuído a Pedro de Cava (séc. XII)',
        'Obra': 'In librum primum Regum expositionum libri VI',
        'Passagem': f'1 Sm {cap}; ' + (rots[0] + (' a ' + rots[-1] if len(rots) > 1 else '') if rots else 'continuação de caput'),
        'Edição': C.edicao_pl(79, corpo) + '; CCSL 144 (Verbraken)',
        'Fonte': URL,
        'Cobre': 'a exposição ao capítulo (alegórica e moral); aproximado (conferir na fonte), ±6 linhas nas fronteiras',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Atribuição: a PL imprime-o entre as obras de Gregório Magno, mas é obra do séc. XII (Pedro de Cava; ed. crítica de Verbraken, CCSL 144): não é Gregório. '
            'Corte aproximado por 4-gramas da Nova Vulgata, palavras-chave e notas «(I Reg. N)» de Migne; os livros e capítulos da obra não coincidem com os da Bíblia. Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'pseudo-gregorio-in-librum-primum-regum', '(Pseudo-)Gregório Magno, In librum primum Regum expositiones', campos, corpo, nota)
    narq += 1
    print(f'1 Sm {cap:2d}: linhas {a}-{b}', rots[:1], rots[-1:])
print(narq, 'arquivos')
C.gravar_extras(GRUPO)
C.finalizar()
