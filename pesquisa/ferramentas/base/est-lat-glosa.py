"""Glossa ordinária (Anselmo de Laon e escola; PL 113), Liber Esther, por capítulo de Ester.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/est-lat-glosa.py

Texto 8948 do Corpus Corporum (PL 113). Dez «CAPUT» (Vulgata 1–10 = nossos 1–10, a parte hebraica). Corte exato. A própria edição avisa (nota 47) que os exemplares
antigos da Glossa não têm glosa aos caps. 11–16 da Vulgata (os acréscimos gregos): por isso não há trecho para os acréscimos; vai para `_ausentes` do cap. 10 (onde cai Vg 10,4–11,1).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'est-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
IDNO = 8948
URL = C.cc_url(IDNO)
GRUPO = 'lat-glosa'
L = C.cc_linhas(IDNO)
ini = [i for i, l in enumerate(L) if re.match(r'^\s+CAPUT ', l)]
print('CAPUT:', len(ini))
assert len(ini) == 10, len(ini)
fins = ini[1:] + [len(L)]
seg = {k: (a, b) for k, (a, b) in enumerate(zip(ini, fins), 1)}
seg[1] = (0, seg[1][1])
for cap in C.CAPS:
    a, b = seg[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Glossa ordinária, atribuída a Walafrido Estrabão (c. 808–849); no Corpus, «Anselmus Laudunensis et schola» (séc. XII)',
        'Obra': 'Glossa ordinaria, Liber Esther',
        'Passagem': f'Est {cap} (CAPUT {cap}; Vulgata de Jerônimo, parte hebraica)',
        'Edição': C.edicao_pl(113, corpo),
        'Fonte': URL,
        'Cobre': 'as glosas ao capítulo, inteiras (versículo a versículo); corte exato pelo «CAPUT»; sem glosa aos acréscimos gregos',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Compilação marginal e interlinear (Rábano, Beda, Jerônimo, Agostinho, Gregório). Atribuição a Walafrido: tradicional, não segura '
            '(a Glossa completa é do séc. XII). A edição omite os caps. 11–16 da Vulgata (acréscimos gregos): «nulla textui sacro expositio adjacet». '
            + C.NUMERACAO + ' Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'glossa-ordinaria-liber-esther', 'Glossa ordinária, Liber Esther', campos, corpo, nota)
    print(f'Est {cap}: {b - a} linhas')
for cap in (1, 3, 4, 5, 8, 10):
    C.ausente(cap, GRUPO, 'Glossa ordinária (PL 113): sem glosa aos acréscimos gregos (Vg 10,4–16,24): «In antiquis Glossae ordinariae exemplaribus nulla, hinc usque ad finem libri, textui sacro expositio adjacet. Ideo capita 11-16 praetermittimus».')
C.gravar_extras(GRUPO)
C.finalizar()
curtas = [c for c in C.CAPS if seg[c][1] - seg[c][0] < 40]
G.registrar(C, 'est-lat-glosa.py', 'Glossa ordinária, Liber Esther (PL 113, Corpus 8948)', ['glossa-ordinaria-liber-esther'],
            'corte exato pelos 10 CAPUT; sem glosa aos acréscimos (Vg 11–16); glosas curtas (<40 linhas) em: ' + (', '.join(map(str, curtas)) or 'nenhum'))
