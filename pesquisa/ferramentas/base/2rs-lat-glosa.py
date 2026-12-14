"""Glossa ordinária (Anselmo de Laon e escola; edição PL 113, atribuída a Walafrido Estrabão), Liber IV Regum (= 2 Reis), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2rs-lat-glosa.py

Texto 8955 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.WalStr.LiIvRe; PL 113). 25 «CAPUT» (numeração da Vulgata = NV, menos hebr. 12,1 = Vg 11,21). Glosas «VERS. n.-- lema. glosa». Corte exato pelos «CAPUT».
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2reis_comum as C
URL = 'https://mlat.uzh.ch/browser/cps_2.WalStr.LiIvRe'
GRUPO = 'lat-glosa'
L = C.cc_linhas(8955)
ini = [i for i, l in enumerate(L) if re.match(r'^\s+CAPUT ', l)]
assert len(ini) == 25, len(ini)
fins = ini[1:] + [len(L)]
seg = {k: (a, b) for k, (a, b) in enumerate(zip(ini, fins), 1)}
seg[1] = (0, seg[1][1])
for cap in C.CAPS:
    a, b = seg[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Glossa ordinária, atribuída a Walafrido Estrabão (c. 808–849); no Corpus, «Anselmus Laudunensis et schola» (séc. XII)',
        'Obra': 'Glossa ordinaria, Liber IV Regum',
        'Passagem': f'2 Rs {cap} (CAPUT {cap}; versículos pela numeração da Vulgata)',
        'Edição': C.edicao_pl(113, corpo),
        'Fonte': URL,
        'Cobre': 'as glosas ao capítulo, inteiras (versículo a versículo); corte exato pelo «CAPUT»',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Compilação marginal e interlinear: quase toda a glosa vem de Rábano Mauro, Beda, Jerônimo, Agostinho e Gregório. Atribuição a Walafrido: tradicional, não segura '
            '(a Glossa completa é do séc. XII). Os números de versículo são os da Vulgata (hebr. 12,1 = Vg 11,21; hebr. 12,2-22 = Vg 12,1-21). Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'glossa-ordinaria-liber-iv-regum', 'Glossa ordinária, Liber IV Regum', campos, corpo, nota)
    print(f'2 Rs {cap}: {b - a} linhas')
C.gravar_extras(GRUPO)
C.finalizar()
