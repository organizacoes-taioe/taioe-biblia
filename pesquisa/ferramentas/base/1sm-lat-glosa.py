"""Glossa ordinária (Anselmo de Laon e escola; edição PL 113, atribuída a Walafrido Estrabão), Liber I Regum (= I Samuel), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1sm-lat-glosa.py

Texto 8952 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.WalStr.LiIRe; PL 113, 539–566 aprox.). 31 «CAPUT» (os mesmos capítulos de 1 Sm), glosas «VERS. n.-- lema. glosa»; a maior parte vem de Rábano, Beda,
Jerônimo, Agostinho, Gregório (notas «(RAB. in lib. Reg.)» de Migne). Corte pelos «CAPUT».
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1samuel_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1sm-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://mlat.uzh.ch/browser/cps_2.WalStr.LiIRe'
GRUPO = 'lat-glosa'
L = C.cc_linhas(8952)
ini = [i for i, l in enumerate(L) if re.match(r'^\s+CAPUT ', l)]
assert len(ini) == 31, len(ini)
fins = ini[1:] + [len(L)]
for cap, (a, b) in zip(C.CAPS, zip(ini, fins)):
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Glossa ordinária, atribuída a Walafrido Estrabão (c. 808–849); no Corpus, «Anselmus Laudunensis et schola» (séc. XII)',
        'Obra': 'Glossa ordinaria, Liber I Regum',
        'Passagem': f'1 Sm {cap} (CAPUT {cap}; versículos pela numeração da Vulgata)',
        'Edição': C.edicao_pl(113, corpo),
        'Fonte': URL,
        'Cobre': 'as glosas ao capítulo, inteiras (versículo a versículo)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Compilação marginal e interlinear: quase toda a glosa vem de Rábano Mauro («RAB. in lib. Reg.» nas notas), Beda, Jerônimo, Agostinho e Gregório. Atribuição a Walafrido: tradicional, não segura '
            '(a Glossa completa é do séc. XII). Os números de versículo são os da Vulgata (hebr. 21,1 = Vg 20,43; hebr. 24,1 = Vg 23,29). Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'glossa-ordinaria-liber-i-regum', 'Glossa ordinária, Liber I Regum', campos, corpo, nota)
    print(f'1 Sm {cap}: {b - a} linhas')
C.gravar_extras(GRUPO)
C.finalizar()
