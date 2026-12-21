"""Glossa ordinária (Anselmo de Laon e escola; PL 113), Liber Judith, por capítulo de Judite.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jdt-lat-glosa.py

Texto 8960 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.WalStr.LibJud4; PL 113). Os «CAPUT» (numeração da Vulgata de Jerônimo, mais curta que a NV).
Corte exato pelos «CAPUT».
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _judite_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jdt-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = C.cc_url(8960)
GRUPO = 'lat-glosa'
L = C.cc_linhas(8960)
ini = [i for i, l in enumerate(L) if re.match(r'^\s+CAPUT ', l)]
print('CAPUT:', len(ini))
assert len(ini) == 16, len(ini)
fins = ini[1:] + [len(L)]
seg = {k: (a, b) for k, (a, b) in enumerate(zip(ini, fins), 1)}
seg[1] = (0, seg[1][1])
for cap in C.CAPS:
    a, b = seg[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Glossa ordinária, atribuída a Walafrido Estrabão (c. 808–849); no Corpus, «Anselmus Laudunensis et schola» (séc. XII)',
        'Obra': 'Glossa ordinaria, Liber Judith',
        'Passagem': f'Jdt {cap} (CAPUT {cap}; capítulos e versículos da Vulgata de Jerônimo)',
        'Edição': C.edicao_pl(113, corpo),
        'Fonte': URL,
        'Cobre': 'as glosas ao capítulo, inteiras (versículo a versículo); corte exato pelo «CAPUT»',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Compilação marginal e interlinear (Beda, Rábano, Jerônimo, Agostinho, Gregório). Atribuição a Walafrido: tradicional, não segura '
            '(a Glossa completa é do séc. XII). ' + C.NUMERACAO + ' Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'glossa-ordinaria-liber-judith', 'Glossa ordinária, Liber Judith', campos, corpo, nota)
    print(f'Jdt {cap}: {b - a} linhas')
C.gravar_extras(GRUPO)
C.finalizar()
curtas = [c for c in C.CAPS if seg[c][1] - seg[c][0] < 40]
G.registrar(C, 'jdt-lat-glosa.py', 'Glossa ordinária, Liber Judith (PL 113, Corpus 8960)', ['glossa-ordinaria-liber-judith'],
            'corte exato; glosas curtas (<40 linhas) em: ' + (', '.join(map(str, curtas)) or 'nenhum'))
