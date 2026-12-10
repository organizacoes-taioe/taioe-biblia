"""Dionísio Cartuxo (1402–1471), Enarratio in librum Ruth (Enarrationes piae ac eruditae in libros Iosuae, Iudicum, Ruth…, 1552), por capítulo de Rute.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-lat-dionisio.py

Baixa UMA vez o OCR do Google Books/archive.org (https://archive.org/details/bub_gb_BmY0Bu32zqUC ; .../download/bub_gb_BmY0Bu32zqUC/bub_gb_BmY0Bu32zqUC_djvu.txt, 3,8 MB) para
pesquisa/cache/rute/dionisio_1552_djvu.txt. A «Enarratio in librum Ruth» ocupa as linhas (base 1) ~11478–12427 (abre com a PRAEFATIO e vem logo depois da «In Iudicum Enarratio»;
termina antes da «In primum librum Samuelis… Proœmium»), com «Articuli» por capítulo (Elucidatio literalis cap. 1 a 4, mais a leitura alegórica e moral).
Cortes: Rt 1 = Praefatio + cap. 1 (linhas 11478–11855); Rt 2 = «Elucidatio literalis cap. 2 (Erat autem viro Elimelech consanguineus)» (11856–12017); Rt 3 = cap. 3 (12018–12195); Rt 4 = cap. 4 (12196–12427).
O OCR (tipo do séc. XVI, «s» longo lido como «f», abreviaturas) é RUIM: muitas palavras estropiadas, mas a estrutura se segue; conferir na imagem antes de citar.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

URL = 'https://archive.org/details/bub_gb_BmY0Bu32zqUC'
OCR = 'https://archive.org/download/bub_gb_BmY0Bu32zqUC/bub_gb_BmY0Bu32zqUC_djvu.txt'
GRUPO = 'lat-dionisio'
p = C.baixar(OCR, 'dionisio_1552_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')


def lin(rx, de=0):
    return next(i for i in range(de, len(L)) if re.search(rx, L[i]))


ini = lin(r'IN\s+LIBRVM\s+RVTH,?\s+ENARRATIO', 11000)
c2 = lin(r'literalis\s*cap\.\s*\S\.\s*Er', ini)
c3 = lin(r'Explanatio\s*Cap\.\s*j', c2)
c4 = lin(r'literalis\s*cap\.\s*4\.', c3)
fim = lin(r'D\S\s+DIONYSII\s+CARTHV', c4 + 100)
assert 11000 < ini < c2 < c3 < c4 < fim < 12700, (ini, c2, c3, c4, fim)
ini = max(0, ini - 2)
lim = {1: (ini, c2), 2: (c2, c3), 3: (c3, c4), 4: (c4, fim)}
for cap, (a, b) in lim.items():
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Dionísio Cartuxo (1402–1471)',
        'Obra': 'Enarratio in librum Ruth (Enarrationes piae ac eruditae in libros Iosuae, Iudicum, Ruth, Regum…)' + (' (Praefatio + cap. I)' if cap == 1 else ''),
        'Passagem': f'Rt {cap}',
        'Edição': 'Colônia/Paris(?), 1552 (digitalização Google Books; folhas ~134–147: a conferir na imagem)',
        'Fonte': URL,
        'Cobre': 'o comentário ao capítulo, inteiro: elucidação literal, depois alegórica e moral' + ('; o Prefácio do livro vai junto' if cap == 1 else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('OCR ruim (tipo do séc. XVI: «s» longo lido como «f», abreviaturas estropiadas; cabeçalhos e notas marginais misturados): conferir na imagem antes de citar. '
            'Comentário em «Articuli» (literal, alegórico, moral) de um cartuxo do séc. XV; cita Jerônimo, Agostinho, Ambrósio, Josefo, Nicolau de Lira.')
    C.gravar(cap, 'dionisio-cartuxo-enarratio-in-ruth', 'Dionísio Cartuxo, Enarratio in librum Ruth', campos, corpo, nota)
    print(f'Rt {cap}: linhas {a+1}-{b}, {corpo.count(chr(10))} linhas')
C.gravar_extras(GRUPO)
C.finalizar()
