"""Glossa ordinária com a Postilla de Nicolau de Lira (e as Additiones de Paulo de Burgos e as Replicae de Matias Thoring), Bibliorum sacrorum cum glossa ordinaria…, Veneza, 1603, t. 4, «Liber II Machabaeorum»,
por capítulo de II Macabeus.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2mc-lat-glosa.py

OCR do archive.org (https://archive.org/details/bibliorumsacror04strauoft; arquivo no cache 2macabeus, glossa_1603_04_djvu.txt; 354 mil linhas). O livro II vai da linha 339302 («Secundus liber historiae Machabaeorum…», o prólogo de Lira)
a 354067 («FINIS LIBRI SECVNDI MACHABAEORVM»). Cada página traz o texto da Vulgata com a Glossa ordinária (interlinear e marginal) e, em letra menor, a Postilla de Lira, tudo misturado em colunas pelo OCR.
Inícios fixados à mão pelos títulos «C A P. N» do OCR (e pelos cabeçalhos de página «II.Machab. Cap.N»; números de linha como no grep -n); caps. 2, 3, 7, 8, 12 e 15 têm o título mal lido (início aproximado).
Esta é a única Glossa de II Macabeus achada (a PL 113 não a traz). A glossa de Hugo de São Caro não está nesta edição.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2mc-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
ID = 'bibliorumsacror04strauoft'
URL = f'https://archive.org/details/{ID}'
OCR = f'https://archive.org/download/{ID}/{ID}_djvu.txt'
GRUPO = 'lat-glosa'
p = C.baixar(OCR, 'glossa_1603_04_djvu.txt', minimo=1000000)
L = C.ler(p).split('\n')
INI = {1: 339302, 2: 340792, 3: 341408, 4: 342536, 5: 343751, 6: 344745, 7: 345746, 8: 346959, 9: 347775, 10: 348350, 11: 349125, 12: 349922, 13: 351845, 14: 352373, 15: 353290}
FIM = 354067
RUIM = {2: 'título «C A P. II» lido «n.»; início pelo título', 3: 'título muito estropiado («C x\\ P. III.»)', 7: 'título «C A P VI VII» (início aproximado)', 8: 'título «C A P.» solto antes do «VIII.»',
        12: 'título «C A P.» solto antes do «XII» (início aproximado)', 15: 'título «A P. XV» (início aproximado)'}
assert 'Ecundus' in L[INI[1] - 1], L[INI[1] - 1]
assert 'FINIS LIBRI SECVNDI' in re.sub(r'\s+', ' ', L[FIM - 1]), L[FIM - 1]
for n in range(1, 15):
    assert INI[n] < INI[n + 1]
for n in C.CAPS:
    a = INI[n] - 1
    b = (INI[n + 1] if n < 15 else FIM) - 1
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Glossa ordinária (Walafrido Estrabão e outros) com a Postilla de Nicolau de Lira (c. 1270–1349), as Additiones de Paulo de Burgos e as Replicae de Matias Thoring',
        'Obra': 'Bibliorum sacrorum cum glossa ordinaria, a Nicolao Lyrano postilla…, Veneza, 1603, t. 4, «Liber II Machabaeorum»',
        'Passagem': f'2 Mc {n}' + (' (com o prólogo de Lira ao livro II)' if n == 1 else '') + ' (Vulgata)',
        'Edição': 'Veneza, 1603, t. 4, pp. ~2386 em diante (II Macabeus; conferir na imagem); OCR do archive.org, Univ. de Toronto',
        'Fonte': URL,
        'Cobre': 'a página do livro com o texto bíblico, a Glossa ordinária e a Postilla de Lira ao capítulo, misturados pelo OCR; início fixado pelo título «C A P. N» do OCR'
                 + (': ' + RUIM[n] if n in RUIM else '') + '; corte aproximado (conferir na imagem)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(n, 'glossa-ordinaria-lyra-ii-machabaeorum', 'Glossa ordinária e Postilla de Lira: II Macabeus (Veneza, 1603)', campos, corpo,
             'OCR ruim (tipo do séc. XVI: «s» longo lido como «f»; as colunas da Glossa, o texto bíblico e a Postilla saem embaralhados; cabeçalhos de página soltos): conferir na imagem antes de citar. ' + C.NUMERACAO +
             ' A letra miúda e as notas marginais com siglas («Lyr.», «Comest.», «Rupert.», «Hier.») trazem as fontes que a Glossa e Lira citam.')
    print(f'2 Mc {n}: linhas {a}-{b} ({b - a})')
C.pista(1, GRUPO, 'Glossa ordinária (Veneza, 1603, t. 4): o «Incipit prologus beati Hieronymi presbyteri in libros Machabaeorum» (perto da linha 316389 do OCR) vem no livro I; é o prólogo comum aos dois livros e de interesse para o cânon.')
for c in C.CAPS:
    C.pista(c, GRUPO, 'Hugo de São Caro (Hugo de Saint-Cher), Postilla in libros Machabaeorum: na edição de Lyon (1645/1669) os Macabeus estão no tomo V (Ezequiel a Macabeus), que não achei no archive.org (há os tomos 1, 3, 4, 6, 7 e 8); não está no Corpus Corporum nem na edição de 1603.')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, '2mc-lat-glosa.py', 'Glossa ordinária + Postilla de Lira, II Macabeus (Veneza 1603, t. 4, OCR archive.org bibliorumsacror04strauoft, l. 339302–354067)', ['glossa-ordinaria-lyra-ii-machabaeorum', '_pistas-lat-glosa'],
            'OCR ruim, colunas misturadas; inícios pelos títulos «C A P. N» (caps. 2, 3, 7, 8, 12, 15 mal lidos); Hugo de S. Caro não achado')
