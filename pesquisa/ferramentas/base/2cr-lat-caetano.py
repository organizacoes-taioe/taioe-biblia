"""Tomás de Vio, o Cardeal Caetano (1469–1534), «Ad libros Paralipomenon commentarii» (segundo livro = 2 Crônicas; In omnes authenticos Veteris Testamenti historiales libros commentarii, Roma, 1533), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2cr-lat-caetano.py

Usa o OCR do Google Books/archive.org já baixado (https://archive.org/details/bub_gb_aTy7bVVB6xAC ; pesquisa/cache/1samuel/caetano_1533_djvu.txt; o `baixar` o acha lá).
O comentário a II Paralipomenon vai da folha «…secundum librum paralipomenon commentarij» (l. ~36585) até a l. ~41797 (2 Cr 36,21). Os cabeçalhos «CAPVT .N.» do OCR são estropiados:
corte à mão pelo primeiro versículo comentado de cada capítulo (lista fixa no script). Aproximado: ±1 página. OCR (gótico do séc. XVI) RUIM: conferir na imagem.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2cronicas_comum as C

URL = 'https://archive.org/details/bub_gb_aTy7bVVB6xAC'
OCR = 'https://archive.org/download/bub_gb_aTy7bVVB6xAC/bub_gb_aTy7bVVB6xAC_djvu.txt'
GRUPO = 'lat-caetano'
p = C.baixar(OCR, 'caetano_1533_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
ini = next(i for i in range(36500, 36700) if re.search(r'fecundum\s+librum\s+paral', L[i])) - 1
fim = 41797  # até «terra defolata… feptuaginta annos» (2 Cr 36,21); «Anno autem primo Cyri» (36,22) abre também o comentário a Esdras

# Início de cada capítulo, em linhas do OCR (arquivo de 1 base - 1), conferido no texto: o primeiro versículo comentado (ou o cabeçalho «CAPVT .N.» que o precede).
# O OCR do numeral é ruim e os cabeçalhos se repetem em várias páginas do mesmo capítulo; por isso a lista é fixa. 1: título do livro; 2 Cr 14 = Vg 14 (a partir de 13,23 NV); o cap. 11 tem o cabeçalho «.XI.» sozinho.
INI = {2: 36674, 3: 36811, 4: 36992, 5: 37163, 6: 37253, 7: 37428, 8: 37537, 9: 37648, 10: 37809, 11: 37877, 12: 37968, 13: 38042, 14: 38177,
       15: 38246, 16: 38373, 17: 38504, 18: 38585, 19: 38738, 20: 38843, 21: 39097, 22: 39215, 23: 39332, 24: 39432, 25: 39625, 26: 39758, 27: 39890,
       28: 39925, 29: 40139, 30: 40421, 31: 40755, 32: 40826, 33: 41074, 34: 41193, 35: 41358, 36: 41618}
starts = {1: ini}
starts.update(INI)
print('capítulos com início:', len(starts))
ordem = sorted(starts.items(), key=lambda x: x[1])
assert [n for n, a in ordem] == sorted(starts), ordem
for k, (n, a) in enumerate(ordem):
    b = ordem[k + 1][1] if k + 1 < len(ordem) else fim
    pulados = [x for x in range(n + 1, (ordem[k + 1][0] if k + 1 < len(ordem) else 37)) if x not in starts]
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Tomás de Vio, Cardeal Caetano (1469–1534)',
        'Obra': 'Ad libros Paralipomenon commentarii (primeiro livro = 2 Crônicas), In omnes authenticos Veteris Testamenti historiales libros commentarii',
        'Passagem': f'2 Cr {n}' + (f' (e, por falta de cabeçalho próprio no OCR, os cap. {", ".join(map(str, pulados))})' if pulados else ''),
        'Edição': 'Roma, 1533 (digitalização Google Books)',
        'Fonte': URL,
        'Cobre': 'o comentário literal ao capítulo; aproximado (conferir na fonte), ±1 página nas fronteiras' + (f'; abarca também os capítulos {", ".join(map(str, pulados))}' if pulados else ''),
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(n, 'caetano-commentarii-in-ii-paralipomenon', 'Cardeal Caetano, Commentarii in II Paralipomenon', campos, corpo,
             'OCR ruim (tipo gótico/itálico do séc. XVI: ligaduras, abreviaturas, «s» longo = «f»; cabeçalhos de página e notas marginais misturados): conferir na imagem antes de citar. Corte pelos cabeçalhos «CAPVT .N.» e pelo primeiro versículo comentado de cada capítulo (conferido à mão). '
             'Caetano comenta o texto bíblico em prosa seca (sentido literal), com poucas linhas nas genealogias.')
    print(f'2 Cr {n}: linhas {a}-{b}' + (f' (+{pulados})' if pulados else ''))
for cap in C.CAPS:
    if cap not in starts:
        C.ausente(cap, GRUPO, f'Caetano, Commentarii in II Paralipomenon: sem cabeçalho próprio para 2 Cr {cap} no OCR (o trecho está no arquivo do capítulo anterior; ver «Passagem»).')
C.gravar_extras(GRUPO)
C.finalizar()
