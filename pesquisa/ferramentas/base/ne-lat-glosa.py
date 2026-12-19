"""Glossa ordinária (Anselmo de Laon e escola; PL 113), Liber II Esdrae (= Neemias), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ne-lat-glosa.py

Texto 8962 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.WalStr.LibNeh; PL 113). Treze «CAPUT» (numeração da Vulgata; difere da NV só em Vg 4,1-6 = hebr. 3,33-38 e Vg 9,38 = hebr. 10,1: gravado como Vg, avisado na nota).
Corte exato pelos «CAPUT». O Liber I Esdrae (Esdras, idno 8951) é do esd-lat-glosa.py.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ne-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://mlat.uzh.ch/browser/cps_2.WalStr.LibNeh'
GRUPO = 'lat-glosa'
L = C.cc_linhas(8962)
ini = [i for i, l in enumerate(L) if re.match(r'^\s+CAPUT ', l)]
assert len(ini) == 13, len(ini)
fins = ini[1:] + [len(L)]
seg = {k: (a, b) for k, (a, b) in enumerate(zip(ini, fins), 1)}
seg[1] = (0, seg[1][1])
for cap in C.CAPS:
    a, b = seg[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Glossa ordinária, atribuída a Walafrido Estrabão (c. 808–849); no Corpus, «Anselmus Laudunensis et schola» (séc. XII)',
        'Obra': 'Glossa ordinaria, Liber Nehemiae (II Esdrae)',
        'Passagem': f'Ne {cap} (CAPUT {cap}; versículos pela numeração da Vulgata)' + (''),
        'Edição': C.edicao_pl(113, corpo),
        'Fonte': URL,
        'Cobre': 'as glosas ao capítulo, inteiras (versículo a versículo); corte exato pelo «CAPUT»',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Compilação marginal e interlinear: quase toda a glosa vem de Beda (In Ezram et Neemiam, L. III), Rábano, Jerônimo, Agostinho e Gregório. Atribuição a Walafrido: tradicional, não segura '
            '(a Glossa completa é do séc. XII). Numeração da Vulgata: o CAPUT IV começa em Vg 4,1 (= hebr. 3,33) e o IX termina em Vg 9,38 (= hebr. 10,1); aqui no capítulo da Vulgata, igual ao NV salvo nesses versículos. Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'glossa-ordinaria-liber-ii-esdrae', 'Glossa ordinária, Liber II Esdrae', campos, corpo, nota)
    print(f'Ne {cap}: {b - a} linhas')
C.gravar_extras(GRUPO)
C.finalizar()
curtas = [c for c in C.CAPS if seg[c][1] - seg[c][0] < 40]
G.registrar(C, 'ne-lat-glosa.py', 'Glossa ordinária, Liber II Esdrae (PL 113, Corpus 8962)', ['glossa-ordinaria-liber-ii-esdrae'],
            'corte exato; glosas curtas (<40 linhas) em: ' + (', '.join(map(str, curtas)) or 'nenhum'))
