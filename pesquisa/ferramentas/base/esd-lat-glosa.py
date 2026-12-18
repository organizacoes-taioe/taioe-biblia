"""Glossa ordinária (Anselmo de Laon e escola; PL 113), Liber I Esdrae (= Esdras), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/esd-lat-glosa.py

Texto 8951 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.WalStr.LiIEs; PL 113). Dez «CAPUT» (numeração da Vulgata = NV); começa com o prólogo de S. Jerônimo a Esdras e Neemias.
Corte exato pelos «CAPUT» (o prólogo fica no cap. 1). O Liber II Esdrae (Neemias, idno 8962) fica fora.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'esd-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://mlat.uzh.ch/browser/cps_2.WalStr.LiIEs'
GRUPO = 'lat-glosa'
L = C.cc_linhas(8951)
ini = [i for i, l in enumerate(L) if re.match(r'^\s+CAPUT ', l)]
assert len(ini) == 10, len(ini)
fins = ini[1:] + [len(L)]
seg = {k: (a, b) for k, (a, b) in enumerate(zip(ini, fins), 1)}
seg[1] = (0, seg[1][1])
for cap in C.CAPS:
    a, b = seg[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Glossa ordinária, atribuída a Walafrido Estrabão (c. 808–849); no Corpus, «Anselmus Laudunensis et schola» (séc. XII)',
        'Obra': 'Glossa ordinaria, Liber I Esdrae',
        'Passagem': f'Esd {cap} (CAPUT {cap}; versículos pela numeração da Vulgata)' + ('; com o prólogo de S. Jerônimo' if cap == 1 else ''),
        'Edição': C.edicao_pl(113, corpo),
        'Fonte': URL,
        'Cobre': 'as glosas ao capítulo, inteiras (versículo a versículo); corte exato pelo «CAPUT»',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Compilação marginal e interlinear: quase toda a glosa vem de Beda (In Ezram et Neemiam), Rábano, Jerônimo, Agostinho e Gregório. Atribuição a Walafrido: tradicional, não segura '
            '(a Glossa completa é do séc. XII). Numeração da Vulgata (= hebraico em Esdras). Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'glossa-ordinaria-liber-i-esdrae', 'Glossa ordinária, Liber I Esdrae', campos, corpo, nota)
    print(f'Esd {cap}: {b - a} linhas')
C.gravar_extras(GRUPO)
C.finalizar()
curtas = [c for c in C.CAPS if seg[c][1] - seg[c][0] < 40]
G.registrar(C, 'esd-lat-glosa.py', 'Glossa ordinária, Liber I Esdrae (PL 113, Corpus 8951)', ['glossa-ordinaria-liber-i-esdrae'],
            'corte exato; glosas curtas (<40 linhas) em: ' + (', '.join(map(str, curtas)) or 'nenhum'))
