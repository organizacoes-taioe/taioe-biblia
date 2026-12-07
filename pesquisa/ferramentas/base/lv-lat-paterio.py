"""Paterius, Liber testimoniorum III «De Testimoniis libri Levitici» (excertos de Gregório Magno; PL 79, 753–~775), por capítulo do Levítico.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/lv-lat-paterio.py

Baixa UMA vez o texto 8106 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.PaNoGrI.ExVeAcN; a Expositio Veteris ac Novi Testamenti inteira; cópia do cache do Êxodo)
e grava levitico/<ccc>/base/paterio-testimonia-in-leviticum.md. O livro III tem só 15 capítulos curtos («CAP. N.-- título», um versículo-título e o excerto de Gregório
com a nota de Migne «(Levit. V, 7)» ou «Moral. l. IX»; Moralia, Hom. in Ezech., Reg. past.). Mapa (NV; as referências de Paterius são da Vulgata): 1 → Lv 1,6-8 (1); 2–4 → 5 (o juramento
5,4; a rola e a pomba 5,7; mesma fonte); 5 → 6 (o fogo no altar, Vulg. 6,12 = NV 6,5); 6 → 6 (a oblação de sêmola, Vulg. 6,21 = NV 6,14); 7–8 → 7 (a cauda 7,3; o braço direito 7,32); 9–10 → 11
(peixes sem barbatanas, 11,9-12); 11 → 13 (13,57); 12 → 15 (o fluxo, 15,2); 13 → 19 (19,14); 14 → 19 (19,23, as árvores frutíferas); 15 → 21 (21,17-21, o defeito do sacerdote).
Os capítulos «Item unde supra» (4, 6, 10) seguem o do cabeçalho anterior.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _levitico_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.PaNoGrI.ExVeAcN'
GRUPO = 'latinos-paterio'
MAPA = {1: [1], 2: [5], 3: [5], 4: [5], 5: [6], 6: [6], 7: [7, 3], 8: [7], 9: [11], 10: [11], 11: [13], 12: [15], 13: [19], 14: [19], 15: [21]}
L = C.cc_linhas(8106)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s+LIBER TERTIUS\. De Testimoniis libri Levitici', l))
a1 = next(i for i, l in enumerate(L) if i > a0 and re.match(r'^\s+LIBER QUARTUS', l))
ini = {}
for i in range(a0, a1):
    m = re.match(r'^\s+CAP(?:UT|\.) (PRIMUM|[IVXL]+)\.--', L[i])
    if m:
        ini.setdefault(1 if m.group(1) == 'PRIMUM' else C.romano(m.group(1)), i)
assert sorted(ini) == list(range(1, 16)), sorted(ini)
fim = {n: (ini[n + 1] if n < 15 else a1) for n in ini}
por = {c: [] for c in C.CAPS}
for n, caps in MAPA.items():
    for c in caps:
        por[c].append(n)
narq = 0
for cap in C.CAPS:
    if not por[cap]:
        C.ausente(cap, GRUPO, f'Paterius, Liber testimoniorum III (Levítico): nenhum dos 15 capítulos trata de Lv {cap} (só Lv 1, 3, 5–7, 11, 13, 15, 19, 21).')
        continue
    corpo = '\n\n'.join(f'**[Paterius, Test. libri Levitici, cap. {n}]**\n\n' + C.cortar(L, ini[n], fim[n]) for n in por[cap])
    campos = {
        'Autor': 'Paterius, notário de São Gregório Magno (séc. VI–VII); excertos de Gregório (Moralia, Hom. in Ezech., Reg. past.)',
        'Obra': 'Liber testimoniorum, livro III: De Testimoniis libri Levitici (Expositio Veteris ac Novi Testamenti)',
        'Passagem': f'Lv {cap}; ' + ', '.join(f'cap. {n}' for n in por[cap]),
        'Edição': C.edicao_pl(79, corpo),
        'Fonte': URL,
        'Cobre': 'os capítulos curtos de Paterius cujo versículo-título cai neste capítulo; cada um inteiro' + ('; o cap. 7 (a cauda, Lv 3,9 e 7,3) vai também em Lv 3' if cap == 3 else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Antologia: Paterius reúne trechos de Gregório Magno que comentam cada versículo (o autor do texto é Gregório; a seleção, de Paterius). '
            'Referências da Vulgata (Vulg. 6,12 = NV 6,5; 6,21 = NV 6,14; 7,33 = NV 7,32). Texto da PL no Corpus Corporum, com colunas «[col. …]» e as notas de Migne (onde Gregório diz a obra).')
    C.gravar(cap, 'paterio-testimonia-in-leviticum', 'Paterius, Liber testimoniorum III (Levítico)', campos, corpo, nota)
    narq += 1
print(narq, 'arquivos:', [c for c in C.CAPS if por[c]])
C.pista(1, GRUPO, 'Gregório Magno, Moralia in Iob I, 36 (Lv 1,6-8: o sacrifício aberto em partes) e Reg. past. II, 3 (Lv 21,17-20: os defeitos do sacerdote): ver Paterius; texto original não conferido fora da compilação.')
C.pista(21, GRUPO, 'Gregório Magno, Regula pastoralis I, 11 (PL 77): os defeitos do sacerdote (Lv 21,17-20), a base do cap. 15 de Paterius. Não conferido no Corpus.')
C.gravar_extras(GRUPO)
C.finalizar()
