"""Comentários corridos gregos de Jeremias já no cache: Teodoreto e os fragmentos de São João Crisóstomo (cadeias), cortados
pelos cabeçalhos ΚΕΦΑΛ. (ordem hebraica = nossa). Uso: python3 -I -X utf8 pesquisa/ferramentas/base/jr-gregos-corridos.py [teod|crisx]"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jeremias_comum as C
G = importlib.import_module('jr-gregos-comum')

OBRAS = {
    'teod': ('tobias/teodoreto-Interpretatio-in-Jeremiam.pdf.txt', 'teodoreto-in-jeremiam', 'Teodoreto de Cirro, Interpretatio in Jeremiam',
             'Teodoreto de Cirro (c. 393–c. 458)', 'Interpretatio in Jeremiam', 'PG 81, 495–760',
             G.fonte('Theodoretus of Cyrrhus_PG 80-84', 'Interpretatio in Jeremiam.pdf'), 81),
    'crisx': ('esdras/crisx-Fragmenta-in-Jeremiam.pdf.txt', 'crisostomo-fragmenta-in-jeremiam', 'São João Crisóstomo, Fragmenta in Jeremiam (catenas)',
              'São João Crisóstomo (c. 349–407; fragmentos de catenas, autenticidade desigual)', 'Fragmenta in Jeremiam', 'PG 64, 739–1038',
              G.fonte('John Chrysostom_PG 47-64', 'Fragmenta in Jeremiam.pdf'), 64),
}
MANUAL = {'teod': {}, 'crisx': {46: 'Ἐπὶ δύναμιν Φαραὼ Νεχαὼ βασιλέως'}}


def rodar(k):
    rel, arq, tit, autor, obra, ed, font, vol = OBRAS[k]
    t = '\n'.join(G.do_cache(rel))
    if k == 'teod':  # Baruc (Τόμος ΙΑʹ) e Lamentações ficam fora
        t = t[:re.search(r'ΤΟΜΟΣ\s+ΙΑ\S*\s+ΒΑΡΟΥΧ', t).start()]
    segs = G.cortar_cab(t, MANUAL[k])
    prob = []
    for c, seg in sorted(segs.items()):
        d = G.dominante(c, seg)
        if d is None:
            prob.append(f'{c} sem medida ({len(seg)} car.)')
        elif d is not True:
            prob.append(f'{c}: mede mais {d[0]} ({d[1]}×{d[2]})')
        e = ed
        cs = G.colunas(seg, t, vol)
        if cs:
            e = f'PG {vol}, ~col. {cs}'
        nota = 'Corte pelos cabeçalhos ΚΕΦΑΛ. da edição (ordem hebraica, a nossa), por script.'
        if c == 1 and k == 'teod':
            nota += ' Abre com o prólogo.'
        C.gravar(c, arq, tit, G.campos(autor, obra, G.passagem(c), e, font, 'o que a obra traz sobre o capítulo, inteiro'), seg, nota)
    faltam = [c for c in range(1, 53) if c not in segs]
    if faltam:
        prob.append(f'sem cabeçalho: {G.faixa(faltam)}')
    C.finalizar()
    G.registrar(f'jr-gregos-corridos.py {k}', tit, list(segs), len(segs), '; '.join(prob))
    print(k, len(segs), prob, [(c, len(segs[c])) for c in sorted(segs)])


for k in sys.argv[1:] or ['teod', 'crisx']:
    rodar(k)
