"""Glossa ordinária (Anselmo de Laon e escola; PL 113), Liber Tobiae, por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/tb-lat-glosa.py

Texto 8970 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.WalStr.LibTob2; PL 113). Catorze «CAPUT» (numeração da Vulgata de Jerônimo, mais curta que a NV: versículos de Vg 3,16-23, 6,16-22, 8,4-10 não têm paralelo exato; conferir pelo conteúdo).
Corte exato pelos «CAPUT».
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tb-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://mlat.uzh.ch/browser/cps_2.WalStr.LibTob2'
GRUPO = 'lat-glosa'
L = C.cc_linhas(8970)
ini = [i for i, l in enumerate(L) if re.match(r'^\s+CAPUT ', l)]
assert len(ini) == 14, len(ini)
fins = ini[1:] + [len(L)]
seg = {k: (a, b) for k, (a, b) in enumerate(zip(ini, fins), 1)}
seg[1] = (0, seg[1][1])
for cap in C.CAPS:
    a, b = seg[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Glossa ordinária, atribuída a Walafrido Estrabão (c. 808–849); no Corpus, «Anselmus Laudunensis et schola» (séc. XII)',
        'Obra': 'Glossa ordinaria, Liber Tobiae',
        'Passagem': f'Tb {cap} (CAPUT {cap}; capítulos e versículos da Vulgata)',
        'Edição': C.edicao_pl(113, corpo),
        'Fonte': URL,
        'Cobre': 'as glosas ao capítulo, inteiras (versículo a versículo); corte exato pelo «CAPUT»',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Compilação marginal e interlinear; a glosa de Tobias vem em grande parte da Allegorica interpretatio de Beda (idno 8460), com Jerônimo, Agostinho e Gregório. Atribuição a Walafrido: tradicional, não segura '
            '(a Glossa completa é do séc. XII). Numeração e versículos pela Vulgata de Jerônimo (texto mais curto que a NV/Sinaítico): ' + C.NUMERACAO + ' Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'glossa-ordinaria-liber-tobiae', 'Glossa ordinária, Liber Tobiae', campos, corpo, nota)
    print(f'Tb {cap}: {b - a} linhas')
C.gravar_extras(GRUPO)
C.finalizar()
curtas = [c for c in C.CAPS if seg[c][1] - seg[c][0] < 40]
G.registrar(C, 'tb-lat-glosa.py', 'Glossa ordinária, Liber Tobiae (PL 113, Corpus 8970)', ['glossa-ordinaria-liber-tobiae'],
            'corte exato; glosas curtas (<40 linhas) em: ' + (', '.join(map(str, curtas)) or 'nenhum'))
