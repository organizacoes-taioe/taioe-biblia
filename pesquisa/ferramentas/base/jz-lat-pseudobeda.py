"""pseudo-Beda, Quaestiones super librum Judicum (PL 93, 423 ss.), cortado por capítulo de Juízes.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jz-lat-pseudobeda.py

Baixa UMA vez o texto 8487 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.AuInBe.QuSuLiJ2) e grava
juizes/<ccc>/base/pseudobeda-quaestiones-super-librum-iudicum.md.
Como corta: o «IN LIBRUM JUDICUM» é cópia quase palavra por palavra do «In Judicum» da obra, com os mesmos 8 capítulos; a tabela MAPA diz a que capítulos de
Juízes cada um vai, pelo assunto (não há referência de Migne nas margens): aproximado nos caps. I, II e VI.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _juizes_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.AuInBe.QuSuLiJ2'
GRUPO = 'pseudobeda'
L = C.cc_linhas(8487)
a0, a1 = 0, len(L)
ini = {}
for i in range(a0, a1):
    m = re.match(r'^\s+CAPUT (PRIMUM|[IVXL]+)\.', L[i])
    if m:
        ini[1 if m.group(1) == 'PRIMUM' else C.romano(m.group(1))] = i
assert sorted(ini) == list(range(1, 9)), sorted(ini)
fim = {n: (ini[n + 1] if n < 8 else a1) for n in range(1, 9)}
MAPA = {
    1: [2, 3, 4],        # servidão e libertação: abertura geral; cita Otoniel, Aod, Jael e Débora (aprox.)
    2: [4, 5],           # Débora e Jael (Jz 4; o cântico, aprox.)
    3: [6],              # o anjo a Gedeão
    4: [6],              # o velo e a eira
    5: [7],              # a batalha dos trezentos
    6: [8, 9],           # Abimelec (Jz 9; a morte de Gedeão, Jz 8,32-35, aprox.)
    7: [10, 11],         # Amon, Jefté e a filha
    8: [13, 14, 15, 16], # Sansão
}
ROM = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII']
APROX = {1, 2, 6}
por = {c: [] for c in C.CAPS}
for n, caps in MAPA.items():
    for c in caps:
        por[c].append(n)
narq = 0
for cap in C.CAPS:
    ns_ = por[cap]
    if not ns_:
        C.ausente(cap, GRUPO, f'pseudo-Beda, Quaestiones super librum Judicum: nenhum dos 8 capítulos trata de Jz {cap}.')
        continue
    corpo = '\n\n'.join(f'**[pseudo-Beda, Quaest. super Judicum, cap. {ROM[n]}]**\n\n' + C.cortar(L, ini[n], fim[n]) for n in ns_)
    ap = [ROM[n] for n in ns_ if n in APROX]
    campos = {
        'Autor': 'pseudo-Beda (Auctor incertus, Beda?; compilação medieval sobre Isidoro)',
        'Obra': 'Quaestiones super librum Judicum',
        'Passagem': f'Jz {cap}; In Judicum, ' + ', '.join(f'cap. {ROM[n]}' for n in ns_),
        'Edição': C.edicao_pl(93, corpo),
        'Fonte': URL,
        'Cobre': 'os capítulos alegóricos da obra que tratam deste capítulo; cada capítulo dele é inteiro',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte por assunto (a obra não cita capítulo de Juízes): ' + ('APROXIMADO nos capítulos ' + ', '.join(ap) + ' da obra (resumo geral ou assunto que serve a mais de um capítulo de Juízes). ' if ap else 'o assunto de cada capítulo é claro. ')
            + 'Leitura alegórica (Débora e Jael = Igreja, Gedeão e Sansão = Cristo). Cópia de Isidoro (PL 83); pouco ou nada próprio. '
              'Texto da PL revisto no Corpus Corporum; as notas de Migne ficam no texto.')
    C.gravar(cap, 'pseudobeda-quaestiones-super-librum-iudicum', 'pseudo-Beda, Quaestiones super librum Judicum', campos, corpo, nota)
    narq += 1
print(narq, 'arquivos')
for cap in C.CAPS:
    print(f'Jz {cap:2d}:', [ROM[n] for n in por[cap]])
C.gravar_extras(GRUPO)
C.finalizar()
