"""Isidoro de Sevilha (c. 560–636), Prooemia in libros Veteris ac Novi Testamenti, «De Machabaeis» (§ 85; PL 83, 175), para I Macabeus.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1mc-lat-isidoro.py

Texto 8215 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.IsiHis.PrInLiV; cache em pesquisa/cache/ester). Cinco linhas de introdução ao livro (cânon, conteúdo): vão só ao cap. 1.
O trecho «De Machabaeis» das Quaestiones in Vetus Testamentum (idno 21433) trata dos sete irmãos e da mãe (II Mc 7): fica como pista.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1macabeus_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1mc-lat-comum.py'))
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
    'Passagem': 'Introdução ao livro dos Macabeus (Prooemia, § 85), para 1 Mc 1',
    'Edição': C.edicao_pl(83, corpo),
    'Fonte': URL,
    'Cobre': 'o parágrafo inteiro sobre os Macabeus (cânon e conteúdo); texto curto, só introdução ao livro',
    'Oriental': 'não',
    'Língua': 'la',
}
C.gravar(1, 'isidoro-prooemia-de-machabaeis', 'Isidoro de Sevilha, Prooemia: De Machabaeis', campos, corpo,
         'Diz que os livros dos Macabeus não estão no cânon hebraico mas a Igreja os conta entre os divinos; resume o conteúdo (guerras, o combate no sábado, a aliança com os romanos). ' + C.NUMERACAO)
C.pista(1, GRUPO, f'Isidoro, Quaestiones in Vetus Testamentum, «De Machabaeis» (Corpus idno 21433; PL 83, 423–424): os sete irmãos e a mãe sob Antíoco (II Mc 7), figura da Igreja e dos mártires; é de II Macabeus.')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, '1mc-lat-isidoro.py', 'Isidoro, Prooemia «De Machabaeis» (PL 83, Corpus 8215)', ['isidoro-prooemia-de-machabaeis'], 'só 1 parágrafo, cap. 1')
