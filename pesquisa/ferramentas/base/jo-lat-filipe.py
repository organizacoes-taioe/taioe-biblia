"""Filipe Presbítero (†c. 455, discípulo de Jerônimo), Commentarii in librum Iob (PL 26, 619–802, entre os espúrios de Jerônimo), por capítulo de Jó.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jo-lat-filipe.py

Fonte: PDF (imagem, sem texto) do Documenta Catholica Omnia, «Appendix ad tomum septimum S. Hieronymi: Commentarii in librum Job» (PL 26, ed. Migne),
https://www.documentacatholicaomnia.eu/02m/0347-0420,_Hieronymus,_Commentarii_In_Librum_Job,_MLT.pdf (92 páginas, 37 MB). O Corpus Corporum estava fora do ar.
OCR local (tesseract eng, página a página, cache jo/philippus_ocr.txt; refeito aqui se faltar; PDF e páginas apagados depois). O comentário vai por «CAPUT N»
(o OCR estropia os numerais): início de cada capítulo = o título «CAPUT» mais próximo (±90 linhas) do corte por vocabulário da NV (H.cortar_vocab). O prólogo vai no cap. 1.
"""
import os, re, subprocess, sys, shutil, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_sp = importlib.util.spec_from_file_location('H', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jo-lat-comum.py'))
H = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(H)
GRUPO = 'lat-b-filipe'
URL = 'https://www.documentacatholicaomnia.eu/02m/0347-0420,_Hieronymus,_Commentarii_In_Librum_Job,_MLT.pdf'
txt = C.caminho('philippus_ocr.txt')
if not os.path.exists(txt):
    pdf = C.baixar(URL, 'philippus_job.pdf', minimo=1000000)
    pasta = C.caminho('ocr_philippus')
    os.makedirs(pasta, exist_ok=True)
    for pg in range(1, 93):
        f = os.path.join(pasta, f'p{pg:03d}')
        if os.path.exists(f + '.txt') and os.path.getsize(f + '.txt'):
            continue
        subprocess.run(['pdftoppm', '-r', '200', '-f', str(pg), '-l', str(pg), '-gray', '-png', pdf, os.path.join(pasta, 'tmp')], check=True)
        img = [x for x in os.listdir(pasta) if x.startswith('tmp')][0]
        subprocess.run(['tesseract', os.path.join(pasta, img), f, '-l', 'eng', '--psm', '1'], capture_output=True)
        os.remove(os.path.join(pasta, img))
    with open(txt, 'w', encoding='utf-8') as o:
        for pg in range(1, 93):
            o.write(C.ler(os.path.join(pasta, f'p{pg:03d}.txt')) + '\n')
    C.apagar('philippus_job.pdf')
    shutil.rmtree(pasta, ignore_errors=True)
L = C.ler(txt).split('\n')
hd = [i for i, l in enumerate(L) if re.search(r'\bC[AO]PU[TLI]', l)]
a0 = next(i for i in range(0, 80) if 'PROLOGUS' in L[i])
cad, bl = H.cortar_vocab(C, L, a0, len(L), N=42, tam=30, folds=False)
por = H.por_capitulo(bl, cad)
ini = {}
for c, (a, b) in por.items():
    cand = [h for h in hd if abs(h - a) <= 90]
    ini[c] = min(cand, key=lambda h: abs(h - a)) if cand else a
ini[1] = a0
caps = sorted(ini)
for k in range(len(caps) - 1):
    if not ini[caps[k]] < ini[caps[k + 1]]:
        ini[caps[k + 1]] = por[caps[k + 1]][0]
fim = len(L)
for cap in C.CAPS:
    if cap not in ini:
        C.ausente(cap, GRUPO, f'Filipe Presbítero, Commentarii in Iob: nenhum trecho atribuído a Jó {cap}.')
        continue
    a = ini[cap]
    b = next((ini[x] for x in caps if x > cap), fim)
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[a:b]).strip('\n'))
    campos = {'Autor': 'Filipe Presbítero (†c. 455; entre os espúrios de Jerônimo)', 'Obra': 'Commentarii in librum Iob' + (' (com o Prologus)' if cap == 1 else ''),
              'Passagem': f'Jó {cap} (Vulgata)', 'Edição': 'PL 26, 619–802 (Migne, Appendix ad tomum septimum S. Hieronymi; col. exata a conferir na imagem)', 'Fonte': URL,
              'Cobre': 'o capítulo inteiro (versículos citados em itálico seguidos da glosa, alegórica); corte por vocabulário da NV ajustado ao título «CAPUT» do OCR (±1 página)',
              'Oriental': 'não', 'Língua': 'la'}
    C.gravar(cap, 'filipe-presbitero-commentarii-in-iob', 'Filipe Presbítero, Commentarii in librum Iob', campos, corpo,
             'OCR local (tesseract, inglês) de PDF em imagem, de duas colunas intercaladas: letras trocadas (u/n, c/e, rn/m) e linhas das duas colunas misturadas; conferir na imagem do PDF antes de citar. Cabeçalhos de página «COMMENTARII IN LIBRUM JOB. CAP. N» soltos no texto. ' + C.NUMERACAO)
    print('Jó', cap, a, b, b - a)
C.gravar_extras(GRUPO)
C.finalizar()
H.registrar(C, 'jo-lat-filipe.py', 'Filipe Presbítero, Commentarii in Iob (PL 26, PDF do DCO, OCR local)', ['filipe-presbitero-commentarii-in-iob'], 'OCR de PDF em imagem, 2 colunas misturadas; corte por vocabulário+títulos CAPUT; PL 26 col. a conferir')
