"""Ruperto de Deutz (c. 1075–1129), De victoria Verbi Dei (PL 169, 1215–1502), os trechos sobre I Macabeus, por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1mc-lat-ruperto.py

Texto 10885 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RupTui.DeViVeD; cache já em pesquisa/cache/ester). Não é comentário corrido a I Macabeus: os livros IX e X da obra
tratam do reino dos gregos (Daniel 8 e 11) e dos Macabeus. Três trechos inteiros, cortados pelos títulos de capítulo:
- cap. 1 de I Mc: livro IX, capp. XI–XXVII («Quomodo regnum Graecorum originem coeperit» até «Parvam Dei iram placari posse…»; Alexandre, Antíoco Epifânio, o templo profanado);
- cap. 4: livro X, cap. III («Quanta fuerit laetitia templi emundati et renovati»);
- cap. 8: livro X, cap. XXVI («Machabaeos societatem cum Romanis inire non debuisse»).
Os capp. XXVIII–XXXII do livro IX (os sete irmãos) e os do livro X sobre o prólogo (II Mc 1) são de II Macabeus e ficam de fora.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1macabeus_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '1mc-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
IDNO = 10885
URL = C.cc_url(IDNO)
GRUPO = 'lat-ruperto'
L = C.cc_linhas(IDNO)


def achar(padrao, de=0):
    return next(i for i in range(de, len(L)) if re.match(padrao, L[i]))


a1 = achar(r'^\s+CAPUT XI\. Quomodo regnum Graecorum', achar(r'^\s+LIBER NONUS'))
b1 = achar(r'^\s+CAPUT XXVIII\. Mulierem in utero', a1)
a4 = achar(r'^\s+CAPUT III\. Quanta fuerit laetitia templi', b1)
b4 = achar(r'^\s+CAPUT IV\. Quam sedulo flagitaverit', a4)
a8 = achar(r'^\s+CAPUT XXVI\. Machabaeos societatem', b4)
b8 = achar(r'^\s+LIBER UNDECIMUS', a8)
TRECHOS = {
    1: (a1, b1, 'livro IX, capp. XI–XXVII (Alexandre e a divisão do reino; Antíoco Epifânio, o templo profanado, o culto gentílico imposto)'),
    4: (a4, b4, 'livro X, cap. III (a alegria pelo templo purificado e renovado)'),
    8: (a8, b8, 'livro X, cap. XXVI (os Macabeus não deviam ter feito aliança com os romanos)'),
}
for cap in C.CAPS:
    if cap not in TRECHOS:
        continue
    a, b, desc = TRECHOS[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Ruperto de Deutz (c. 1075–1129)',
        'Obra': 'De victoria Verbi Dei',
        'Passagem': f'1 Mc {cap} (Vulgata): {desc}',
        'Edição': C.edicao_pl(169, corpo),
        'Fonte': URL,
        'Cobre': 'só os capítulos de Ruperto indicados acima, inteiros; não é comentário corrido a I Macabeus (corte pelos títulos de capítulo, exato quanto ao trecho; a escolha do trecho é minha, conferir)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'ruperto-de-victoria-verbi-dei-i-machabaeorum', 'Ruperto de Deutz, De victoria Verbi Dei (trechos sobre I Macabeus)', campos, corpo,
             'Obra teológico-histórica (c. 1124, a pedido do abade Cuno de Siegburg): os Macabeus como vitória do Verbo de Deus contra o dragão de sete cabeças (Apocalipse), '
             'com a leitura de Daniel 8 e 11 e de Hebreus 11. ' + C.NUMERACAO)
    print('1 Mc', cap, b - a)
C.pista(1, GRUPO, 'Ruperto de Deutz, De victoria Verbi Dei, livro IX, capp. XXVIII–XXXII: os sete irmãos e a mãe (II Mc 7), não I Macabeus; livro X, capp. IV–XXV: o prólogo de II Mc (cartas aos judeus do Egito): '
           f'{URL}')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, '1mc-lat-ruperto.py', 'Ruperto de Deutz, De victoria Verbi Dei (PL 169, Corpus 10885): trechos IX 11–27, X 3 e X 26', ['ruperto-de-victoria-verbi-dei-i-machabaeorum'],
            'só 3 trechos (caps. 1, 4, 8); não é comentário corrido; corte pelos títulos de capítulo')
