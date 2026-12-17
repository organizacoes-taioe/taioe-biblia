"""Rábano Mauro, Commentaria in Paralipomena (PL 109, 279–540), Livros III–IV (= 2 Crônicas), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2cr-lat-rabano.py

Texto 8903 do Corpus Corporum (https://mlat.uzh.ch/browser/cps_2.RabMau.CoInPa; já em cache/1cronicas). Os Livros III (caput I–IX) e IV (caput X–XXXVI, com lacunas) seguem a numeração da Vulgata
(= NV, salvo 1,18 e 13,23). Rábano não abre caput próprio para 11, 15, 19, 29 e 34. Conferido: 11, 15 e 19 não são comentados (ausente); 29 e 34 são separados dos vizinhos por programação dinâmica
(4-gramas da NV + palavras-chave), aproximados. Os demais: corte exato pelo «CAPUT».
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2cronicas_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), '2cr-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

URL = 'https://mlat.uzh.ch/browser/cps_2.RabMau.CoInPa'
GRUPO = 'lat-rabano'
L = C.cc_linhas(8903)
a3 = next(i for i, l in enumerate(L) if re.match(r'^\s+LIBER TERTIUS', l))
heads = []
for i in range(a3, len(L)):
    m = re.match(r'^\s+CAPUT\s+(\S+)', L[i])
    if m:
        t = m.group(1).rstrip('.')
        n = 1 if t == 'PRIMUM' else (32 if t == 'VXXII' else C.romano(t))
        heads.append((n, i))
fim = next(i for i, l in enumerate(L) if l.startswith('Explicit Liber IV'))
nums = [n for n, i in heads]
assert nums == sorted(nums), nums
print('caput:', nums)
starts = dict(heads)
bounds = sorted(starts.items(), key=lambda x: x[1])
seg, aprox = {}, set()
for k, (n, a) in enumerate(bounds):
    b = bounds[k + 1][1] if k + 1 < len(bounds) else fim
    prox = bounds[k + 1][0] if k + 1 < len(bounds) else 37
    # cap. sem caput próprio entre n e prox: fica dentro deste trecho
    lacunas = list(range(n + 1, prox))
    if lacunas:
        sub = G.dividir_n(C, L, a, b, n, lacunas[-1])
        for c, (x, y) in sub.items():
            seg[c] = (x, y)
            if c != n:
                aprox.add(c)
        if n not in seg:
            seg[n] = (a, a)
        # o 1.º cap. (n) pode ter ficado só com o cabeçalho; garantir início
        if n in sub:
            seg[n] = (a, sub[n][1])
    else:
        seg[n] = (a, b)
seg[1] = (a3, seg[1][1])
for cap in C.CAPS:
    if cap not in seg or seg[cap][1] - seg[cap][0] < 2:
        C.ausente(cap, GRUPO, f'Rábano, Commentaria in Paralipomena L. III–IV: nenhum trecho a 2 Cr {cap}: Rábano passa do caput anterior ao seguinte sem comentar este capítulo (conferido no texto).')
        continue
    a, b = seg[cap]
    corpo = C.cortar(L, a, b)
    ap = cap in aprox
    campos = {
        'Autor': 'Rábano Mauro (c. 780–856)',
        'Obra': 'Commentaria in Paralipomena, Livros III–IV (= 2 Crônicas)',
        'Passagem': f'2 Cr {cap} (Rábano, ' + (f'sem caput próprio: trecho dentro do caput anterior' if ap else f'caput {cap}') + '; numeração da Vulgata = NV, salvo 1,18 = Vg 2,1 e 13,23 = Vg 14,1)',
        'Edição': C.edicao_pl(109, corpo),
        'Fonte': URL,
        'Cobre': 'o comentário ao capítulo, inteiro (corte exato pelo «CAPUT»)' if not ap else 'o comentário ao capítulo; APROXIMADO: Rábano não abre caput próprio, e o corte entre os vizinhos é por 4-gramas da NV e palavras-chave',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Compilação alegórica e etimológica de Rábano (Jerônimo, Beda, Isidoro, Josefo; marcas de autoridade e notas «(CAP. N.)» de Migne ficam no texto). '
            'Em 2 Cr 10–36 Rábano salta muitos trechos históricos (paralelos de Reis) e comenta só o que dá sentido alegórico; fonte da Glossa neste livro. Texto da PL revisto no Corpus Corporum, com colunas «[col. …]».')
    C.gravar(cap, 'rabano-commentaria-in-paralipomena-l3-4', 'Rábano Mauro, Commentaria in Paralipomena (Livros III–IV = 2 Crônicas)', campos, corpo, nota)
    print(f'2 Cr {cap:2d}: linhas {a}-{b} ({b - a})' + (' aprox.' if ap else ''))
C.gravar_extras(GRUPO)
C.finalizar()
