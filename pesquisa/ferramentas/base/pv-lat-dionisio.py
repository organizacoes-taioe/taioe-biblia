"""Dionísio Cartuxo (1402–1471), *Enarratio in Proverbia Salomonis* (Enarrationes piae ac eruditae in quinque libros Sapientiales, Colônia, 1555), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/pv-lat-dionisio.py

OCR do archive.org (https://archive.org/details/ARes21116; cache dionisio_1555_sap_djvu.txt). A Enarratio vai do título «IN PROVERBIA SALOMONIS» (l. ~5071, com o
prólogo e os Articuli iniciais, que entram no cap. 1) ao título do Eclesiastes (l. ~18255). OCR RUIM (s longo = f, ligaduras). Início de cada capítulo pelo
lema da Nova Vulgata (f=s, 2 trigramas), adiantado até o «Elucidatio cap. N» do OCR quando este vem até 400 linhas antes do lema; aproximado (cap. 29 sem lema próprio).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_sp = importlib.util.spec_from_file_location('H', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pv-lat-comum.py'))
H = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(H)
URL = 'https://archive.org/details/ARes21116'
GRUPO = 'lat-dionisio'
p = C.baixar('https://archive.org/download/ARes21116/ARes21116_djvu.txt', 'dionisio_1555_sap_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
A0 = next(i for i in range(4900, 5300) if 'THVSIANI' in L[i] and 'PROVERBIA' in L[i].upper()) - 2
A1 = next(i for i in range(A0 + 8000, len(L)) if 'THVSIANI IN LIBRVM ECCLESIASTAE' in L[i]) - 2
m = H.marcas_lema(C, L, A0 + 150, A1, minimo=2, fold=True)
ini = H.inicios(m)
PAL = {'vigesimi': 20, 'vicesimi': 20, 'vicesimiquinti': 25, 'vigesimiquinti': 25, 'vigefimi': 20, 'vicefimi': 20, 'vicefimiquinti': 25, 'vigefimiquinti': 25}
for i in range(A0, A1):
    mm = re.search(r'Elucidatio\s+cap(?:itis|\.)?\s*([0-9r]{1,3}|[a-z]+)', L[i])
    if not mm:
        continue
    t = mm.group(1)
    n = PAL.get(t) or (int(t.replace('r', '1')) if re.fullmatch(r'[0-9r]{1,2}', t) else None)
    if n and n in ini and 0 < ini[n] - i < 400:
        print('  cabeçalho adianta cap', n, ini[n], '->', i)
        ini[n] = i
ult = A0
for c in sorted(ini):
    ini[c] = max(ini[c], ult)
    ult = ini[c]
cor = H.cortes(ini, A0, A1)
print('linhas', A0, A1, sorted(cor))
for cap in C.CAPS:
    if cap not in cor:
        C.ausente(cap, GRUPO, f'Dionísio Cartuxo, Enarratio in Proverbia: sem trecho próprio para Pr {cap} (OCR ruim; o texto do capítulo vai com o anterior).')
        continue
    a, b = cor[cap]
    campos = {'Autor': 'Dionísio Cartuxo (1402–1471)', 'Obra': 'In Proverbia Salomonis enarratio' + (' (com o prólogo e o índice)' if cap == 1 else ''),
              'Passagem': f'Pr {cap}, por artigos (Elucidatio capitis)', 'Edição': 'Enarrationes piae ac eruditae in quinque libros Sapientiales, Colônia, 1555 (Opera omnia, Montreuil, t. VII, 1898, reproduz o texto)', 'Fonte': URL,
              'Cobre': 'o capítulo inteiro; corte APROXIMADO (OCR ruim: conferir os limites na fonte)', 'Oriental': 'não', 'Língua': 'la'}
    nota = 'OCR RUIM (impressão do séc. XVI: «s» longo lido como «f», abreviaturas, ligaduras): conferir na imagem antes de citar. ' + C.NUMERACAO
    if cap == 28:
        nota += ' Pode cobrir também Pr 29 (sem lema próprio no OCR).'
    C.gravar(cap, 'dionisio-enarratio-in-proverbia', 'Dionísio Cartuxo, Enarratio in Proverbia Salomonis', campos, H.texto(L, a, b), nota)
    print('Pr', cap, a, b, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
H.registrar(C, 'pv-lat-dionisio.py', 'Dionísio Cartuxo, Enarratio in Proverbia (Colônia 1555, archive.org ARes21116, l. %d–%d)' % (A0, A1), ['dionisio-enarratio-in-proverbia'], 'OCR ruim; corte por lema (aproximado); cap. 29 sem lema próprio')
