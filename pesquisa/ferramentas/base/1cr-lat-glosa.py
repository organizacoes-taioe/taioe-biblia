"""Glossa ordinária (Anselmo de Laon e escola; PL 113), Liber I Paralipomenon (= 1 Crônicas), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1cr-lat-glosa.py

Texto 8964 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.WalStr.LiPaI; PL 113). 29 «CAPUT» (numeração da Vulgata = NV; conferido pelos lemas onde a glosa cita o texto). Corte exato pelos «CAPUT».
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1cronicas_comum as C
URL = 'https://mlat.uzh.ch/browser/cps_2.WalStr.LiPaI'
GRUPO = 'lat-glosa'
L = C.cc_linhas(8964)
ini = [i for i, l in enumerate(L) if re.match(r'^\s+CAPUT ', l)]
assert len(ini) == 29, len(ini)
fins = ini[1:] + [len(L)]
seg = {k: (a, b) for k, (a, b) in enumerate(zip(ini, fins), 1)}
seg[1] = (0, seg[1][1])
for cap in C.CAPS:
    a, b = seg[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Glossa ordinária, atribuída a Walafrido Estrabão (c. 808–849); no Corpus, «Anselmus Laudunensis et schola» (séc. XII)',
        'Obra': 'Glossa ordinaria, Liber I Paralipomenon',
        'Passagem': f'1 Cr {cap} (CAPUT {cap}; versículos pela numeração da Vulgata)',
        'Edição': C.edicao_pl(113, corpo),
        'Fonte': URL,
        'Cobre': 'as glosas ao capítulo, inteiras (versículo a versículo); corte exato pelo «CAPUT»',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Compilação marginal e interlinear: quase toda a glosa vem de Rábano Mauro, Beda, Jerônimo, Agostinho e Gregório. Atribuição a Walafrido: tradicional, não segura '
            '(a Glossa completa é do séc. XII). Numeração da Vulgata: hebr. 5,27-41 = Vg 6,1-15 e hebr. 6,1-66 = Vg 6,16-81 (as glosas ao cap. 6 da Vulgata valem para o cap. 5,27 ss. e o 6 da NV). Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'glossa-ordinaria-liber-i-paralipomenon', 'Glossa ordinária, Liber I Paralipomenon', campos, corpo, nota)
    print(f'1 Cr {cap}: {b - a} linhas')
C.gravar_extras(GRUPO)
C.finalizar()
