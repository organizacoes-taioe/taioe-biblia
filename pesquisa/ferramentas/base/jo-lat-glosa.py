"""Glossa ordinária de Jó, com a Postilla de Nicolau de Lira (Veneza 1603, t. 3, «Glossa ordinaria in Iob»), por capítulo de Jó.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jo-lat-glosa.py

OCR do archive.org `bibliorumsacroru03strauoft` (cache jo/glossa_1603_03_djvu.txt; l. ~412–62623; o t. 4 usado em II Macabeus não tem Jó).
Inícios pelos cabeçalhos de página «Cap. N» do OCR (primeira ocorrência, sequência monotônica); caps. 2, 3, 25 e 38 com cabeçalho
estropiado, fixados à mão (aproximados). A Glossa PL 113 (Corpus Corporum fora do ar) não foi usada. O prólogo de Jerônimo e o Argumentum vão no cap. 1.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jo-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
GRUPO = 'lat-b-glosa'
URL = 'https://archive.org/details/bibliorumsacroru03strauoft'
p = C.baixar('https://archive.org/download/bibliorumsacroru03strauoft/bibliorumsacroru03strauoft_djvu.txt', 'glossa_1603_03_djvu.txt', minimo=1000000)
L = C.ler(p).split('\n')
A, FIM = 412, 62623
INI = {1: A, 2: 5109, 3: 6533, 25: 36652, 38: 51713}
pat = re.compile(r'^\s*(?:C\s*A\s*P\s*V?\s*T?|Cap)\s*[.,]?\s*([IVXLilJ1!|]{1,9})\s*[.,;]?\s*(?:\d{1,3}\^?)?\s*$', re.I)
def rom(s):
    s = s.replace('l', 'I').upper().replace('J', 'I').replace('1', 'I').replace('!', 'I').replace('|', 'I')
    try:
        return C.romano(s)
    except Exception:
        return None
prev, auto = 0, {}
for i in range(1057, FIM):
    m = pat.match(L[i])
    if not m:
        continue
    r = rom(m.group(1))
    if not r or r < prev or r > prev + 2:
        continue
    auto.setdefault(r, i + 1)
    prev = r
for n, v in auto.items():
    INI.setdefault(n, v)
assert sorted(INI) == C.CAPS, sorted(set(C.CAPS) - set(INI))
for n in C.CAPS[:-1]:
    assert INI[n] < INI[n + 1], (n, INI[n], INI[n + 1])
assert 'PSALMORVM' in L[FIM], L[FIM]
for n in C.CAPS:
    a = INI[n] - 1
    b = (INI[n + 1] if n < 42 else FIM) - 1
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {'Autor': 'Glossa ordinária (atribuída a Valafrido Estrabão, com a Glossa interlinear de Anselmo de Laon) com a Postilla de Nicolau de Lira',
              'Obra': 'Glossa ordinaria in Iob, em Bibliorum sacrorum cum glossa ordinaria (Veneza 1603), t. 3' + (' (com os prólogos de Jerônimo e o Argumentum)' if n == 1 else ''),
              'Passagem': f'Jó {n} (Vulgata)', 'Edição': 'Veneza, 1603, t. 3 (Glossa e Postilla de Lira; OCR do archive.org, colunas embaralhadas)',
              'Fonte': URL, 'Cobre': 'o capítulo inteiro: texto da Vulgata, Glossa marginal e interlinear e Postilla de Lira; corte aproximado (±1 página)' + ('; caps. 2, 3, 25 e 38 com início fixado à mão' if n in (2, 3, 25, 38) else ''),
              'Oriental': 'não', 'Língua': 'la'}
    C.gravar(n, 'glossa-ordinaria-com-lira-in-iob', 'Glossa ordinária com a Postilla de Lira, in Iob', campos, corpo,
             'OCR ruim (f por s longo, colunas da Glossa e da Postilla misturadas; conferir na imagem). Corte pelos cabeçalhos «Cap. N» (±1 página). ' + C.NUMERACAO)
    print(n, a + 1, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'jo-lat-glosa.py', 'Glossa ordinária com Lira, in Iob (Veneza 1603 t. 3, OCR archive.org, l. 412–62623)', ['glossa-ordinaria-com-lira-in-iob'], 'OCR ruim; corte pelos cabeçalhos de página (±1 pág.); caps. 2, 3, 25, 38 fixados à mão; PL 113 não usada (Corpus fora do ar)')
