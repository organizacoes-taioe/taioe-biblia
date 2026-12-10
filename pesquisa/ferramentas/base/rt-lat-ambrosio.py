"""Santo Ambrósio, as passagens longas sobre Rute: Expositio Evangelii secundum Lucam III §§30–35 (PL 15, 1601–1604), De fide III (V) §§69–70 (PL 16, 603–604) e De viduis VI §§33–34 (PL 16, 244–245).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-lat-ambrosio.py

Textos do Corpus Corporum: 6965 (Exp. Luc.; https://mlat.uzh.ch/browser?text=6965), 21369 (De fide), 6977 (De viduis). O grupo `modernos` (rt-mod-ambrosio.py) já tem só 1 parágrafo da Exp. Luc. em Rt 3
(col. 1602C); aqui entra o trecho inteiro sobre Rute (Rute na genealogia de Cristo, Lc 3), cortado pelos §§ e pelas notas de Migne «(Ruth. I)…(Ruth. IV)». Nomes de arquivo distintos dos do modernos.
Corte: Exp. Luc. §30–31 = Rt 1 (Dt 23,3; Orpha e Ruth; «Quocumque»), §32 = Rt 2 (respigar, Rt 2,17), Rt 3 (Rt 3,10) e Rt 4 (o calçado), §§33–35 = Rt 4 (a bênção dos anciãos, Rt 4,11-13; o calçado; Belém e Éfrata).
De fide: §§69–70 = Rt 4 (o calçado; Ruth colhe os feixes, Rt 2). De viduis §33 = Rt 1 e Rt 2 (Noemi sustentada pela nora que respiga), §34 só o fim.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

GRUPO = 'lat-ambrosio'
AUT = 'Santo Ambrósio de Milão (c. 340–397)'


def achar(L, rx, de=0):
    return next(i for i in range(de, len(L)) if re.search(rx, L[i]))


# --- Expositio Evangelii secundum Lucam, livro III
L = C.cc_linhas(6965)
a30 = achar(L, r'30\. Si igitur Thamar')
a31 = achar(L, r'31\. Etenim cum Israelitas', a30)
a32 = achar(L, r'32\. Refert autem advertere', a31)
a33 = achar(L, r'33\. Denique in typo has', a32)
a36 = achar(L, r'36\. Neque tamen abnuo', a33)
faixas = {1: (a30, a32), 2: (a32, a33), 3: (a32, a33), 4: (a32, a36)}
nota_l = ('Passagem do comentário a Lc 3 (a genealogia): Ambrósio explica por que Mateus nomeia Tamar e Rute (Moabita, proibida por Dt 23,3) e conta a história de Rute em resumo, '
          'com as chamadas de Migne «(Ruth. I)» a «(Ruth. IV)». O corte é por parágrafo (§) e aproximado: o §32 reúne Rt 2,17, 3,10 e 4,7 e vai nos três capítulos. '
          'O trecho abre com o §30 (Rute na genealogia), que serve a todo o livro.')
for cap, (x, y) in faixas.items():
    corpo = C.cortar(L, x, y)
    campos = {'Autor': AUT, 'Obra': 'Expositio Evangelii secundum Lucam, livro III (§§30–35, sobre Rute na genealogia)', 'Passagem': f'Rt {cap}; Exp. Luc. III, ' + ('§§30–31' if cap == 1 else '§32' if cap in (2, 3) else '§§32–35'),
              'Edição': C.edicao_pl(15, corpo), 'Fonte': 'https://mlat.uzh.ch/browser?text=6965 (Corpus Corporum, PL 15)',
              'Cobre': 'os parágrafos que tratam de Rute neste capítulo, inteiros (corte por §, aproximado)', 'Oriental': 'não', 'Língua': 'la'}
    C.gravar(cap, 'ambrosio-expositio-lucam-iii-ruth', 'Santo Ambrósio, Expositio Evangelii secundum Lucam III (Rute na genealogia)', campos, corpo, nota_l)

# --- De fide, livro III, cap. V (§§69-70)
L = C.cc_linhas(21369)
x = achar(L, r'^\s+69\.\s*$', 4600)
y = achar(L, r'^\s+71\.\s*$', x)
corpo = C.cortar(L, x, y)
campos = {'Autor': AUT, 'Obra': 'De fide ad Gratianum, livro III (cap. V «Alias»), §§69–70', 'Passagem': 'Rt 4 (o calçado de Rt 4,5-7, e Rt 2: Ruth colhe feixes)',
          'Edição': C.edicao_pl(16, corpo), 'Fonte': 'https://mlat.uzh.ch/browser?text=21369 (Corpus Corporum, PL 16)',
          'Cobre': 'os dois parágrafos sobre Rute, inteiros', 'Oriental': 'não', 'Língua': 'la'}
C.gravar(4, 'ambrosio-de-fide-iii-ruth', 'Santo Ambrósio, De fide III, §§69–70 (o calçado de Rute)', campos, corpo,
         'Rute como figura da Igreja, esposa de Cristo, o único esposo que não tem de tirar o calçado (Moisés e Josué sim). Ambrósio remete a este texto na Exp. Luc. III §32. O tipo do calçado de Rt 4,7 é o ponto.')

# --- De viduis, cap. VI §33
L = C.cc_linhas(6977)
x = achar(L, r'^\s+33\.\s*$', 500)
y = achar(L, r'^\s+34\.\s*$', x)
corpo = C.cortar(L, x, y)
for cap in (1, 2):
    campos = {'Autor': AUT, 'Obra': 'De viduis, cap. VI, §33 (Noemi e Ruth)', 'Passagem': f'Rt {cap} (' + ('a perda de marido e filhos, Rt 1,5' if cap == 1 else 'a nora que respiga e sustenta a sogra, Rt 2,2ss') + ')',
              'Edição': C.edicao_pl(16, corpo), 'Fonte': 'https://mlat.uzh.ch/browser?text=6977 (Corpus Corporum, PL 16)',
              'Cobre': 'o §33 inteiro (um parágrafo)', 'Oriental': 'não', 'Língua': 'la'}
    C.gravar(cap, 'ambrosio-de-viduis-vi-ruth', 'Santo Ambrósio, De viduis VI §33 (Noemi e Ruth)', campos, corpo,
             'Exemplo para as viúvas: Noemi, sustentada pela nora, que educou bem. Passagem curta; o resto do cap. VI é sobre as lágrimas.')
for cap in (3,):
    C.ausente(cap, GRUPO, 'Ambrósio, De viduis VI §33 e De fide III §§69–70: só Rt 1, 2 e 4; nada específico sobre Rt 3 (só a Exp. Luc. §32 cita Rt 3,10).')
C.gravar_extras(GRUPO)
C.finalizar()
print('ok')
