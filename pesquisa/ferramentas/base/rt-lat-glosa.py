"""Glossa ordinária (Anselmo de Laon e escola; edição PL 113, atribuída a Walafrido Estrabão), Liber Ruth, por capítulo de Rute.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-lat-glosa.py

Texto 8968 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.WalStr.LibRut2; PL 113, 531–556). O livro tem quatro «CAPUT» (os mesmos capítulos de Rute), cada um com as glosas
«VERS. n.-- lema. glosa»; a maior parte vem de Rábano, assinalada «(RAB.)» nas notas de Migne. Corte pelos «CAPUT».
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.WalStr.LibRut2'
GRUPO = 'lat-glosa'
L = C.cc_linhas(8968)
ini = [i for i, l in enumerate(L) if re.match(r'^\s+CAPUT ', l)]
assert len(ini) == 4, ini
fins = ini[1:] + [len(L)]
for cap, (a, b) in zip(C.CAPS, zip(ini, fins)):
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Glossa ordinária, atribuída a Walafrido Estrabão (c. 808–849); no Corpus, «Anselmus Laudunensis et schola» (séc. XII)',
        'Obra': 'Glossa ordinaria, Liber Ruth',
        'Passagem': f'Rt {cap} (CAPUT {["I","II","III","IV"][cap-1]})',
        'Edição': C.edicao_pl(113, corpo),
        'Fonte': URL,
        'Cobre': 'as glosas ao capítulo, inteiras (versículo a versículo)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Compilação marginal e interlinear: quase toda a glosa vem de Rábano Mauro («RAB.» nas notas) e de Jerônimo, Agostinho, Beda. Atribuição a Walafrido: tradicional, não seguro (a Glossa ordinária completa é do séc. XII). '
            'Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'glossa-ordinaria-liber-ruth', 'Glossa ordinária, Liber Ruth', campos, corpo, nota)
    print(f'Rt {cap}: {b - a} linhas')
C.gravar_extras(GRUPO)
C.finalizar()
