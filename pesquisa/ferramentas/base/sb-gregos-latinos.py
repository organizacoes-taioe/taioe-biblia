"""Sabedoria: Padres de língua grega em versão latina. Orígenes (GCS 5 = De principiis; GCS 6, 7, 8 = homilias em Rufino/Jerônimo), pelas notas
«Weish. Sal. c, v» da edição (sem «vgl.»): o trecho é o da página onde as palavras do versículo (Nova Vulgata) se concentram; e Ireneu, Adv. haer.
IV 38,3 (Harvey II), sobre Sb 6,19. Cortes aproximados (OCR com aparato misturado).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/sb-gregos-latinos.py"""
import os, sys, re, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _sabedoria_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sb-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)

OBRAS = [  # (arquivo do cache, obra, edição, fonte)
    ('origeneswerke05orig_djvu.txt', 'De principiis (Rufino)', 'GCS 22 (Origenes Werke V, Koetschau, 1913)', 'https://archive.org/details/origeneswerke05orig'),
    ('origenes_gcs6_djvu.txt', 'Homilias sobre o Gênesis, o Êxodo e o Levítico (Rufino)', 'GCS 29 (Origenes Werke VI, Baehrens, 1920)', 'https://archive.org (OCR da GCS; origenes_gcs6_djvu.txt)'),
    ('origenes_gcs7_djvu.txt', 'Homilias sobre os Números, Josué e Juízes (Rufino)', 'GCS 30 (Origenes Werke VII, Baehrens, 1921)', 'https://archive.org (OCR da GCS; origenes_gcs7_djvu.txt)'),
    ('GCS33_djvu.txt', 'Homilias sobre Reis, Cântico e Profetas; Comentário ao Cântico (Jerônimo e Rufino)', 'GCS 33 (Origenes Werke VIII, Baehrens, 1925)', 'https://archive.org/details/GCS33'),
]
FN = re.compile(r'Weish\.?\s*Sal\.?\s*(\d{1,2})\s*,\s*(\d{1,2})')
STOP = set('omnia omnium sunt enim autem quae quod quia cum eius deus dei eorum non est sicut ipse illi illis ergo quoniam neque nec sed etiam'.split())


def acha(nome):
    for d in [C.CACHE] + C.CACHES_OUTROS:
        p = os.path.join(d, nome)
        if os.path.exists(p):
            return p


def radicais(s):
    return {w[:6] for w in C.norm(s) if len(w) > 3 and w not in STOP}


BL, notas, sem = {}, {}, []
for arq, obra, ed, fonte in OBRAS:
    linhas = C.ler(acha(arq)).split('\n')
    linhas = [l for l in linhas if l.strip()]
    for k, l in enumerate(linhas):
        junto = l + ' ' + (linhas[k + 1] if k + 1 < len(linhas) else '')
        for m in FN.finditer(junto):
            if m.start() >= len(l):
                continue
            ant = (linhas[k - 1] + ' ' + junto)[:len(linhas[k - 1]) + 1 + m.start()]
            if re.search(r'vg[l1]\.?[^—–-]{0,40}$', ant):
                continue
            cap, v = int(m.group(1)), int(m.group(2))
            if cap not in C.vulgata() or v not in C.vulgata()[cap]:
                continue
            alvo = radicais(C.vulgata()[cap][v])
            melhor, onde = 0, None
            for j in range(max(0, k - 75), k):
                if FN.search(linhas[j]):
                    continue
                n = len(alvo & radicais(' '.join(linhas[j:j + 3])))
                if n >= melhor and n:
                    melhor, onde = n, j + 1
            if melhor < 3:
                sem.append((arq[:14], cap, v, melhor))
                continue
            a, b = max(0, onde - 7), min(len(linhas), onde + 9)
            lst = BL.setdefault((arq, cap), [])
            if lst and a <= lst[-1][1]:
                lst[-1][1] = max(lst[-1][1], b); lst[-1][2].add(v)
            else:
                lst.append([a, b, {v}])
    notas[arq] = linhas

