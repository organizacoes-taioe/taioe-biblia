"""Efrém, comentário ao Diatessaron (versão latina do armênio, Aucher–Mösinger 1876; OCR do archive.org, baixado em cache/mateus/).
É harmonia: entra em cada capítulo o parágrafo que cita o texto de Marcos (Vulgata) e até dois parágrafos de comentário que o seguem.
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/mc-ori-efrem.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _marcos_comum as C
G = importlib.import_module('mc-gregos-comum')
import _mateus_comum as MT
import _lucas_comum as LC

L = C.ler(os.path.join(C.RAIZ, 'cache', 'mateus', 'efrem-moesinger.txt')).split('\n')
ini = next(i for i, l in enumerate(L) if re.match(r'\s*CAPUT L', l))
pars, cap_ef, n = [], [], 1
for b in re.split(r'\n\s*\n', '\n'.join(L[ini:])):
    b = b.strip()
    if b.startswith('CAPUT'):
        n += bool(pars)
        continue
    if len(b) < 60 or re.match(r'\d\s*[.\-•]|[*!]', b):
        continue
    pars.append(re.sub(r'-\s*\n', '', b))
    cap_ef.append(n)


def mt(p):
    w = C.cap_vg(p, n=4, palavras=None)
    outro = max(max(M.cap_vg(p, n=4, palavras=None).values(), default=0) for M in (MT, LC))
    if w and max(w.values()) <= outro:
        return None
    if not w:
        return None
    m = max(w, key=w.get)
    return m if w[m] >= 2 and list(w.values()).count(w[m]) == 1 else None


anc = [mt(p) for p in pars]
por = {}
for i, c in enumerate(anc):
    if not c:
        continue
    j = i + 1
    while j < len(pars) and j <= i + 2 and not anc[j] and cap_ef[j] == cap_ef[i]:
        j += 1
    por.setdefault(c, {})
    for k in range(i, j):
        por[c][k] = f'[cap. {cap_ef[k]} do comentário] {pars[k]}'
for c, d in sorted(por.items()):
    C.gravar(c, 'efrem-in-diatessaron', 'Santo Efrém, comentário ao Diatessaron (passagens sobre o texto de Marcos)',
             G.campos('Santo Efrém, o Sírio (c. 306–373)', 'Evangelii concordantis expositio (versão armênia; latim de Aucher–Mösinger, 1876)', f'Mc {c}',
                      'Mösinger, Veneza, 1876', 'https://archive.org/details/evangeliiconcor00ephrgoog', 'os parágrafos que citam Marcos e o comentário imediato', 'lat'),
             '\n\n'.join(d[k] for k in sorted(d)),
             'Harmonia dos quatro evangelhos: conferir se o passo comentado é o de Marcos ou o paralelo. Escolha por script (frases iguais às da Vulgata): é uma amostra, não tudo. Só o parágrafo em que a frase de Marcos vence as de Mateus e Lucas. OCR não revisto. A tradução latina é do armênio; o siríaco (Leloir, 1963) é edição moderna.')
C.finalizar()
G.registrar('mc-ori-efrem.py', 'Efrém, comentário ao Diatessaron (latim)', list(por), len(por), 'seleção por script; amostra, não exaustiva')
print({c: len(d) for c, d in sorted(por.items())}, len(pars))
