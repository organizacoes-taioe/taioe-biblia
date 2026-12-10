"""Rábano Mauro, Commentarium in librum Ruth (PL 108, 1199–1239 aprox.; 16 «caput», comentário alegórico versículo a versículo), por capítulo de Rute.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-lat-rabano.py

Baixa UMA vez o texto 8896 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RabMau.CoInLiR2) e grava rute/<ccc>/base/rabano-commentarium-in-librum-ruth.md.
Como corta: cada «caput» de Rábano tem título que diz que trecho de Rute comenta; a tabela FAIXA liga caput → capítulos de Rute (lida nos títulos).
Caput I–V → Rt 1 (V = Rt 1,22); VI–VIII → Rt 2; IX–XI → Rt 3; XII–XVI → Rt 4 (XII–XIII a porta e o parente, XIV as núpcias, XV o nascimento de Obed, XVI a genealogia).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.RabMau.CoInLiR2'
GRUPO = 'lat-rabano'
L = C.cc_linhas(8896)
ini = [(i, l) for i, l in enumerate(L) if re.match(r'^\s+CAPUT ', l)]
assert len(ini) == 16, len(ini)
FAIXA = [1, 1, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 4, 4]
ROM = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII', 'XIV', 'XV', 'XVI']
fins = [i for i, _ in ini[1:]] + [len(L)]
narq = 0
for cap in C.CAPS:
    ns = [k for k, c in enumerate(FAIXA) if c == cap]
    a, b = ini[ns[0]][0], fins[ns[-1]]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Rábano Mauro (c. 780–856)',
        'Obra': 'Commentarium in librum Ruth (16 «caput»)',
        'Passagem': f'Rt {cap}; caput {ROM[ns[0]]}' + (f' a {ROM[ns[-1]]}' if len(ns) > 1 else ''),
        'Edição': C.edicao_pl(108, corpo),
        'Fonte': URL,
        'Cobre': 'o comentário ao capítulo, inteiro (corte pelos títulos de «caput» de Rábano, que dizem o trecho de Rute comentado)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Os «caput» de Rábano seguem a história e não coincidem exatamente com os capítulos de Rute: o caput V (Rt 1,22) fica em Rt 1; o caput XI (Rt 3,15-18) em Rt 3. '
            'Comentário alegórico (Noemi = a lei, Ruth = a Igreja das nações, Booz = Cristo); citações da Escritura em nota de Migne. Texto da PL revisto no Corpus Corporum, com colunas «[col. …]».')
    C.gravar(cap, 'rabano-commentarium-in-librum-ruth', 'Rábano Mauro, Commentarium in librum Ruth', campos, corpo, nota)
    narq += 1
    print(f'Rt {cap}: caput', [ROM[k] for k in ns], len(corpo.split('\n')), 'linhas')
print(narq, 'arquivos')
C.gravar_extras(GRUPO)
C.finalizar()
