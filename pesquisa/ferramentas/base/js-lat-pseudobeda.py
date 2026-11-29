"""pseudo-Beda, Quaestiones super librum Jesu Nave (PL 93), cortado por capítulo de Josué.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/js-lat-pseudobeda.py

Baixa UMA vez o texto 8486 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.AuInBe.QuSuLiJ) e grava
josue/<ccc>/base/pseudobeda-quaestiones-in-iosue.md.
Como corta: a obra (atribuída a Beda, espúria) copia quase palavra por palavra o «In Josue» de Isidoro: tem os mesmos 18 capítulos alegóricos próprios (mesma tabela de Isidoro) (não seguem os de Josué); a tabela MAPA diz a que capítulos de
Josué (Nova Vulgata = Vulgata) cada um vai, pelo conteúdo do próprio capítulo; os que servem a mais de um entram em todos.
É um mapeamento por assunto (não há referência de Migne nas margens): é aproximado nos caps. 4, 13–15 e 18.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _josue_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.AuInBe.QuSuLiJ'
GRUPO = 'pseudobeda'
L = C.cc_linhas(8486)
a0, a1 = 0, len(L)
ini = {}
for i in range(a0, a1):
    m = re.match(r'^\s+CAPUT (PRIMUM|[IVXL]+)\.', L[i])
    if m:
        ini[1 if m.group(1) == 'PRIMUM' else C.romano(m.group(1))] = i
ns = sorted(ini)
fim = {n: (ini[ns[k + 1]] if k + 1 < len(ns) else a1) for k, n in enumerate(ns)}
assert ns == list(range(1, 19)), ns

# capítulo da obra -> capítulos de Josué (NV), pelo assunto
MAPA = {
    1: [1],                    # morte de Moisés, Jesus = Cristo (Js 1,1-2)
    2: [2],                    # espias, Raab, o coccum
    3: [3],                    # a arca e o Jordão
    4: [1, 4],                 # as duas tribos e meia à frente (Js 1,12-18; 4,12)
    5: [4],                    # as doze pedras
    6: [5],                    # segunda circuncisão, Páscoa, o princeps militiae (Js 5)
    7: [6],                    # Jericó, as trombetas, Raab salva
    8: [7, 8],                 # Acã (Js 7) e o rei de Hai suspenso (Js 8,29)
    9: [8],                    # o altar e o Deuteronômio escrito (Js 8,30-32)
    10: [8],                   # Garizim e Ebal (Js 8,33-35)
    11: [9],                   # os gabaonitas
    12: [10],                  # o sol parado em Gabaon, os cinco reis
    13: [11, 12, 13],          # nações extintas, terra repartida por sorte
    14: [13, 14],              # primeira e segunda partilha; duas tribos e meia × nove e meia (aprox.)
    15: [13, 14, 18],          # os levitas sem herança (13,14.33; 14,3-4; 18,7) (aprox.)
    16: [21],                  # moradas dos levitas em todas as tribos
    17: [21],                  # as 42 cidades levíticas
    18: [16, 17],              # o cananeu tributário de Efraim (Js 16,10; 17,13) (aprox.)
}
por = {c: [] for c in C.CAPS}
for n, caps in MAPA.items():
    for c in caps:
        por[c].append(n)
ROM = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII', 'XIV', 'XV', 'XVI', 'XVII', 'XVIII']
aprox = {4, 13, 14, 15, 18}
narq = 0
for cap in C.CAPS:
    ns_ = por[cap]
    if not ns_:
        C.ausente(cap, GRUPO, f'pseudo-Beda, Quaestiones super Iesu Nave: nenhum dos 18 capítulos trata de Js {cap}.')
        continue
    corpo = '\n\n'.join(f'**[pseudo-Beda, Quaest. super Iesu Nave, cap. {ROM[n]}]**\n\n' + C.cortar(L, ini[n], fim[n]) for n in ns_)
    ap = [ROM[n] for n in ns_ if n in aprox]
    campos = {
        'Autor': 'pseudo-Beda (Auctor incertus, Beda?; compilação medieval sobre Isidoro)',
        'Obra': 'Quaestiones super librum Jesu Nave',
        'Passagem': f'Js {cap}; Quaest. super Iesu Nave, ' + ', '.join(f'cap. {ROM[n]}' for n in ns_),
        'Edição': C.edicao_pl(93, corpo),
        'Fonte': URL,
        'Cobre': 'os capítulos alegóricos que tratam deste capítulo; cada capítulo da obra é inteiro',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte por assunto (a obra não cita capítulo de Josué): ' + ('APROXIMADO nos capítulos ' + ', '.join(ap) + ' da obra (o assunto serve a mais de um capítulo de Josué). ' if ap else 'o assunto de cada capítulo da obra é claro. ')
            + 'Leitura toda alegórica: Jesus Nave = Cristo, Jericó = o mundo, Raab = a Igreja. Cópia de Isidoro (PL 83); pouco ou nada próprio. '
              'Texto da PL revisto no Corpus Corporum; as notas de Migne ficam no texto.')
    C.gravar(cap, 'pseudobeda-quaestiones-in-iosue', 'pseudo-Beda, Quaestiones super librum Jesu Nave', campos, corpo, nota)
    narq += 1
print(narq, 'arquivos')
for cap in C.CAPS:
    print(f'Js {cap:2d}:', [ROM[n] for n in por[cap]])
C.gravar_extras(GRUPO)
C.finalizar()
