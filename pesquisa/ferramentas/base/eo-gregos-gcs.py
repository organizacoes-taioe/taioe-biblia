"""Eclesiástico: Metódio (GCS 27, Bonwetsch 1917) e Hipólito (GCS 1), pelas notas «Sir. c, v» da edição (sem «vgl.»): o trecho grego é o da página
onde as palavras do versículo (LXX) se concentram. OCR com aparato; aproximado.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/eo-gregos-gcs.py"""
import os, sys, re, glob, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _eclesiastico_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eo-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

OBRAS = [('metodio', 'São Metódio de Olimpo (†c. 311)', 'methodiusherausg00meth.txt', 'Obras (Symposium e outras)', 'GCS 27 (N. Bonwetsch, 1917)', 'https://archive.org/details/methodiusherausg00meth'),
         ('hipolito', 'Santo Hipólito (†c. 235)', 'hippolytuswerke01hipp.txt', 'Comentário a Daniel e escritos exegéticos', 'GCS 1 (Bonwetsch/Achelis, 1897)', 'https://archive.org/details/hippolytuswerke01hipp')]
FN = re.compile(r'(?:\bSir\.?|Sirach|Eccli\.?)\s*(\d{1,2})\s*,\s*(\d{1,2})')
lxx = dict(C.lxx())
C._LXX.clear()
arqs, caps, sem = 0, set(), []
for slug, autor, arq, obra, ed, fonte in OBRAS:
    p = next((q for q in glob.glob(os.path.join(C.RAIZ, 'cache', '*', arq))), None)
    if not p:
        continue
    L = [l for l in C.ler(p).split('\n') if l.strip()]
    BL = {}
    for k, l in enumerate(L):
        junto = l + ' ' + (L[k + 1] if k + 1 < len(L) else '')
        for m in FN.finditer(junto):
            if m.start() >= len(l) or re.search(r'vg[l1]\.?[^—–-]{0,40}$', (L[k - 1] + ' ' + junto)[:len(L[k - 1]) + 1 + m.start()]):
                continue
            cap, v = int(m.group(1)), int(m.group(2))
            alvos = [{w[:6] for w in lxx[(cap, x)] if len(w) > 3} for x in range(v - 3, v + 4) if (cap, x) in lxx]
            if not alvos:
                continue
            melhor, onde = 0, None
            for j in range(max(0, k - 80), k):
                if FN.search(L[j]):
                    continue
                r = {w[:6] for w in G.norm(' '.join(L[j:j + 3]))}
                n = max(len(al & r) for al in alvos)
                if n and n >= melhor:
                    melhor, onde = n, j + 1
            if melhor < 3:
                sem.append((slug, autor, obra, ed, fonte, cap, v))
                continue
            a, b = max(0, onde - 6), min(len(L), onde + 8)
            lst = BL.setdefault(cap, [])
            if lst and a <= lst[-1][1] and a >= lst[-1][0]:
                lst[-1][1] = max(lst[-1][1], b); lst[-1][2].add(v)
            else:
                lst.append([a, b, {v}])
    for cap, lst in sorted(BL.items()):
        corpo = '\n\n'.join(f'**[{ed}; Eclo {cap},{", ".join(map(str, sorted(vs)))}; {arq}, linhas não vazias {a + 1}–{b}]**\n\n' + '\n'.join(L[a:b]) for a, b, vs in sorted(lst))
        pt = C.pontuar(corpo)
        C.gravar(cap, f'{slug}-passagens', f'{autor}: passagens que citam Eclo {cap}', G.campos(autor, obra, f'Eclo {cap}', ed, fonte, 'só os trechos com citação marcada pela edição'), corpo,
                 nota='OCR: grego misturado com aparato crítico e notas em alemão; o corte é uma janela em volta das palavras do versículo (nota da edição). Transcrever da imagem antes de citar.')
        arqs += 1; caps.add(cap)
        print(slug, cap, len(lst), pt)
for slug, autor, obra, ed, fonte, cap, v in sem:
    C.pista(cap, 'gregos-gcs', f'{autor}, {obra}, {ed}: a edição anota Eclo {cap},{v}, trecho não localizado no OCR; {fonte}')
C.gravar_extras('gregos-gcs'); C.finalizar()
print('sem', len(sem))
G.registrar('eo-gregos-gcs', 'Metódio (GCS 27) e Hipólito (GCS 1) pelas notas da edição', caps, arqs, f'aproximado; {len(sem)} notas como pista')
