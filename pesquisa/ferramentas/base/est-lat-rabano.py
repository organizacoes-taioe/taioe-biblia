"""Rábano Mauro, Expositio in librum Esther (PL 109, 635–670), por capítulo de Ester.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/est-lat-rabano.py

Texto 8907 do Corpus Corporum. Rábano divide o livro em 14 «CAPUT» próprios (não são os da Vulgata: o CAPUT XIV é o fim do Vg 10), por isso o corte por capítulo
nosso (= Vg 1–10) é feito por blocos pontuados pelos 4-gramas da Nova Vulgata de Ester e por palavras-chave (programação dinâmica; o capítulo nunca recua).
Rábano não comenta os acréscimos gregos (Vg 10,4–16,24): vão para `_ausentes`. A «Praefatio ad Judith Augustam» (l. 2–24) entra no cap. 1.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'est-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
IDNO = 8907
URL = C.cc_url(IDNO)
GRUPO = 'lat-rabano'
L = C.cc_linhas(IDNO)
cad, blocos, nref = G.cortar_por_lema(C, L, 0, len(L), N=10)
por = G.por_capitulo(blocos, cad)
caps = sorted(por)
print('caps:', caps)
seg = {}
prev_end = 0
for c in caps:
    seg[c] = (por[c][0], por[c][1])
seg[caps[0]] = (0, seg[caps[0]][1])
for cap in C.CAPS:
    if cap not in seg:
        C.ausente(cap, GRUPO, 'Rábano Mauro (Expositio in librum Esther, PL 109): nenhum trecho atribuído a este capítulo (acréscimos gregos não comentados)')
        continue
    a, b = seg[cap]
    corpo = C.cortar(L, a, b)
    campos = {
        'Autor': 'Rábano Mauro (c. 780–856)',
        'Obra': 'Expositio in librum Esther',
        'Passagem': f'Est {cap} (parte hebraica, = Vulgata de Jerônimo {cap})' + (' (com a Praefatio ad Judith Augustam)' if cap == 1 else ''),
        'Edição': C.edicao_pl(109, corpo),
        'Fonte': URL,
        'Cobre': 'o comentário alegórico ao capítulo; corte aproximado por conteúdo (Rábano usa 14 «CAPUT» próprios, não os da Vulgata; conferir as fronteiras)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Comentário alegórico (Ester = a Igreja; Assuero = Cristo; Aman = o diabo), dedicado à imperatriz Judite. Rábano comenta só a parte hebraica (Vg 1–10,3) e não trata os acréscimos gregos. '
            'Os 14 «CAPUT» de Rábano não coincidem com os da Vulgata; o corte por capítulo nosso é por conteúdo. ' + C.NUMERACAO + ' Texto da PL revisto no Corpus Corporum.')
    C.gravar(cap, 'rabano-expositio-in-librum-esther', 'Rábano Mauro, Expositio in librum Esther', campos, corpo, nota)
    print(f'Est {cap}: {b - a} linhas ({a}-{b})')
for cap in (1, 3, 4, 5, 8, 10):
    C.ausente(cap, GRUPO, 'Rábano Mauro (PL 109, Corpus 8907): não comenta os acréscimos gregos (Vg 10,4–16,24); a obra termina no «CAPUT XIV» (= Vg 10,1-3).')
C.gravar_extras(GRUPO)
C.finalizar()
curtas = [c for c in C.CAPS if c in seg and seg[c][1] - seg[c][0] < 40]
G.registrar(C, 'est-lat-rabano.py', 'Rábano Mauro, Expositio in librum Esther (PL 109, Corpus 8907)', ['rabano-expositio-in-librum-esther'],
            'corte por conteúdo (14 CAPUT próprios); sem acréscimos; curtos (<40 linhas): ' + (', '.join(map(str, curtas)) or 'nenhum'))
