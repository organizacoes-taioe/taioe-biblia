"""Isidoro de Sevilha (c. 560–636) sobre os Macabeus, para II Macabeus: (a) Prooemia in libros Veteris ac Novi Testamenti, «De Machabaeis» (§ 85; PL 83, 175; cap. 1, introdução ao livro)
e (b) Quaestiones in Vetus Testamentum, «De Machabaeis» (PL 83, 423–424; cap. 7: os sete irmãos e a mãe, a Igreja que se alegra nos mártires).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2mc-lat-isidoro.py

Prooemia: Corpus Corporum 8215 (https://mlat.uzh.ch/browser/cps_2.IsiHis.PrInLiV), um parágrafo sobre os dois livros (o mesmo do livro I). Quaestiones: Corpus 21433 (https://mlat.uzh.ch/browser/cps_2.IsiHis.QuInVeT).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2mc-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
GRUPO = 'lat-isidoro'
URL = C.cc_url(8215)
L = C.cc_linhas(8215)
a = next(i for i, l in enumerate(L) if re.match(r'^\s+De Machabaeis\.', l))
b = next(i for i in range(a + 1, a + 40) if re.match(r'^\s+De quatuor Evangeliis', L[i]))
corpo = C.cortar(L, a, b)
campos = {
    'Autor': 'Isidoro de Sevilha (c. 560–636)',
    'Obra': 'Prooemia in libros Veteris ac Novi Testamenti, «De Machabaeis»',
    'Passagem': 'Introdução aos livros dos Macabeus (Prooemia, § 85), para 2 Mc (o mesmo parágrafo serve aos dois livros)',
    'Edição': C.edicao_pl(83, corpo),
    'Fonte': URL,
    'Cobre': 'o parágrafo inteiro sobre os Macabeus (cânon e conteúdo); texto curto, só introdução, geral aos dois livros; posto no cap. 1',
    'Oriental': 'não',
    'Língua': 'la',
}
C.gravar(1, 'isidoro-prooemia-de-machabaeis', 'Isidoro de Sevilha, Prooemia: De Machabaeis', campos, corpo,
         'Diz que os livros dos Macabeus não estão no cânon hebraico mas a Igreja os conta entre os divinos; resume o conteúdo (guerras, o combate no sábado, a aliança com os romanos: é sobretudo I Macabeus). ' + C.NUMERACAO)
URL2 = C.cc_url(21433)
L2 = C.cc_linhas(21433)
a2 = next(i for i, l in enumerate(L2) if re.match(r'^\s+DE MACHABAEIS\.', l))
f2 = next(i for i in range(a2, a2 + 60) if '307: (I. Cor. X)' in L2[i])
corpo2 = C.cortar(L2, a2, f2 + 1)
campos2 = {
    'Autor': 'Isidoro de Sevilha (c. 560–636)',
    'Obra': 'Quaestiones in Vetus Testamentum, «De Machabaeis»',
    'Passagem': '2 Mc 7 (a mãe e os sete irmãos sob Antíoco; Vulgata)',
    'Edição': C.edicao_pl(83, corpo2),
    'Fonte': URL2,
    'Cobre': 'o capítulo «De Machabaeis» inteiro (três parágrafos): os sete irmãos e a mãe como figura da Igreja e dos mártires; corte exato pelo título',
    'Oriental': 'não',
    'Língua': 'la',
}
C.gravar(7, 'isidoro-quaestiones-de-machabaeis', 'Isidoro de Sevilha, Quaestiones in Vetus Testamentum: De Machabaeis', campos2, corpo2,
         'Leitura alegórica de 2 Mc 7: a mãe pia que exorta à glória da paixão = a Igreja, que se alegra nos mártires (o «Espírito setiforme»); depois a justificativa da leitura figurada do AT (1 Cor 10,11). ' + C.NUMERACAO)
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, '2mc-lat-isidoro.py', 'Isidoro: Prooemia «De Machabaeis» (PL 83, Corpus 8215; cap. 1) e Quaestiones in VT «De Machabaeis» (Corpus 21433; cap. 7)', ['isidoro-prooemia-de-machabaeis', 'isidoro-quaestiones-de-machabaeis'], 'dois trechos curtos, caps. 1 e 7')
