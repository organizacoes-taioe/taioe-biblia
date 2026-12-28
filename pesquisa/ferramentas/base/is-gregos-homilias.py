"""Homilias de Crisóstomo sobre textos de Isaías: In illud: Vidi Dominum (Is 6) e In illud Isaiae: Ego Dominus feci lumen (Is 45).
Os PDFs (khazarzar) ficam em cache/isaias/gregos/. Uso: python3 -I -X utf8 pesquisa/ferramentas/base/is-gregos-homilias.py"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _isaias_comum as C
G = importlib.import_module('is-gregos-comum')
P = 'John Chrysostom_PG 47-64'
for cap, pdf, arq, obra, ed, cobre, nome in (
        (6, 'crisx-Vidi-dominum', 'crisostomo-vidi-dominum', 'In illud: Vidi Dominum (homilias 1–6)', 'PG 56, 97–142',
         'seis homilias sobre Is 6 (muito sobre Ozias, 2 Cr 26)', 'In illud Vidi dominum.pdf'),
        (45, 'crisx-Ego-dominus-lumen', 'crisostomo-ego-dominus', 'In illud Isaiae: Ego Dominus Deus feci lumen', 'PG 56, 141–152',
         'homilia sobre 45,7', 'In illud Isaiae Ego dominus deus feci lumen.pdf')):
    C.pdf_texto(f'gregos/{pdf}.pdf')
    t = '\n'.join(G.do_cache(f'isaias/gregos/{pdf}.pdf.txt')[1:])
    C.gravar(cap, arq, f'São João Crisóstomo, {obra}',
             G.campos('São João Crisóstomo (c. 349–407)', obra, f'Is {cap}', ed, G.fonte(P, nome), cobre), t,
             'Obra inteira (o PDF todo).')
    G.registrar(f'is-gregos-homilias.py {arq}', f'Crisóstomo, {obra}', [cap], 1)
    print(cap, len(t), C.pontuar(t))
