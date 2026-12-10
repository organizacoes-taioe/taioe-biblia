"""Santo Isidoro, Allegoriae sacrae Scripturae, nºs 82–83 (Ruth e Booz) (PL 83, 112), por capítulo de Rute.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-lat-isidoro-alegorias.py

Texto 8202 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.IsiHis.AlSaSc; já baixado para Juízes). 82 «Ruth alienigena, quae Israelitico viro nupsit» → Rt 1 e 4;
83 «Booz autem Christum… expressit» → Rt 4 (e Rt 2–3, onde Booz age); os dois itens (2 linhas cada) entram juntos nos capítulos 1 a 4, por serem curtíssimos e gerais.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.IsiHis.AlSaSc'
GRUPO = 'lat-isidoro-alegorias'
L = C.cc_linhas(8202)
a = next(i for i, l in enumerate(L) if re.match(r'^\s+82\.\s*$', l))
b = next(i for i, l in enumerate(L) if i > a and re.match(r'^\s+84\.\s*$', l))
corpo = C.cortar(L, a, b)
assert 'Ruth alienigena' in corpo and 'Booz autem' in corpo
for cap in C.CAPS:
    campos = {
        'Autor': 'Santo Isidoro de Sevilha (c. 560–636)',
        'Obra': 'Allegoriae sacrae Scripturae, nºs 82–83 (Ruth; Booz)',
        'Passagem': f'Rt {cap}; Allegoriae 82–83',
        'Edição': C.edicao_pl(83, corpo),
        'Fonte': URL,
        'Cobre': 'os dois itens sobre Rute e Booz, inteiros (4 linhas); valem para o livro todo, postos em cada capítulo',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = 'Itens de 1–2 linhas, sem referência de capítulo: Ruth = a Igreja das nações; Booz = Cristo, esposo verdadeiro. O mesmo texto vai nos quatro capítulos.'
    C.gravar(cap, 'isidoro-allegoriae-82-83', 'Santo Isidoro, Allegoriae sacrae Scripturae, nºs 82–83 (Ruth, Booz)', campos, corpo, nota)
print(corpo)
C.gravar_extras(GRUPO)
C.finalizar()
