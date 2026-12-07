"""São Bruno de Segni, Expositio in Pentateuchum: Expositio in Leviticum (PL 164, 3xx–~435; 27 capítulos), cortado por capítulo do Levítico.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-lat-bruno.py

Baixa UMA vez o texto 21403 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.BruAst.ExInPe; o Pentateuco de Bruno inteiro; o mesmo de Números, copiado do cache) e grava
levitico/<ccc>/base/bruno-expositio-in-leviticum.md. O Levítico vai de «INCIPIT EXPOSITIO IN LEVITICUM.» a «INCIPIT EXPOSITIO IN NUMEROS.»; 27 capítulos «CAPUT n» na numeração
da Vulgata: o VI (Vulg. 6,1-30) = NV 5,20–6,23 e vai em Lv 5 e em Lv 6. Bruno resume e passa ao sentido moral e alegórico; capítulos em que só repete «haec una sit omnium expositio» são curtos.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_comum as C
import _levitico_mod_passagens as P

IDNO = 21403
URL = 'https://mlat.uzh.ch/browser/cps_2.BruAst.ExInPe'
GRUPO = 'latinos-bruno'
L = P.garantir(IDNO)
a_lv = next(i for i, l in enumerate(L) if 'INCIPIT EXPOSITIO IN LEVITICUM' in l)
a_nm = next(i for i, l in enumerate(L) if 'INCIPIT EXPOSITIO IN NUMEROS' in l)
ini = {}
for i in range(a_lv, a_nm):
    m = re.match(r'^\s+CAPUT (PRIMUM|[IVXL]+)\.?\s*$', L[i])
    if m:
        ini[1 if m.group(1) == 'PRIMUM' else C.romano(m.group(1))] = i
ns = sorted(ini)
assert ns == list(range(1, 28)), ns
fim = {n: (ini[ns[k + 1]] if k + 1 < len(ns) else a_nm) for k, n in enumerate(ns)}
n_arq = 0
for cap in C.CAPS:
    partes = [(n, ini[n], fim[n]) for n in ([5, 6] if cap == 5 else [cap])]
    if cap == 6:
        partes = [(6, ini[6], fim[6])]
    if cap == 5:
        partes = [(5, ini[5], fim[5]), (6, ini[6], fim[6])]
    corpo = '\n\n'.join(f'**[Bruno de Segni, In Leviticum, cap. {n}]**\n\n' + C.cortar(L, a, b) for n, a, b in partes)
    if cap == 1:
        # o INCIPIT e o prólogo (de «INCIPIT EXPOSITIO IN LEVITICUM» ao CAPUT PRIMUM) vão com o cap. 1
        corpo = C.cortar(L, a_lv, ini[1]) + '\n\n' + corpo
    campos = {
        'Autor': 'São Bruno de Segni (c. 1045–1123)',
        'Obra': 'Expositio in Pentateuchum: Expositio in Leviticum',
        'Passagem': f'Lv {cap}; ' + ', '.join(f'cap. {n}' for n, a, b in partes) + (' (Vulg. VI = NV 5,20–6,23)' if cap in (5, 6) else ''),
        'Edição': C.edicao_pl(164, corpo),
        'Fonte': URL,
        'Cobre': 'o capítulo de Bruno que corresponde a este capítulo' + ('; mais o prólogo ao Levítico' if cap == 1 else '') + ('; o cap. V e o VI de Bruno (o VI vale também Lv 6)' if cap == 5 else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Os capítulos de Bruno seguem os da Vulgata (o VI = NV 5,20–6,23, repetido em Lv 5 e Lv 6). Bruno resume o texto, cita a Vulgata e passa ao sentido moral e alegórico. '
            'Texto da PL no Corpus Corporum, com colunas «[col. …]».')
    C.gravar(cap, 'bruno-expositio-in-leviticum', 'São Bruno de Segni, Expositio in Leviticum', campos, corpo, nota)
    n_arq += 1
print(n_arq, 'arquivos;', {n: fim[n] - ini[n] for n in ns})
C.gravar_extras(GRUPO)
C.finalizar()
