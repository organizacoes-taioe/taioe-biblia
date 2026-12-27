"""Cornélio a Lápide (1567–1637), *Commentaria in Ecclesiasten* (Commentaria in Sacram Scripturam, t. IV, 1855), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ec-lat-lapide.py

OCR do Google Books/archive.org (https://archive.org/details/bub_gb_5tfQDAkGsa4C; cache lapide_t4_djvu.txt). Cada capítulo abre com
«CAPUT … / SYNOPSIS CAPITIS»; o cap. 1 traz o Argumentum. O cap. 6 recebe também o começo do CAPUT VII (o v. 1 da Vulgata é o 6,12).
Duas colunas misturadas linha a linha: conferir na imagem antes de citar.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastes_comum as C
_sp = importlib.util.spec_from_file_location('H', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ec-lat-comum.py'))
H = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(H)
ID = 'bub_gb_5tfQDAkGsa4C'
p = C.baixar(f'https://archive.org/download/{ID}/{ID}_djvu.txt', 'lapide_t4_djvu.txt', minimo=1000000)
L = C.ler(p).split('\n')
cant = next(i for i in range(30000, 60000) if re.match(r'^CANTICUM\s+CANTICORUM\.', L[i]))
fim = next(i for i in range(cant, cant - 40, -1) if L[i].startswith('COMMENTARIA'))
cab = [i for i in range(fim) if re.match(r'^CAPUT(\s|$)', L[i])]
assert len(cab) == 12, len(cab)
a0 = next(i for i in range(50, 300) if re.match(r'^IN\s+ECCLESIASTEN', L[i])) - 6
v2 = next(i for i in range(cab[6] + 100, cab[6] + 400) if re.search(r'boxim\s+quam\s+ung', L[i]))


def texto(a, b):
    return '\n'.join(l.rstrip() for l in L[a:b] if l.strip() and 'Digitized' not in l)


for cap in C.CAPS:
    a = a0 if cap == 1 else cab[cap - 1]
    b = cab[cap] if cap < 12 else fim
    corpo = texto(a, b)
    nota = ('OCR do Google Books, com as duas colunas misturadas linha a linha em muitas páginas e erros de letra: conferir na imagem antes de citar. '
            'Lápide segue a numeração da Vulgata (7,1 = nosso 6,12). ' + C.NUMERACAO)
    cobre = 'o capítulo inteiro, com a Synopsis capitis'
    if cap == 6:
        corpo += '\n\n[--- começo do CAPUT VII de Lápide: o v. 1 (nosso 6,12) ---]\n\n' + texto(cab[6], v2 + 3)
        cobre += '; mais o começo do cap. VII (v. 1 = nosso 6,12; o fim do trecho é aproximado)'
    campos = {'Autor': 'Cornélio a Lápide, S.J. (1567–1637)', 'Obra': 'Commentaria in Ecclesiasten' + (' (com o Argumentum)' if cap == 1 else ''),
              'Passagem': f'Ecl {cap}, comentário versículo a versículo', 'Edição': 'Commentaria in Sacram Scripturam, t. IV, 1855',
              'Fonte': f'https://archive.org/details/{ID}', 'Cobre': cobre, 'Oriental': 'não', 'Língua': 'la'}
    C.gravar(cap, 'lapide-commentaria-in-ecclesiasten', 'Cornélio a Lápide, Commentaria in Ecclesiasten', campos, corpo, nota)
    ls = corpo.split('\n')
    print(cap, len(corpo), '|', ' '.join(ls[:4])[:100], '...', ' '.join(ls[-3:])[-110:])
C.finalizar()
H.registrar(C, 'ec-lat-lapide.py', 'Lápide, Commentaria in Ecclesiasten (archive.org ' + ID + ')', ['lapide-commentaria-in-ecclesiasten'],
            'OCR com colunas misturadas; corte pelos cabeçalhos CAPUT')
