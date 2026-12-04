"""Santo Isidoro, Quaestiones in Vetus Testamentum, In Exodum (PL 83, 287–~320; 59 capítulos) e pseudo-Beda, Quaestiones super Exodum (PL 91/93;
56 capítulos, versão em diálogo «Discipulus/Magister» do mesmo texto), cortados por capítulo do Êxodo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ex-lat-isidoro.py

Baixa UMA vez os textos 21433 (Isidoro, todo o Quaestiones in VT; o «IN EXODUM» começa na linha ~3426) e 8481 (pseudo-Beda, Quaestiones super
Exodum) do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.IsiHis.QuInVeT e https://mlat.uzh.ch/browser/cps_2.AuInBe.QuSuEx) e grava
exodo/<ccc>/base/isidoro-quaestiones-in-exodum.md e pseudobeda-quaestiones-super-exodum.md.
Como corta: os capítulos de Isidoro (I–LIX) e do pseudo-Beda (I–LVI) são alegóricos, seguem a ordem do Êxodo e têm título por assunto («De rubo»,
«De decem plagis»); não citam capítulo do Êxodo. A tabela MAPA põe cada um no(s) capítulo(s) do Êxodo (NV = Vulgata no que importa aqui) pelo título e
pelo conteúdo. É por assunto (aproximado): nos capítulos que servem a mais de um capítulo (as dez pragas; as tábuas; o jejum de Moisés; o tabernáculo)
o texto vai inteiro em cada um. O pseudo-Beda reescreve Isidoro com o mesmo conteúdo (ordem idêntica), mas não é cópia palavra por palavra como em Josué.
No pseudo-Beda, o cap. XX está impresso «X» (De divisione maris).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C

URL_I = 'https://mlat.uzh.ch/browser/cps_2.IsiHis.QuInVeT'
URL_B = 'https://mlat.uzh.ch/browser/cps_2.AuInBe.QuSuEx'

# capítulo da obra -> capítulos do Êxodo (NV), por assunto
MAPA_I = {
    1: [1], 2: [1], 3: [1], 4: [1], 5: [2], 6: [2], 7: [3], 8: [4], 9: [4], 10: [4], 11: [5], 12: [7], 13: [7], 14: [7, 8, 9, 10, 11, 12],
    15: [12], 16: [12], 17: [12, 13], 18: [13], 19: [14], 20: [15], 21: [15], 22: [15], 23: [16], 24: [17], 25: [17], 26: [18],
    27: [19], 28: [19], 29: [20], 30: [20, 31], 31: [20, 31], 32: [20], 33: [20], 34: [20], 35: [21], 36: [21], 37: [22],
    38: [32], 39: [32], 40: [32], 41: [24, 34], 42: [33], 43: [34], 44: [25], 45: [25], 46: [25], 47: [27], 48: [25], 49: [25],
    50: [26], 51: [26], 52: [26], 53: [26], 54: [26], 55: [26], 56: [35], 57: [30], 58: [30], 59: [28],
}
MAPA_B = {
    1: [1], 2: [1], 3: [1], 4: [1], 5: [1], 6: [2], 7: [2], 8: [3], 9: [4], 10: [4], 11: [4], 12: [5], 13: [7], 14: [7], 15: [7, 8, 9, 10, 11, 12],
    16: [12], 17: [12], 18: [12, 13], 19: [13], 20: [14], 21: [15], 22: [15], 23: [15], 24: [16], 25: [17], 26: [17], 27: [18],
    28: [19], 29: [19], 30: [20], 31: [20, 31], 32: [20], 33: [20], 34: [20], 35: [21], 36: [21], 37: [22],
    38: [32], 39: [32], 40: [32], 41: [24, 34], 42: [33], 43: [34], 44: [25], 45: [25], 46: [25], 47: [27], 48: [25], 49: [25],
    50: [26], 51: [26], 52: [26], 53: [35], 54: [30], 55: [30], 56: [28],
}
APROX = {  # capítulos da obra cujo assunto serve a mais de um capítulo do Êxodo ou é incerto
    'I': {10, 13, 14, 17, 30, 31, 41, 47},
    'B': {11, 13, 14, 15, 18, 31, 41, 47, 53},
}


def partir(L, a0, a1, tit):
    ini = {}
    for i in range(a0, a1):
        m = re.match(r'^\s+CAPUT (PRIMUM|[IVXL]+)\.', L[i])
        if m:
            ini.setdefault(1 if m.group(1) == 'PRIMUM' else C.romano(m.group(1)), i)
    return ini


def romano_str(n):
    out = ''
    for v, s in ((50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')):
        while n >= v:
            out += s
            n -= v
    return out


def rodar(L, a0, a1, MAPA, chave, grupo, arquivo, titulo, campos_base, url, nome_curto):
    ini = partir(L, a0, a1, titulo)
    if chave == 'B':  # «CAPUT X.» no lugar de XX
        i20 = next(i for i in range(a0, a1) if re.match(r'^\s+CAPUT X\. De divisione maris', L[i]))
        ini[20] = i20
        ini.pop(10, None) if ini.get(10) == i20 else None
    ns = sorted(ini)
    n_esperado = max(MAPA)
    assert ns == list(range(1, n_esperado + 1)), (chave, ns)
    fim = {n: (ini[ns[k + 1]] if k + 1 < len(ns) else a1) for k, n in enumerate(ns)}
    por = {c: [] for c in C.CAPS}
    for n, caps in MAPA.items():
        for c in caps:
            por[c].append(n)
    narq = 0
    for cap in C.CAPS:
        ns_ = por[cap]
        if not ns_:
            C.ausente(cap, grupo, f'{nome_curto}: nenhum dos {n_esperado} capítulos trata de Êx {cap}.')
            continue
        corpo = '\n\n'.join(f'**[{nome_curto}, cap. {romano_str(n)}]**\n\n' + C.cortar(L, ini[n], fim[n]) for n in ns_)
        ap = [romano_str(n) for n in ns_ if n in APROX[chave]]
        campos = dict(campos_base)
        campos['Passagem'] = f'Êx {cap}; ' + ', '.join(f'cap. {romano_str(n)}' for n in ns_)
        campos['Edição'] = C.edicao_pl(83 if chave == 'I' else 93, corpo)
        campos['Fonte'] = url
        campos['Cobre'] = 'os capítulos alegóricos que tratam deste capítulo do Êxodo (cada um inteiro); corte por assunto' + ('; APROXIMADO nos caps. ' + ', '.join(ap) if ap else '')
        nota = ('Corte por assunto (a obra não cita capítulo do Êxodo; os títulos dos capítulos dizem o episódio). '
                + ('APROXIMADO nos capítulos ' + ', '.join(ap) + ' (o assunto serve a mais de um capítulo do Êxodo). ' if ap else '')
                + 'Leitura toda alegórica (Moisés = a lei, a vara = a cruz, o Egito = o mundo). '
                + ('O pseudo-Beda é espúrio; o texto desenvolve o de Isidoro em diálogo (Discipulus/Magister). ' if chave == 'B' else 'O pseudo-Beda e Rábano o seguem. ')
                + 'Texto da PL revisto no Corpus Corporum; as notas de Migne ficam no texto.')
        C.gravar(cap, arquivo, titulo, campos, corpo, nota)
        narq += 1
    print(chave, narq, 'arquivos')
    for cap in C.CAPS:
        print(f'  Êx {cap:2d}:', [romano_str(n) for n in por[cap]])
    C.gravar_extras(grupo)


LI = C.cc_linhas(21433)
a0 = next(i for i, l in enumerate(LI) if re.match(r'^\s+IN EXODUM\.', l))
a1 = next(i for i, l in enumerate(LI) if i > a0 and re.match(r'^\s+IN LEVITICUM\.', l))
rodar(LI, a0, a1, MAPA_I, 'I', 'latinos-isidoro', 'isidoro-quaestiones-in-exodum', 'Santo Isidoro, Quaestiones in Vetus Testamentum, In Exodum',
      {'Autor': 'Santo Isidoro de Sevilha (c. 560–636)', 'Obra': 'Quaestiones in Vetus Testamentum, In Exodum', 'Oriental': 'não', 'Língua': 'la'},
      URL_I, 'Isidoro, In Exodum')
LB = C.cc_linhas(8481)
rodar(LB, 0, len(LB), MAPA_B, 'B', 'latinos-pseudobeda', 'pseudobeda-quaestiones-super-exodum', 'pseudo-Beda, Quaestiones super Exodum',
      {'Autor': 'pseudo-Beda (auctor incertus; o texto reescreve Isidoro)', 'Obra': 'Quaestiones super Exodum', 'Oriental': 'não', 'Língua': 'la'},
      URL_B, 'pseudo-Beda, Quaestiones super Exodum')
C.finalizar()
