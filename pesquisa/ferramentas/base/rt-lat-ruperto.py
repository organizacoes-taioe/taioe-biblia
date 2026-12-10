"""Ruperto de Deutz, De Trinitate et operibus eius, In libros Ruth (caps. XXVIII–XXIX do «In librum Judicum» no Corpus; PL 167, 1057–1060), por capítulo de Rute.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-lat-ruperto.py

Texto 10873 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrOp; já baixado para Juízes). Depois do cap. XXVII (Jz 17–21) vêm dois capítulos curtos sobre Rute:
XXVIII «De Ruth Moabitide… petra deserti» (Rt 1,1; a genealogia de Cristo, Is 16,1) e XXIX «De Elimelech et uxore ejus» (Rt 1,2 e Par I 4,22-23); acabam antes de «IN LIBROS REGUM».
Ruperto não comenta o resto de Rute (Rt 2–4 sem texto; o cap. XXVIII toca Obed e Booz de passagem).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrOp'
GRUPO = 'lat-ruperto'
L = C.cc_linhas(10873)
a = next(i for i, l in enumerate(L) if re.match(r'^\s+CAPUT XXVIII\. \d+ De Ruth Moabitide', l))
b = next(i for i, l in enumerate(L) if i > a and re.match(r'^\s+IN LIBROS REGUM', l))
corpo = C.cortar(L, a, b)
campos = {
    'Autor': 'Ruperto de Deutz (c. 1075–1129)',
    'Obra': 'De Trinitate et operibus eius, In libros Ruth (caps. XXVIII–XXIX do «In librum Judicum»)',
    'Passagem': 'Rt 1,1-2 (Elimelech e Noemi; Ruth «petra deserti», Is 16,1; Par I 4,22-23)',
    'Edição': C.edicao_pl(167, corpo),
    'Fonte': URL,
    'Cobre': 'os dois capítulos que Ruperto dedica a Rute, inteiros (~100 linhas); só tratam de Rt 1,1-2 e da genealogia de Cristo',
    'Oriental': 'não',
    'Língua': 'la',
}
nota = ('Ruperto lê Rute como a recuperação da geração de Cristo por meio de uma estrangeira (Ruth = «petra deserti» de Is 16,1) e cita Is 1,9 («nisi Dominus exercituum reliquisset semen»). '
        'Depois do cap. XXIX o livro passa a «In libros Regum». Texto da PL revisto no Corpus Corporum, com colunas e as notas de Migne.')
C.gravar(1, 'ruperto-de-trinitate-in-ruth', 'Ruperto de Deutz, De Trinitate et operibus eius, In libros Ruth', campos, corpo, nota)
for cap in (2, 3, 4):
    C.ausente(cap, GRUPO, f'Ruperto de Deutz, De Trinitate, In Ruth (caps. XXVIII–XXIX): só Rt 1,1-2; nada sobre Rt {cap} (menção de Obed e Booz em Rt 4 só de passagem, no cap. XXVIII).')
# segundo trecho: In Deuteronomium, cap. XXXVI (Dt 25,5-10, a lei do levirato) acaba em Rute e Booz (Rt 4)
x = next(i for i, l in enumerate(L) if re.match(r'^\s+CAPUT XXXVI\. De eo quod ait: « Uxorem defuncti', l))
y = next(i for i, l in enumerate(L) if i > x and re.match(r'^\s+CAPUT XXXVII\.', l))
c2 = C.cortar(L, x, y)
campos2 = {
    'Autor': 'Ruperto de Deutz (c. 1075–1129)',
    'Obra': 'De Trinitate et operibus eius, In Deuteronomium, cap. XXXVI («Et de Ruth Moabitide, qua genitus est Obed»)',
    'Passagem': 'Rt 4,1-12 (o parente que cede, o calçado, Booz) lido a partir de Dt 25,5-10',
    'Edição': C.edicao_pl(167, c2),
    'Fonte': URL,
    'Cobre': 'o capítulo XXXVI inteiro do In Deuteronomium (Dt 25,5-10 e o caso de Ruth e Booz); só a segunda metade trata de Rute',
    'Oriental': 'não',
    'Língua': 'la',
}
C.gravar(4, 'ruperto-de-trinitate-in-deut-xxxvi-ruth', 'Ruperto de Deutz, De Trinitate, In Deuteronomium cap. XXXVI (Ruth e Booz)', campos2, c2,
         'Não é In Ruth: é a lei do levirato (Dt 25) em que Ruperto acha a abertura para a gentilidade na genealogia de Cristo (Ruth, Booz, o parente mais próximo).')
C.pista(1, GRUPO, 'Ruperto, De Trinitate (CC 10873), nota «(Ruth. IV; Matth. I)» na linha ~10330 (In Exodum cap. XXIII, genealogia Juda–Naasson): só de passagem')
C.pista(4, GRUPO, 'Ruperto, Commentarius in Matthaeum (CC 10879, 7 menções; a genealogia de Mt 1 com Ruth) e De divinis officiis (CC 10897, 3 menções): não cortados')
print(len(corpo.split('\n')), 'linhas')
C.gravar_extras(GRUPO)
C.finalizar()
