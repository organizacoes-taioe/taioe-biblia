"""Rábano Mauro, Expositio in librum Judith (PL 109, 539–592), por capítulo de Judite.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jdt-lat-rabano.py

Texto 8908 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RabMau.ExInLiJ2). A obra tem 16 «CAPUT» (capítulos da Vulgata de Jerônimo; comentário alegórico
versículo a versículo): corte exato pelos «CAPUT». O cap. 1 leva também a «Epistola dedicatoria ad Judith Augustam» (a imperatriz Judite, esposa de Luís, o Piedoso) e a «Praefatio».
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _judite_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jdt-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
IDNO = 8908
URL = C.cc_url(IDNO)
GRUPO = 'lat-rabano'
L = C.cc_linhas(IDNO)
ini = [i for i, l in enumerate(L) if re.match(r'^\s+CAPUT [IVXL]+|^\s+CAPUT PRIMUM', l)]
assert len(ini) == 16, len(ini)
fins = ini[1:] + [len(L)]
seg = {k: (a, b) for k, (a, b) in enumerate(zip(ini, fins), 1)}
seg[1] = (0, seg[1][1])
for cap in C.CAPS:
    a, b = seg[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Rábano Mauro (c. 780–856)',
        'Obra': 'Expositio in librum Judith',
        'Passagem': f'Jdt {cap} (CAPUT {cap}; Vulgata de Jerônimo)' + (' (com a Epistola dedicatoria ad Judith Augustam e a Praefatio)' if cap == 1 else ''),
        'Edição': C.edicao_pl(109, corpo),
        'Fonte': URL,
        'Cobre': 'o comentário alegórico ao capítulo, inteiro (versículo a versículo); corte exato pelos «CAPUT»',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Comentário principal latino a Judite (c. 834, dedicado à imperatriz Judite): alegoria da Igreja contra o diabo (Holofernes) e da castidade; cita Beda, Jerônimo, Agostinho, Gregório. '
            + C.NUMERACAO + ' Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'rabano-expositio-in-librum-judith', 'Rábano Mauro, Expositio in librum Judith', campos, corpo, nota)
    print(f'Jdt {cap}: {b - a} linhas')
C.gravar_extras(GRUPO)
C.finalizar()
curtas = [c for c in C.CAPS if seg[c][1] - seg[c][0] < 40]
G.registrar(C, 'jdt-lat-rabano.py', 'Rábano Mauro, Expositio in librum Judith (PL 109, Corpus 8908)', ['rabano-expositio-in-librum-judith'],
            'corte exato pelos CAPUT; curtos (<40 linhas): ' + (', '.join(map(str, curtas)) or 'nenhum'))
