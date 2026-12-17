"""Glossa ordinária (Anselmo de Laon e escola; PL 113), Liber II Paralipomenon (= 2 Crônicas), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2cr-lat-glosa.py

Texto 8965 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.WalStr.LiPaIi; PL 113). 29 «CAPUT» (numeração da Vulgata = NV, salvo 1,18 = Vg 2,1 e 13,23 = Vg 14,1). Corte exato pelos «CAPUT».
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2cronicas_comum as C
URL = 'https://mlat.uzh.ch/browser/cps_2.WalStr.LiPaIi'
GRUPO = 'lat-glosa'
L = C.cc_linhas(8965)
ini = [i for i, l in enumerate(L) if re.match(r'^\s+CAPUT ', l)]
assert len(ini) == 36, len(ini)
fins = ini[1:] + [len(L)]
seg = {k: (a, b) for k, (a, b) in enumerate(zip(ini, fins), 1)}
seg[1] = (0, seg[1][1])
for cap in C.CAPS:
    a, b = seg[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Glossa ordinária, atribuída a Walafrido Estrabão (c. 808–849); no Corpus, «Anselmus Laudunensis et schola» (séc. XII)',
        'Obra': 'Glossa ordinaria, Liber II Paralipomenon',
        'Passagem': f'2 Cr {cap} (CAPUT {cap}; versículos pela numeração da Vulgata)',
        'Edição': C.edicao_pl(113, corpo),
        'Fonte': URL,
        'Cobre': 'as glosas ao capítulo, inteiras (versículo a versículo); corte exato pelo «CAPUT»',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Compilação marginal e interlinear: quase toda a glosa vem de Rábano Mauro, Beda, Jerônimo, Agostinho e Gregório. Atribuição a Walafrido: tradicional, não segura '
            '(a Glossa completa é do séc. XII). Numeração da Vulgata: hebr. 1,18 = Vg 2,1 (hebr. 2,1-17 = Vg 2,2-18) e hebr. 13,23 = Vg 14,1 (hebr. 14,1-14 = Vg 14,2-15). Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'glossa-ordinaria-liber-ii-paralipomenon', 'Glossa ordinária, Liber II Paralipomenon', campos, corpo, nota)
    print(f'2 Cr {cap}: {b - a} linhas')
C.gravar_extras(GRUPO)
C.finalizar()
