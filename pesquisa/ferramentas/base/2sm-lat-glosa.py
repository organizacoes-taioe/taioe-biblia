"""Glossa ordinária (Anselmo de Laon e escola; edição PL 113, atribuída a Walafrido Estrabão), Liber II Regum (= II Samuel), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2sm-lat-glosa.py

Texto 8953 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.WalStr.LiIiRe; PL 113). 24 «CAPUT» (os mesmos capítulos de 2 Sm), glosas «VERS. n.-- lema. glosa»; a maior parte vem de Rábano, Beda,
Jerônimo, Agostinho, Gregório (notas «(RAB. in lib. Reg.)» de Migne). Corte pelos «CAPUT».
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2samuel_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2sm-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://mlat.uzh.ch/browser/cps_2.WalStr.LiIiRe'
GRUPO = 'lat-glosa'
L = C.cc_linhas(8953)
ini = [i for i, l in enumerate(L) if re.match(r'^\s+CAPUT ', l)]
assert len(ini) == 24, len(ini)
fins = ini[1:] + [len(L)]
for cap, (a, b) in zip(C.CAPS, zip(ini, fins)):
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Glossa ordinária, atribuída a Walafrido Estrabão (c. 808–849); no Corpus, «Anselmus Laudunensis et schola» (séc. XII)',
        'Obra': 'Glossa ordinaria, Liber II Regum',
        'Passagem': f'2 Sm {cap} (CAPUT {cap}; versículos pela numeração da Vulgata)',
        'Edição': C.edicao_pl(113, corpo),
        'Fonte': URL,
        'Cobre': 'as glosas ao capítulo, inteiras (versículo a versículo)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Compilação marginal e interlinear: quase toda a glosa vem de Rábano Mauro («RAB. in lib. Reg.» nas notas), Beda, Jerônimo, Agostinho e Gregório. Atribuição a Walafrido: tradicional, não segura '
            '(a Glossa completa é do séc. XII). Os números de versículo são os da Vulgata (hebr. 19,1 = Vg 18,33). Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'glossa-ordinaria-liber-ii-regum', 'Glossa ordinária, Liber II Regum', campos, corpo, nota)
    print(f'2 Sm {cap}: {b - a} linhas')
C.gravar_extras(GRUPO)
C.finalizar()
