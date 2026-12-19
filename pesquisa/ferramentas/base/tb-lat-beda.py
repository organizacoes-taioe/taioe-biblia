"""Beda, Allegorica interpretatio in Tobiam (PL 91, 923–938), por capítulo de Tobias.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/tb-lat-beda.py

Texto 8460 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.Beda.AlInInT). Comentário corrido por lemas («Et quidem captus erat Tobias…») sem divisão em capítulos:
corte por programação dinâmica (blocos de 6 linhas; 4-gramas da Nova Vulgata + palavras-chave) dentro de janelas fixadas à mão pelos lemas e pelas remissões «(Tob. VII.)», «(Tob. XIII.)» de Migne; aproximado. Beda cita a Vulgata de Jerônimo (numeração própria).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tb-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
IDNO = 8460
URL = 'https://mlat.uzh.ch/browser/cps_2.Beda.AlInInT'
GRUPO = 'lat-beda'
L = C.cc_linhas(IDNO)
# fronteiras seguras: os lemas numerados por Migne [n] e as remissões «(Tob. VII.)», «(Tob. XIII.)» das notas dele (linhas de cc_linhas)
LIM = [(0, 1, 2), (122, 3, 4), (158, 5, 5), (217, 6, 6), (345, 7, 7), (373, 8, 8), (455, 9, 9), (487, 10, 10), (520, 11, 11), (626, 12, 12), (636, 13, 13), (648, 14, 14)]
cad, bl, _ = G.cortar_por_lema(C, L, 0, len(L), N=14, limites=LIM, usar_kw=True)
por = G.por_capitulo(bl, cad)
print({c: v for c, v in sorted(por.items())})
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Beda, Allegorica interpretatio in Tobiam: nenhum trecho atribuído a Tb {cap}.')
        continue
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Beda, o Venerável (c. 673–735)',
        'Obra': 'In librum beati patris Tobiae allegorica expositio (Allegorica interpretatio in Tobiam)',
        'Passagem': f'Tb {cap} (Vulgata de Jerônimo; corte aproximado)',
        'Edição': C.edicao_pl(91, corpo),
        'Fonte': URL,
        'Cobre': 'o comentário alegórico de Beda ao capítulo, por lemas; corte por pontuação (aproximado, conferir); numeração da Vg',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Comentário corrido por lemas da Vulgata, sem divisão em capítulos: o corte é por pontuação (4-gramas da Nova Vulgata e palavras-chave) e pode errar nas fronteiras. '
            'Beda cita a Vulgata de Jerônimo: ' + C.NUMERACAO + ' Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'beda-allegorica-interpretatio-in-tobiam', 'Beda, Allegorica interpretatio in Tobiam', campos, corpo, nota)
    print(f'Tb {cap}: linhas {a}-{b} ({b - a})')
C.gravar_extras(GRUPO)
C.finalizar()
curtas = [c for c in C.CAPS if c in por and por[c][1] - por[c][0] < 15]
G.registrar(C, 'tb-lat-beda.py', 'Beda, Allegorica interpretatio in Tobiam (PL 91, Corpus 8460)', ['beda-allegorica-interpretatio-in-tobiam'],
            'corte por DP (aproximado); curtos (<15 linhas): ' + (', '.join(map(str, curtas)) or 'nenhum'))
