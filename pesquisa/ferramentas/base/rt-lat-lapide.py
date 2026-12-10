"""Cornélio a Lápide, Commentaria in librum Ruth (ed. Lyon, J. B. Pelagaud, t. II, pp. ~203–~217), por capítulo de Rute.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/rt-lat-lapide.py

Usa o OCR do archive.org (https://archive.org/details/commentariainscr02lapi; .../download/commentariainscr02lapi/commentariainscr02lapi_djvu.txt, 7,5 MB), o mesmo volume de Josué e Juízes
(copiado de pesquisa/cache/juizes/ para pesquisa/cache/rute/lapide_lyon_t2_djvu.txt). O comentário a Rute vem logo depois do de Juízes: linhas (base 1) ~27668–29538 (ARGUMENTUM e quatro capítulos,
cada um com «SYNOPSIS CAPITIS» e comentário versículo a versículo); o Argumentum e o prefácio entram em Rt 1. Páginas impressas estimadas (±3) a partir do cabeçalho «Cap. III. 211» (linha 28727), ~140 linhas por página.
O OCR estropia «æ» (vira «ce»), as notas marginais entram no meio do texto e os números de versículo se perdem: conferir na imagem antes de citar.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _rute_comum as C

URL = 'https://archive.org/details/commentariainscr02lapi'
OCR = 'https://archive.org/download/commentariainscr02lapi/commentariainscr02lapi_djvu.txt'
GRUPO = 'lat-lapide'
p = C.baixar(OCR, 'lapide_lyon_t2_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
cap_i = next(i for i, l in enumerate(L) if i > 27000 and re.match(r'^[GC]APUT\s+PRIMUM', l))
cap = {1: cap_i}
for n, rx in ((2, r'^[GC]APUT\s+SEG\w+'), (3, r'^[GC]APUT\s+TERTIUM'), (4, r'^[GC]APUT\s+QUARTUM')):
    cap[n] = next(i for i, l in enumerate(L) if i > cap[n - 1] and re.match(rx, l))
ini = next(i for i in range(cap_i, cap_i - 80, -1) if re.match(r'^COMMENTARIA\s*$', L[i]))
fim = next(i for i, l in enumerate(L) if i > cap[4] and re.match(r'^COMMENTARIA\s*$', l))
assert 27000 < ini < cap_i < cap[2] < cap[3] < cap[4] < fim < 30000, (ini, cap, fim)
lim = {1: (ini, cap[2]), 2: (cap[2], cap[3]), 3: (cap[3], cap[4]), 4: (cap[4], fim)}


def pag(i):  # página impressa estimada
    return round(211 + (i + 1 - 28727) / 140)


for c, (a, b) in lim.items():
    corpo = '\n'.join(L[a:b]).strip('\n')
    corpo = re.sub(r'\n{3,}', '\n\n', corpo)
    campos = {
        'Autor': 'Cornélio a Lápide (1567–1637)',
        'Obra': 'Commentaria in Scripturam Sacram, In librum Ruth' + (' (Argumentum + cap. I)' if c == 1 else f' (cap. {["","I","II","III","IV"][c]})'),
        'Passagem': f'Rt {c}' + (', com o Argumentum do livro' if c == 1 else ''),
        'Edição': f'ed. Lyon (Pelagaud), t. II, pp. ~{pag(a)}–~{pag(b - 1)} (estimadas, ±3; folha do archive.org = página + 8)',
        'Fonte': URL,
        'Cobre': 'o capítulo inteiro: Synopsis e comentário versículo a versículo' + (' (e o Argumentum do livro)' if c == 1 else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('OCR do archive.org (edição de Lyon): «æ» vira «ce», cabeçalhos de página e notas marginais entram no meio do texto, números de versículo perdidos; conferir na imagem antes de citar. '
            'Lápide cita sobretudo Jerônimo, Agostinho, Crisóstomo, Rábano e Ruperto.')
    C.gravar(c, 'lapide-commentaria-in-ruth', 'Cornélio a Lápide, Commentaria in librum Ruth', campos, corpo, nota)
    print(f'Rt {c}: linhas {a+1}-{b}, ~{len(corpo.split(chr(10)))} linhas')
C.gravar_extras(GRUPO)
C.finalizar()
