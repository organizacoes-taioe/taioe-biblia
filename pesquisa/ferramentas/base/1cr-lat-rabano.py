"""Rábano Mauro, Commentaria in Paralipomena (PL 109, 279–540), Livros I–II (= 1 Crônicas), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1cr-lat-rabano.py

Texto 8903 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RabMau.CoInPa). Os Livros I e II (caput I–XV e XVI–XXIX) seguem a numeração da Vulgata = NV
(conferido por 4-gramas da NV: cada caput cai no capítulo de mesmo número); os Livros III e IV são 2 Crônicas (fora). Corte exato pelos «CAPUT».
O prólogo a Luís, o Piedoso, e a apresentação do Livro II ficam de fora do corte (ver pista no cap. 1).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1cronicas_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.RabMau.CoInPa'
GRUPO = 'lat-rabano'
L = C.cc_linhas(8903)
ini0 = next(i for i, l in enumerate(L) if 'INCIPIT EXPOSITIO IN PARALIPOMENA' in l)
fim = next(i for i, l in enumerate(L) if re.match(r'^\s+LIBER TERTIUS', l))
caps = [i for i in range(ini0, fim) if re.match(r'^\s+CAPUT ', L[i])]
assert len(caps) == 29, len(caps)
bounds = caps + [fim]
seg = {k: (a, b) for k, (a, b) in enumerate(zip(bounds, bounds[1:]), 1)}
seg[1] = (ini0, seg[1][1])
for cap in C.CAPS:
    a, b = seg[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Rábano Mauro (c. 780–856)',
        'Obra': 'Commentaria in Paralipomena, Livros I–II (= 1 Crônicas)',
        'Passagem': f'1 Cr {cap} (Rábano, caput {cap}; numeração da Vulgata = NV)',
        'Edição': C.edicao_pl(109, corpo),
        'Fonte': URL,
        'Cobre': 'o comentário ao capítulo, inteiro (corte exato pelo «CAPUT»)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Compilação alegórica e etimológica de Rábano (nomes hebraicos «interpretado como…», Jerônimo, Beda, Isidoro, Josefo; marcas de autoridade e notas «(CAP. N.)» '
            'de Migne ficam no texto). Rábano comenta os nomes das genealogias (1–9) um a um; é a fonte da Glossa neste livro. Texto da PL revisto no Corpus Corporum, com colunas «[col. …]».')
    C.gravar(cap, 'rabano-commentaria-in-paralipomena-l1-2', 'Rábano Mauro, Commentaria in Paralipomena (Livros I–II = 1 Crônicas)', campos, corpo, nota)
    print(f'1 Cr {cap:2d}: linhas {a}-{b} ({b - a})')
C.pista(1, GRUPO, f'Rábano Mauro, Commentaria in Paralipomena: o prólogo a Luís, o Piedoso (PL 109, 279 ss.) trata do livro inteiro; não incluído nos capítulos. {URL}')
C.gravar_extras(GRUPO)
C.finalizar()
