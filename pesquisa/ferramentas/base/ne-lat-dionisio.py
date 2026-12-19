"""Dionísio Cartuxo (1402–1471), Enarratio in Nehemiam, qui est Esdrae secundus (Eruditae ac piae enarrationes in librum Iob, Tobiae, Iudith, Hester, Esdrae, Nehemiae, Machabaeorum…, 1551), por capítulo de Neemias.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ne-lat-dionisio.py

Mesmo volume do esd-lat-dionisio.py: https://archive.org/details/bub_gb_5Y9z9osxBkQC (pesquisa/cache/esdras/dionisio_1551_djvu.txt, ~39 mil linhas). A «Enarratio in Nehemiam, qui est Esdrae secundus»
vai da linha ~32808 (título e Proemium) a ~34070 (antes de «…Machabaeorum Enarratio»). Dionísio organiza em «Articuli» que são os capítulos (Art. n = cap. n da Vulgata), mas o OCR dos numerais é ruim;
corte por blocos de 20 linhas, programação dinâmica (4-gramas da NV dobrados f→s + palavras-chave), limitada pelos cabeçalhos de página «IN II. LIB. ESDRAE ENARRAT. ART. n» ().
APROXIMADO (1 capítulo de erro possível nas fronteiras). Numeração da Vulgata (Vg 4,1-6 = NV 3,33-38; Vg 9,38 = NV 10,1).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _neemias_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ne-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://archive.org/details/bub_gb_5Y9z9osxBkQC'
OCR = 'https://archive.org/download/bub_gb_5Y9z9osxBkQC/bub_gb_5Y9z9osxBkQC_djvu.txt'
GRUPO = 'lat-dionisio'
p = C.baixar(OCR, 'dionisio_1551_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
a0 = next(i for i in range(32700, 32900) if re.search(r'IN NEHEMIAM', L[i]))
a0 -= 2
a1 = next(i for i in range(33950, 34200) if re.search(r'BAEORVM\s+ENARRATIO', L[i]))
print('trecho', a0, a1)
# Cada capítulo de Dionísio abre com «Expositio cap. N. <primeiro versículo>. Art. N» (lido à mão no OCR; achados pelas linhas abaixo); 1 e 2 (sem esse marcador legível) por DP.
# o cap. 6 começa em «Describuntur hic insidiae … [Factum est autem cum audisset Sanaballat]» (sem o marcador «Expositio»)
ANC = {3: 33054, 4: 33144, 5: 33207, 6: 33310, 7: 33413, 8: 33437, 9: 33536, 10: 33729, 11: 33777, 12: 33817, 13: 33942}
for n, l in ANC.items():
    if not re.search(r'[Ee]x?p|[Dd]ecl|[Ee]luc', L[l - 1] + L[l] + L[l - 2]) and n != 6:
        print('aviso: âncora', n, 'sem marcador:', L[l - 1][:60])
cadeia, blocos, _ = G.cortar_ocr(C, L, a0, ANC[3], N=13, tam=20, limites=[(a0, 1, 2)])
por = G.por_capitulo(blocos, cadeia)
por = {c: v for c, v in por.items() if c in (1, 2)}
if 2 in por:
    por[1] = (a0, por[2][0])
else:
    por[1] = (a0, ANC[3])
ks = sorted(ANC)
for k, n in enumerate(ks):
    por[n] = (ANC[n], ANC[ks[k + 1]] if k + 1 < len(ks) else a1)
if 2 in por:
    por[2] = (por[2][0], ANC[3])
print({c: (a, b) for c, (a, b) in sorted(por.items())})
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Dionísio Cartuxo, Enarratio in Nehemiam: nenhum trecho atribuído a Ne {cap} (OCR ruim; conferir).')
        continue
    a, b = por[cap]
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Dionísio Cartuxo (1402–1471)',
        'Obra': 'Enarratio in Nehemiam, qui est Esdrae secundus, in Eruditae ac piae enarrationes in librum Iob, Tobiae, Iudith, Hester, Esdrae, Nehemiae, Machabaeorum…',
        'Passagem': f'Ne {cap}' + (' (com o Proemium)' if cap == 1 else ''),
        'Edição': 'Colônia (?), 1551 (digitalização Google Books; folhas a conferir na imagem)',
        'Fonte': URL,
        'Cobre': 'o comentário (elucidação literal, com o texto bíblico entre colchetes; depois moral) ao capítulo; APROXIMADO (conferir na fonte): fronteiras dos caps. 3–13 pelo marcador «Expositio cap. N», do 1 e 2 por pontuação; OCR ruim',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'dionisio-cartuxo-enarratio-in-nehemiam', 'Dionísio Cartuxo, Enarratio in Nehemiam (Esdrae secundus)', campos, corpo,
             'OCR ruim (tipo do séc. XVI: «s» longo lido como «f», abreviaturas estropiadas; cabeçalhos e notas marginais misturados): conferir na imagem antes de citar. '
             'Os «Articuli» de Dionísio coincidem com os capítulos bíblicos da Vulgata (Art. n = cap. n); o corte é pelos marcadores «Expositio cap. N» do OCR. '
             'Pela Vulgata: Vg 4,1-6 = NV 3,33-38 e Vg 9,38 = NV 10,1 (gravados com o capítulo da Vulgata onde o texto os traz).')
    print('Ne', cap, a, b, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
curtos = [c for c in C.CAPS if c in por and por[c][1] - por[c][0] < 60]
G.registrar(C, 'ne-lat-dionisio.py', 'Dionísio Cartuxo, Enarratio in Nehemiam (1551, archive.org bub_gb_5Y9z9osxBkQC, l. ~32808–34070)', ['dionisio-cartuxo-enarratio-in-nehemiam'],
            'OCR ruim; caps. 3–13 cortados pelos marcadores «Expositio cap. N» (±1 página), 1/2 por DP; curtos (<60 linhas): ' + (', '.join(map(str, curtos)) or 'nenhum'))
