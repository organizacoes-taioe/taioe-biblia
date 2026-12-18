"""Isidoro de Sevilha, Quaestiones in Vetus Testamentum, «In Esdram» (PL 83, 421 ss.), em Esd 1.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/esd-lat-isidoro.py

Texto 21433 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.IsiHis.QuInVeT). A seção «IN ESDRAM» tem só três capítulos curtos, todos alegóricos sobre o retorno da cativeiro
(«De LXX annis captivitatis», «De vasis Domini in Babyloniam deportatis», «De reditu populi in Jerusalem»): vão inteiros para Esd 1 (Esd 1,1-11: Ciro, os vasos, a volta).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'esd-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://mlat.uzh.ch/browser/cps_2.IsiHis.QuInVeT'
GRUPO = 'lat-isidoro'
L = C.cc_linhas(21433)
a = next(i for i, l in enumerate(L) if re.match(r'^\s*IN ESDRAM', l))
b = len(L)
for i in range(a + 1, len(L)):
    if re.match(r'^\s*IN [A-Z]{3,}', L[i]) and i > a + 5:
        b = i
        break
corpo = C.cortar(L, a, b)
campos = {
    'Autor': 'Isidoro de Sevilha (c. 560–636)',
    'Obra': 'Quaestiones in Vetus Testamentum, «In Esdram», cap. I–III',
    'Passagem': 'Esd 1 (a volta do cativeiro, os vasos do templo); os três capítulos de Isidoro são alegóricos e cobrem o livro só em esboço',
    'Edição': C.edicao_pl(83, corpo),
    'Fonte': URL,
    'Cobre': 'toda a seção «In Esdram» (3 capítulos curtos, ~90 linhas): LXX anos de cativeiro; os vasos de Deus levados à Babilônia; a volta do povo',
    'Oriental': 'não',
    'Língua': 'la',
}
C.gravar(1, 'isidoro-quaestiones-in-esdram', 'Isidoro de Sevilha, Quaestiones in Vetus Testamentum: In Esdram', campos, corpo,
         'Interpretação moral/alegórica (Babilônia = confusão herética; vasos = sacramentos; volta = Igreja). Os três capítulos de Isidoro não cobrem Esd 2–10. Texto da PL revisto no Corpus Corporum.')
print('Esd 1: linhas', a, b, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'esd-lat-isidoro.py', 'Isidoro, Quaestiones in VT, In Esdram (PL 83, Corpus 21433)', ['isidoro-quaestiones-in-esdram'],
            'só 3 capítulos alegóricos curtos, tudo em Esd 1; nada em 2–10')
