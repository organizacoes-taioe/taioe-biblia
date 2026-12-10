"""Sermão LVI «De anima obediente» (pseudo-Hugo? PL 177, 1063–1069), sobre Rute, por capítulo de Rute.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-lat-sermao.py

Texto 11103 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.AucInc.Sermon37; autor incerto; o volume 177 reúne os «Sermones centum», atribuídos a Hugo de São Vítor e de autoria incerta).
O Sermo LVI trata de Rute como a alma que obedece ao prelado (Noemi = o doutor; Ruth = a alma obediente; Booz). As notas de Migne «(Ruth. I)» (nº 724), «(Ruth. II)» (729) e «(Ruth. III)» (746)
marcam o capítulo: corte pela linha da chamada [n]; Rt 4 não é tocado. Aproximado.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.AucInc.Sermon37'
GRUPO = 'lat-sermao'
L = C.cc_linhas(11103)
a = next(i for i, l in enumerate(L) if re.match(r'^\s+SERMO LVI\.', l))
b = next(i for i, l in enumerate(L) if i > a and re.match(r'^\s+SERMO LVII\.', l))
c2 = next(i for i in range(a, b) if re.search(r'\[729\]', L[i]))
c3 = next(i for i in range(a, b) if re.search(r'\[746\]', L[i]))
lim = {1: (a, c2 + 1), 2: (c2, c3 + 1), 3: (c3, b)}
for cap, (x, y) in lim.items():
    corpo = C.cortar(L, x, y)
    campos = {
        'Autor': 'Auctor incertus («Sermones centum», atribuídos a Hugo de São Vítor; autoria incerta)',
        'Obra': 'Sermones, Sermo LVI «De anima obediente»',
        'Passagem': f'Rt {cap}',
        'Edição': C.edicao_pl(177, corpo),
        'Fonte': URL,
        'Cobre': 'a parte do sermão que trata deste capítulo (aproximado ±2 linhas nas fronteiras; o sermão é um só, de ~350 linhas)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Sermão alegórico-moral sobre a obediência: Noemi = o doutor, Ruth = a alma obediente, Booz = o Pai. Cortado pelas chamadas «Ruth. I/II/III» de Migne. '
            'A atribuição (Hugo de São Vítor) é duvidosa; a PL 177 traz estes sermões entre os atribuídos. Rt 4 não é tratado.')
    C.gravar(cap, 'pseudo-hugo-sermo-lvi-de-anima-obediente', 'Sermão LVI «De anima obediente» (Sermones, PL 177)', campos, corpo, nota)
    print(f'Rt {cap}: linhas {x}-{y}')
C.ausente(4, GRUPO, 'Sermo LVI «De anima obediente» (PL 177): não passa de Rt 3.')
C.gravar_extras(GRUPO)
C.finalizar()