# De principiis I 2,5-13: a exposição inteira de Sb 7,25-26
L = notas[OBRAS[0][0]]
ini = next(i for i, l in enumerate(L) if '5. Videamus tamen' in l)
fim = next(i for i in range(ini, len(L)) if re.match(r'\s*De spiritu sancto\.', L[i]))
BL[(OBRAS[0][0], 7)] = [[ini, fim, {25, 26}]] + [x for x in BL.get((OBRAS[0][0], 7), []) if x[0] > fim or x[1] < ini]

arqs, caps = 0, set()
por = {}
for (arq, cap), lst in BL.items():
    obra, ed, fonte = next((o, e, f) for a, o, e, f in OBRAS if a == arq)
    for a, b, vs in sorted(lst):
        por.setdefault(cap, []).append((obra, ed, fonte, f'**[{obra}, {ed}; Sb {cap},{", ".join(map(str, sorted(vs)))}; {arq}, linhas não vazias {a + 1}–{b}]**\n\n' + '\n'.join(notas[arq][a:b])))
for cap, bl in sorted(por.items()):
    C.gravar(cap, 'origenes-latino-passagens', f'Orígenes (versões latinas): passagens que citam Sb {cap}',
             G.campos('Orígenes (c. 185–c. 253), em latim por Rufino ou Jerônimo', '; '.join(sorted({b[0] for b in bl})), f'Sb {cap}', '; '.join(sorted({b[1] for b in bl})),
                      '; '.join(sorted({b[2] for b in bl})), 'só os trechos com citação marcada pela edição', lingua='la'), '\n\n'.join(b[3] for b in bl),
             nota='OCR: texto latino misturado com aparato crítico e notas em alemão; o corte é uma janela em volta das palavras do versículo. Transcrever da imagem antes de citar.')
    arqs += 1; caps.add(cap)
    print(cap, [(b[0][:20], b[3].split(']**')[0].split('; ')[-2]) for b in bl], C.cap_vg('\n'.join(b[3] for b in bl), palavras=None).get(cap))

# Ireneu
t = C.ler(acha('sanctiirenaeiep00harvgoog_djvu.txt')).split('\n')
k = next(i for i, l in enumerate(t) if 'proximum facit esse Deo' in l)
a = next(i for i in range(k, k - 80, -1) if re.match(r'\s*3\.\s+\S', t[i]) or k - i > 45)
corpo = '\n'.join(l for l in t[a:k + 1] if l.strip())
C.gravar(6, 'ireneu-adv-haereses-latim', 'Santo Ireneu, Adversus haereses IV 38,3 (versão latina): Sb 6,19',
         G.campos('Santo Ireneu de Lião (c. 130–c. 202)', 'Adversus haereses IV, 38, 3 (antiga versão latina)', 'Sb 6,19 («incorruptela vero proximum facit esse Deo»)', 'W. W. Harvey, Cambridge 1857, vol. II, p. 297 (PG 7, 1108)',
                  'https://archive.org/details/sanctiirenaeiep00harvgoog', 'o parágrafo que cita o versículo (o índice de Harvey só registra esta citação da Sabedoria)', lingua='la'), corpo,
         nota='OCR, com notas misturadas. Citação sem nomear o livro.')
arqs += 1; caps.add(6)
for c in range(1, 20):
    if c != 6:
        C.ausente(c, 'gregos-ireneu', 'Santo Ireneu, *Adversus haereses*: o índice bíblico de Harvey (vol. II) só registra Sb 6,19 (cap. 6); a ausência não foi conferida além do índice.')
for arq, c, v, n in sorted(set(sem)):
    obra, ed, fonte = next((o, e, f) for a, o, e, f in OBRAS if a.startswith(arq))
    C.pista(c, 'gregos-ireneu', f'Orígenes, {obra}, {ed}: a edição anota Sb {c},{v}, trecho não localizado no OCR; {fonte}')
C.gravar_extras('gregos-ireneu'); C.finalizar()
print('sem trecho:', sem)
G.registrar('sb-gregos-latinos', 'Orígenes em latim (De principiis e homilias) e Ireneu IV,38,3', caps, arqs, f'aproximado; {len(sem)} notas sem trecho localizado')
