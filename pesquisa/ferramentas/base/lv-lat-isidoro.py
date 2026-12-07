"""Santo Isidoro, Quaestiones in Vetus Testamentum, In Leviticum (PL 83, ~327–~340; 17 capítulos alegóricos), cortado por capítulo do Levítico.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-lat-isidoro.py

Baixa UMA vez o texto 21433 (Isidoro, todo o Quaestiones in VT; o «IN LEVITICUM» começa na linha ~5201 e vai até «IN NUMEROS.») do Corpus Corporum
(https://mlat.uzh.ch/browser/cps_2.IsiHis.QuInVeT; já no cache do Êxodo) e grava levitico/<ccc>/base/isidoro-quaestiones-in-leviticum.md.
Como corta: os 17 capítulos têm título por assunto («De figuris hostiarum», «De lepris») e não citam capítulo do Levítico; a tabela MAPA põe cada um no(s)
capítulo(s) do Levítico (NV) pelo título e pelo conteúdo. É por assunto (aproximado): capítulo que serve a mais de um capítulo do Levítico vai inteiro em cada um.
Não há pseudo-Beda *Quaestiones super Leviticum* no Corpus Corporum (o pseudo-Beda dialogado só existe para Êxodo e Josué); o «Beda» do Levítico é o
*Commentarii in Pentateuchum* (ver lv-lat-beda.py).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.IsiHis.QuInVeT'
GRUPO = 'latinos-isidoro'
MAPA = {
    1: [1], 2: [1], 3: [2], 4: [2], 5: [2], 6: [1, 2], 7: [5], 8: [10], 9: [11], 10: [12], 11: [13, 14], 12: [21], 13: [21],
    14: [8], 15: [4], 16: [22], 17: [12, 23],
}
APROX = {2, 6, 11, 14, 17}  # assunto serve a mais de um capítulo ou é incerto
TIT = {}
L = C.cc_linhas(21433)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+IN LEVITICUM\.', l))
a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+(?:\d+\s+)?IN NUMEROS\.', l))
ini = {}
for i in range(a0, a1):
    m = re.match(r'^\s+CAPUT (PRIMUM|[IVXL]+)\.\s*(.*)$', L[i])
    if m:
        n = 1 if m.group(1) == 'PRIMUM' else C.romano(m.group(1))
        ini.setdefault(n, i)
        TIT[n] = m.group(2).strip()
ns = sorted(ini)
assert ns == list(range(1, 18)), ns
fim = {n: (ini[ns[k + 1]] if k + 1 < len(ns) else a1) for k, n in enumerate(ns)}


def rom(n):
    out = ''
    for v, s in ((10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')):
        while n >= v:
            out += s
            n -= v
    return out


por = {c: [] for c in C.CAPS}
for n, caps in MAPA.items():
    for c in caps:
        por[c].append(n)
narq = 0
for cap in C.CAPS:
    if not por[cap]:
        C.ausente(cap, GRUPO, f'Isidoro, In Leviticum: nenhum dos 17 capítulos trata de Lv {cap}.')
        continue
    corpo = '\n\n'.join(f'**[Isidoro, In Leviticum, cap. {rom(n)}: {TIT.get(n, "")}]**\n\n' + C.cortar(L, ini[n], fim[n]) for n in por[cap])
    ap = [rom(n) for n in por[cap] if n in APROX]
    campos = {
        'Autor': 'Santo Isidoro de Sevilha (c. 560–636)',
        'Obra': 'Quaestiones in Vetus Testamentum, In Leviticum',
        'Passagem': f'Lv {cap}; ' + ', '.join(f'cap. {rom(n)}' for n in por[cap]),
        'Edição': C.edicao_pl(83, corpo),
        'Fonte': URL,
        'Cobre': 'os capítulos alegóricos que tratam deste capítulo do Levítico (cada um inteiro); corte por assunto' + ('; APROXIMADO nos caps. ' + ', '.join(ap) if ap else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Corte por assunto (a obra não cita capítulo do Levítico; os títulos dizem o tema). '
            + ('APROXIMADO nos capítulos ' + ', '.join(ap) + ' (o assunto serve a mais de um capítulo do Levítico). ' if ap else '')
            + 'Leitura alegórica (cristológica e eclesial). Texto da PL revisto no Corpus Corporum, com as notas de Migne e colunas «[col. …]».')
    C.gravar(cap, 'isidoro-quaestiones-in-leviticum', 'Santo Isidoro, Quaestiones in Vetus Testamentum, In Leviticum', campos, corpo, nota)
    narq += 1
print(narq, 'arquivos')
for cap in C.CAPS:
    print(f'  Lv {cap:2d}:', [rom(n) for n in por[cap]])
C.gravar_extras(GRUPO)
C.finalizar()
