"""Glossa ordinária (Anselmo de Laon e escola; edição PL 113, atribuída a Walafrido Estrabão), Liber III Regum (= 1 Reis), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1rs-lat-glosa.py

Texto 8954 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.WalStr.LiIiRe2; PL 113). 22 «CAPUT» (numeração da Vulgata: = NV, menos o 4/5). Glosas «VERS. n.-- lema. glosa». Corte pelos «CAPUT»:
o CAPUT IV (Vg 4,21-34 = hebr. 5,1-14; não há glosa a Vg 4,1-20) e o V (Vg 5 = hebr. 5,15-32) vão juntos a 1 Rs 5; 1 Rs 4 fica sem glosa.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1reis_comum as C
URL = 'https://mlat.uzh.ch/browser/cps_2.WalStr.LiIiRe2'
GRUPO = 'lat-glosa'
L = C.cc_linhas(8954)
ini = [i for i, l in enumerate(L) if re.match(r'^\s+CAPUT ', l)]
assert len(ini) == 22, len(ini)
fins = ini[1:] + [len(L)]
seg = {k: (a, b) for k, (a, b) in enumerate(zip(ini, fins), 1)}
seg[1] = (0, seg[1][1])
por = dict(seg)
por[5] = (seg[4][0], seg[5][1])
del por[4]
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Glossa ordinária, Liber III Regum: sem glosa a 1 Rs {cap} (a glosa começa em Vg 4,21 = hebr. 5,1).')
        continue
    a, b = por[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Glossa ordinária, atribuída a Walafrido Estrabão (c. 808–849); no Corpus, «Anselmus Laudunensis et schola» (séc. XII)',
        'Obra': 'Glossa ordinaria, Liber III Regum',
        'Passagem': f'1 Rs {cap} (CAPUT {"IV e V" if cap == 5 else cap}; versículos pela numeração da Vulgata)',
        'Edição': C.edicao_pl(113, corpo),
        'Fonte': URL,
        'Cobre': 'as glosas ao capítulo, inteiras (versículo a versículo)' + ('; juntam-se os CAPUT IV (Vg 4,21-34 = hebr. 5,1-14) e V (Vg 5)' if cap == 5 else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Compilação marginal e interlinear: quase toda a glosa vem de Rábano Mauro, Beda, Jerônimo, Agostinho e Gregório. Atribuição a Walafrido: tradicional, não segura '
            '(a Glossa completa é do séc. XII). Os números de versículo são os da Vulgata (hebr. 5,1-14 = Vg 4,21-34; hebr. 22,43b-53 = Vg 22,44-54). Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'glossa-ordinaria-liber-iii-regum', 'Glossa ordinária, Liber III Regum', campos, corpo, nota)
    print(f'1 Rs {cap}: {b - a} linhas')
C.gravar_extras(GRUPO)
C.finalizar()
