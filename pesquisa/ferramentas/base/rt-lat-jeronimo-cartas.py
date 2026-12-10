"""São Jerônimo, as Cartas que falam de Rute: Ep. 39 §4 (a Paula), Ep. 53 §8 (a Paulino), Ep. 54 §17 (a Fúria) e Ep. 108 §31 (Epitáfio de Paula) (PL 22), por capítulo de Rute.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-lat-jeronimo-cartas.py

Texto 7132 do Corpus Corporum (Epistolae, PL 22; https://mlat.uzh.ch/browser?text=7132). Os §§ são os do texto do Corpus (numeração de Migne). Todas as passagens são sobre Rt 1 (Noemi e Ruth; «Populus tuus, populus meus»;
Is 16,1 «emitte agnum… de petra deserti» como cumprido em Ruth); a Ep. 53 §8 resume o livro (Ruth Moabitis Isaiae explet vaticinium) e entra por inteiro (janela de linhas, não o § todo).
Corte por § (ou janela de linhas, ver «Cobre»). As cartas de Jerônimo que só citam Rute em lista (Ep. 62 §1 «Ruth et Esther et Judith»; Ep. 71 §2) vão em _pistas.
O grupo `modernos` cobre outras obras de Jerônimo (Adv. Jovinianum, Comm. in Isaiam, in Matthaeum, in Osee: rt-mod-jeronimo.py); aqui só as Cartas (nome de arquivo distinto).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

GRUPO = 'lat-jeronimo-cartas'
L = C.cc_linhas(7132)
SEC = re.compile(r'^\s+\d+\.\s*$')


def secao(i):
    a = i
    while a > 0 and not SEC.match(L[a]):
        a -= 1
    b = i + 1
    while b < len(L) and not SEC.match(L[b]) and not re.match(r'^\s+EPISTOLA', L[b]):
        b += 1
    return a, b


def lin(txt, de=0):
    return next(i for i in range(de, len(L)) if txt in L[i])


itens = [
    # (arquivo, titulo, obra, passagem, texto de busca, janela (None = § inteiro), nota)
    ('jeronimo-ep-39-a-paula-ruth', 'São Jerônimo, Epístola 39 (a Paula, sobre a morte de Blesila), §4', 'Epistola XXXIX ad Paulam, §4 (consolação: Noemi e Ruth)',
     'Rt 1,5-16 (Noemi perde marido e filhos; Ruth não deixa a sogra)', 'Nam et Noemi famem fugiens', None,
     'Exemplo de consolação: Noemi privada de marido e filhos, e Ruth, a estrangeira, ao lado dela; «Ex ejus semine Christus oritur». O § traz também Jó e Melânia; o trecho de Rute é o começo.'),
    ('jeronimo-ep-53-a-paulino-ruth', 'São Jerônimo, Epístola 53 (a Paulino), §8, sobre Rute', 'Epistola LIII ad Paulinum, §8 (os livros do AT; Rute)',
     'Rt 1–4 em resumo («Ruth Moabitis Isaiae explet vaticinium», Is 16,1)', 'Ruth Moabitis. Isaiae explet', 6,
     'Resumo de um livro inteiro em uma linha (Rute cumpre Is 16,1: «Emitte agnum… de petra deserti»), no meio da revista dos livros do AT. Janela de linhas (±6), não o § todo.'),
    ('jeronimo-ep-54-a-furia-ruth', 'São Jerônimo, Epístola 54 (a Fúria), §17, sobre Noemi', 'Epistola LIV ad Furiam, §17 (viúvas da Escritura: Noemi)',
     'Rt 1,3-22 (Noemi viúva volta à pátria; Ruth, a nora moabita; Is 16,1)', 'Noemi (quae nobiscum sonat', None,
     'Noemi (παρακεκλημένη, «consolada») como exemplo de viúva casta; a nora moabita e Is 16,1 de novo. O § começa com Débora; o trecho de Rute está no meio. O número «17» é o do texto do Corpus (Migne).'),
    ('jeronimo-ep-108-epitafio-de-paula-ruth', 'São Jerônimo, Epístola 108 (Epitáfio de Paula, a Eustóquio), §31, sobre Noemi', 'Epistola CVIII ad Eustochium, §31 (Epitáfio de Paula; «ad veram Noemi»)',
     'Rt 1,16 («Populus tuus, populus meus, et Deus tuus, Deus meus»)', 'dicit ad veram', None,
     'Paula, «de parvula Bethleem coelestia regna conscendens», diz «ad veram Noemi: Populus tuus, populus meus, et Deus tuus, Deus meus»: Rt 1,16 posto na boca de Paula ao entrar no Céu (a «verdadeira Noemi» não é nomeada). §31 do texto do Corpus; o § fala de Eustóquio e do martírio de Paula, o trecho de Rute é o fim.'),
]
for arq, tit, obra, pas, busca, jan, nota in itens:
    i = lin(busca)
    if jan:
        x, y = max(0, i - jan), i + jan
        cobre = f'o trecho em torno da menção (janela de linhas ±{jan}), aproximado'
    else:
        x, y = secao(i)
        cobre = 'o parágrafo (§) inteiro em que Jerônimo trata de Rute'
    corpo = C.cortar(L, x, y)
    campos = {'Autor': 'São Jerônimo (c. 347–420)', 'Obra': obra, 'Passagem': pas, 'Edição': C.edicao_pl(22, corpo), 'Fonte': 'https://mlat.uzh.ch/browser?text=7132 (Corpus Corporum, PL 22)',
              'Cobre': cobre, 'Oriental': 'não', 'Língua': 'la'}
    C.gravar(1, arq, tit, campos, corpo, nota)
    print(arq, y - x, 'linhas')
C.pista(1, GRUPO, 'Jerônimo, Epistola LXII ad Tranquillinum §1 (PL 22, col. ~?): lista «Ruth et Esther et Judith tantae gloriae sunt, ut sacris voluminibus nomina indiderint» (Corpus 7132, linha 13990): só citação de passagem')
C.pista(1, GRUPO, 'Jerônimo, Epistola LXXI ad Lucinium §2 (Corpus 7132, linha 16340): «Ruth in lacrymas verba prorumpunt»: citação fraca')
C.pista(1, GRUPO, 'Jerônimo, De nominibus Hebraicis (Corpus 21373; PL 23) e Liber nominum, nomes de Rute (Booz, Noemi, Orpha, Ruth: interpretações): não cortado')
for cap in (2, 3, 4):
    C.ausente(cap, GRUPO, f'Jerônimo, Cartas (Ep. 39, 53, 54, 108): só citam Rt 1 e o conjunto do livro; nada sobre Rt {cap}.')
C.gravar_extras(GRUPO)
C.finalizar()
