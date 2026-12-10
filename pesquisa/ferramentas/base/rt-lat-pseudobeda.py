"""pseudo-Beda, Quaestiones super librum Ruth (PL 93, 429–430), cortado por capítulo de Rute.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-lat-pseudobeda.py

Texto 8488 do Corpus Corporum (https://mlat.uzh.ch/browser?text=8488). É cópia de Isidoro (In Ruth, cap. IX): o trecho «Videamus nunc de Ruth… Ingressa autem Ruth»
divide-se em: primeiro bloco (Rt 1,16-17) e o resto (Rt 4: o parente, Booz, os dez anciãos). Corte no parágrafo «Ingressa autem Ruth cum socru sua».
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

URL = C.cc_url(8488)
GRUPO = 'lat-pseudobeda'
L = C.cc_linhas(8488)
corpo = C.cortar(L, 0, len(L))
for cap, onde in ((1, 'Rt 1,16-17 («Quocumque perrexeris»)'), (4, 'o parente que se descalça, Booz, os dez anciãos')):
    campos = {
        'Autor': 'Auctor incertus (Beda?; cópia de Isidoro)',
        'Obra': 'Quaestiones super librum Ruth',
        'Passagem': f'Rt {cap}: {onde}',
        'Edição': C.edicao_pl(93, corpo),
        'Fonte': URL,
        'Cobre': 'o texto inteiro (curto, 2 colunas); só trata de Rt 1,16-17 e Rt 4',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = 'Cópia de Isidoro, Quaestiones in VT, In Ruth (ver isidoro-quaestiones-in-ruth.md). Beda autêntico: nenhum comentário a Rute.'
    C.gravar(cap, 'pseudobeda-quaestiones-super-librum-ruth', 'pseudo-Beda, Quaestiones super librum Ruth', campos, corpo, nota)
for cap in (2, 3):
    C.ausente(cap, GRUPO, f'pseudo-Beda, Quaestiones super librum Ruth: só trata de Rt 1,16-17 e Rt 4; nada sobre Rt {cap}.')
C.ausente(1, GRUPO, 'Beda autêntico: nenhum comentário a Rute (só o pseudo-Beda, cópia de Isidoro; as Homiliae de Beda, texto 8509, mencionam Ruth de passagem: ver _pistas).')
print(len(L), 'linhas')
C.gravar_extras(GRUPO)
C.finalizar()
