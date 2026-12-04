"""Paterius, Liber testimoniorum (Expositio Veteris ac Novi Testamenti), Liber II «De Testimoniis libri Exodi» (PL 79, 723–~760; 62 capítulos), por capítulo do Êxodo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ex-lat-paterio.py

Baixa UMA vez o texto 8106 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.PaNoGrI.ExVeAcN; o mesmo de Números e Josué). O livro II traz 62
capítulos curtos, cada um com um versículo do Êxodo como título («CAPUT PRIMUM.-- Quia timuere obstetrices Deum…[251]», «CAP. II.-- …») e, abaixo,
excertos de Gregório Magno (Moralia in Iob, Homilias sobre Ezequiel e sobre os Evangelhos, Diálogos, Regra pastoral, Registro…) que comentam esse
versículo; «Item unde supra» continua o capítulo anterior. A nota de Migne dá o livro de Gregório e, no título, a referência «(Exod. VIII, 21)» em numeração
da Vulgata. A tabela MAPA põe cada capítulo de Paterius no capítulo do Êxodo (NV): conferida pelo lema (4-gramas da Nova Vulgata) e pela nota do
título; Vulg. 8,21-32 = NV 8,17-28; Vulg. 22,26 = NV 22,25. O texto de Paterius é só excerto de Gregório, sem comentário próprio.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _exodo_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.PaNoGrI.ExVeAcN'
GRUPO = 'latinos-paterio'
L = C.cc_linhas(8106)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+LIBER SECUNDUS De Testimoniis libri Exodi', l))
a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+LIBER TERTIUS\. De Testimoniis libri Levitici', l))
heads = []
for i in range(a0, a1):
    m = re.match(r'^\s+(CAPUT PRIMUM|CAP\. ([IVXLC]+))\.', L[i])
    if m:
        heads.append((i, 1 if m.group(2) is None else C.romano(m.group(2))))
assert [n for i, n in heads] == list(range(1, 63)), [n for i, n in heads]
fim = {n: (heads[k + 1][0] if k + 1 < len(heads) else a1) for k, (i, n) in enumerate(heads)}
ini = {n: i for i, n in heads}
# capítulo de Paterius -> capítulo do Êxodo (NV)
MAPA = {1: 1, 2: 3, 3: 3, 4: 3, 5: 3, 6: 3, 7: 3, 8: 3, 9: 4, 10: 5, 11: 5, 12: 7, 13: 8, 14: 8, 15: 8, 16: 10, 17: 10, 18: 12, 19: 12,
        20: 13, 21: 13, 22: 13, 23: 14, 24: 16, 25: 17, 26: 19, 27: 19, 28: 19, 29: 20, 30: 20, 31: 21, 32: 21, 33: 22, 34: 24,
        35: 25, 36: 25, 37: 25, 38: 25, 39: 25, 40: 25, 41: 26, 42: 26, 43: 26, 44: 26, 45: 26, 46: 28, 47: 28, 48: 28, 49: 28, 50: 28,
        51: 30, 52: 32, 53: 32, 54: 32, 55: 32, 56: 33, 57: 33, 58: 33, 59: 33, 60: 34, 61: 35, 62: 38}
RO = {}
def rom(n):
    out = ''
    for v, s in ((50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')):
        while n >= v:
            out += s
            n -= v
    return out
# conferência pelo lema do título
for i, n in heads:
    t = re.sub(r'\[\d+\]', '', ' '.join(x.strip() for x in L[i:i + 3]))
    t = re.sub(r'^(CAPUT PRIMUM|CAP\. [IVXLC]+)\.--', '', t)
    lm = C.lema(t, minimo=1, palavras=14)
    if lm and lm[0] != MAPA[n]:
        print(f'  AVISO: cap. {n} de Paterius: lema {lm}, mapa Êx {MAPA[n]}')
por = {c: [] for c in C.CAPS}
for n, c in MAPA.items():
    por[c].append(n)
narq = 0
for cap in C.CAPS:
    if not por[cap]:
        C.ausente(cap, GRUPO, f'Paterius, Liber testimoniorum, II (Exodi): nenhum capítulo sobre Êx {cap}.')
        continue
    corpo = '\n\n'.join(f'**[Paterius, L. II, cap. {rom(n)}]**\n\n' + C.cortar(L, ini[n], fim[n]) for n in por[cap])
    campos = {
        'Autor': 'Paterius, notário de São Gregório Magno (séc. VI–VII); os excertos são de Gregório Magno',
        'Obra': 'Liber testimoniorum (Expositio Veteris ac Novi Testamenti), II: De Testimoniis libri Exodi',
        'Passagem': f'Êx {cap}; ' + ', '.join(f'cap. {rom(n)}' for n in por[cap]),
        'Edição': C.edicao_pl(79, corpo),
        'Fonte': URL,
        'Cobre': 'todos os capítulos de Paterius cujo versículo-título cai neste capítulo (cada um inteiro: excertos de Gregório Magno)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Excertos de Gregório Magno (Moralia in Iob, Homilias in Ezechielem e in Evangelia, Dialogi, Regula pastoralis…) reunidos por Paterius sob um '
            'versículo do Êxodo (o título); cada excerto traz «ex Moral. lib. N» ou «Ex hom. N, in Ezech.» no começo ou na nota de Migne. «Item unde supra» '
            'continua o capítulo anterior. Texto da PL no Corpus Corporum, com colunas «[col. …]» e as notas de Migne («(Exod. VIII, 21)», numeração da Vulgata).')
    C.gravar(cap, 'paterio-liber-testimoniorum-in-exodum', 'Paterius, Liber testimoniorum: Êxodo (excertos de Gregório Magno)', campos, corpo, nota)
    narq += 1
C.pista(2, GRUPO, 'Paterius, L. II, cap. II (PL 79, 723–724): Moisés no deserto e a sarça («Dum de appetenda mentis quiete…», Gregório): cortado em Êx 3.')
print(narq, 'arquivos:', [c for c in C.CAPS if por[c]])
C.gravar_extras(GRUPO)
C.finalizar()
