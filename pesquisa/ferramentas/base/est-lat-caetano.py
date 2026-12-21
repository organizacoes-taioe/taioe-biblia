"""Tomás de Vio, o Cardeal Caetano (1469–1534), «In librum Esther commentarii» (In omnes authenticos Veteris Testamenti historiales libros commentarii, Roma, 1533), por capítulo de Ester.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/est-lat-caetano.py

OCR do Google Books/archive.org já baixado (https://archive.org/details/bub_gb_aTy7bVVB6xAC ; pesquisa/cache/1samuel/caetano_1533_djvu.txt). O comentário a Ester vai da folha de rosto
«…in librum efter commentarij» (l. 45379) a «Ita quod sex seu septe sequentia capitula sunt apochrypha: et propterea non exponemus illa» (l. ~46395). Caetano comenta SÓ o hebraico (Vg 1–10,3: «terminatur liber Esther iuxta
hebraicam veritatem») e recusa os acréscimos (Vg 10,4–16: «apochrypha»). O corte entre capítulos 1–10 é por inícios fixados à mão (cabeçalhos «CAPVT .N.» e conteúdo; OCR gótico do séc. XVI muito ruim,
«s» longo lido como «f»): aproximado, conferir. O pronunciamento sobre os apócrifos fica registrado em `_ausentes-lat-caetano` (caps. 1, 3, 4, 5, 8, 10).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'est-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://archive.org/details/bub_gb_aTy7bVVB6xAC'
OCR = 'https://archive.org/download/bub_gb_aTy7bVVB6xAC/bub_gb_aTy7bVVB6xAC_djvu.txt'
GRUPO = 'lat-caetano'
p = C.baixar(OCR, 'caetano_1533_djvu.txt', minimo=100000)
L = C.ler(p).split('\n')
A0 = next(i for i in range(45300, 45420) if re.search(r'librum\s+efter\s+comm', L[i])) - 2
A1 = next(i for i in range(A0 + 500, A0 + 1300) if re.search(r'non\s+exponemus\s+illa', L[i])) + 1
print('Ester', A0, A1)
# inícios fixados à mão pelos cabeçalhos de página «CAPVT .N.» do OCR (que correm uma página adiante) e pelo conteúdo (l. de 1 em 1, como no grep -n):
# 3 = «iussit rex ut in libro memoriali scribi» termina o cap. 2; Aman exaltado (l. 45707); 4 = os correios e Mardoqueu rasga as vestes (~45812); 5 = «virgam auream» (~45905);
# 6 = a noite insone (~45997); 7 = o banquete de Ester (~46061); 8 = «die illo dedit rex» (~46131); 9 = Adar, o dia 13 (~46240); 10 = «Rex vero Assuerus» (~46345).
INI = {1: A0 + 1, 2: 45530, 3: 45707, 4: 45812, 5: 45905, 6: 45997, 7: 46061, 8: 46131, 9: 46240, 10: 46345}
por = {n: (INI[n] - 1, (INI[n + 1] if n < 10 else A1) - 1) for n in INI}
for cap in C.CAPS:
    if cap not in por:
        C.ausente(cap, GRUPO, f'Caetano (In librum Esther, 1533): nenhum trecho atribuído a Est {cap} no corte por conteúdo (OCR ruim).')
        continue
    a, b = por[cap]
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {
        'Autor': 'Tomás de Vio, o Cardeal Caetano (1469–1534)',
        'Obra': 'In librum Esther commentarii, in In omnes authenticos Veteris Testamenti historiales libros commentarii',
        'Passagem': f'Est {cap} (parte hebraica, = Vulgata de Jerônimo {cap}; aproximado)',
        'Edição': 'Roma, 1533 (digitalização Google Books; folhas a conferir na imagem)',
        'Fonte': URL,
        'Cobre': 'o comentário ao capítulo (cita a Vulgata, depois «iuxta hebraicam» e a explicação literal); inícios fixados à mão pelos cabeçalhos «CAPVT» e pelo conteúdo, ±1 página; OCR gótico muito ruim',
        'Oriental': 'não',
        'Língua': 'la',
    }
    C.gravar(cap, 'caetano-in-librum-esther', 'Caetano, In librum Esther commentarii', campos, corpo,
             'OCR do séc. XVI muito ruim («s» longo = «f», ligaduras estropiadas, nomes como «mordoebai», «acbasueros»): conferir na imagem antes de citar. '
             'Caetano comenta o texto hebraico (corrige a Vulgata «iuxta hebraicam veritatem») e termina no fim do cap. 10,3; recusa os capítulos seguintes como apócrifos. ' + C.NUMERACAO)
    print('Est', cap, b - a)
for cap in (1, 3, 4, 5, 8, 10):
    C.ausente(cap, GRUPO, 'Caetano (1533): não comenta os acréscimos gregos (Vg 10,4–16,24): «terminatur liber Esther iuxta hebraicam veritatem. Ita quod sex seu septem sequentia capitula sunt apochrypha: et propterea non exponemus illa» (OCR, cache 1samuel/caetano_1533_djvu.txt l. ~46395).')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'est-lat-caetano.py', f'Caetano, In librum Esther (Roma 1533, OCR ruim, l. {A0}–{A1})', ['caetano-in-librum-esther'],
            'OCR ruim; inícios fixados à mão (±1 página); só o hebraico (Vg 1–10,3); recusa os acréscimos como apócrifos')
