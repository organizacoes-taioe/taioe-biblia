"""Hugo de São Vítor, Adnotatiuncula in librum Ruth (PL 175, 96), por capítulo de Rute.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-lat-hugo.py

Texto 11056 do Corpus Corporum (https://mlat.uzh.ch/browser?text=11056). Uma única nota de 3 linhas, sobre Rt 4,7-8 («Solvebat homo calceamentum»): só em Rt 4.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

GRUPO = 'lat-hugo'
L = C.cc_linhas(11056)
corpo = C.cortar(L, 0, len(L))
URL = C.cc_url(11056)
campos = {
    'Autor': 'Hugo de São Vítor (1096–1141; atribuição das Adnotatiunculae a Hugo é tradicional)',
    'Obra': 'Adnotatiuncula in librum Ruth',
    'Passagem': 'Rt 4,7-8 («Solvebat homo calceamentum suum»)',
    'Edição': C.edicao_pl(175, corpo),
    'Fonte': URL,
    'Cobre': 'a única nota que Hugo tem sobre Rute, inteira (3 linhas)',
    'Oriental': 'não',
    'Língua': 'la',
}
C.gravar(4, 'hugo-adnotatiuncula-in-ruth', 'Hugo de São Vítor, Adnotatiuncula in librum Ruth', campos, corpo,
         'Nota literal curta (o rito do calçado). Sobre o resto de Rute Hugo não escreve nesta obra.')
for cap in (1, 2, 3):
    C.ausente(cap, GRUPO, f'Hugo de São Vítor, Adnotatiuncula in librum Ruth: só uma nota, sobre Rt 4,7-8; nada sobre Rt {cap}.')
C.pista(1, GRUPO, 'Hugo, Adnotationes in libros Regum (CC 11055, PL 175): 4 menções a Ruth/Booz de passagem (não é comentário a Rute); conferir se preciso')
print(corpo)
C.gravar_extras(GRUPO)
C.finalizar()
