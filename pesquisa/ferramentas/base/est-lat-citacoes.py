"""Citações de Ester nas notas de Migne de textos do Corpus Corporum já baixados (caches de outros livros): só pistas.

    python3 -I -X utf8 pesquisa/ferramentas/base/est-lat-citacoes.py

Percorre os cc_<idno>.txt de pesquisa/cache/*/ (sem baixar nada) e procura nas notas de Migne as remissões «(Esther IV, 15)», «(Esther XII)» etc. (numeração da Vulgata de Jerônimo);
cada uma vira pista no capítulo citado (`_pistas-lat-citacoes.md`), com ~260 caracteres de contexto. Ficam de fora os textos que já têm arquivo próprio (Rábano, Glossa, Comestor). Não cobre menções sem número. Autores/obras no cabeçalho do texto.
"""
import glob, os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'est-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
R = os.path.join(C.RAIZ, 'cache')
PROPRIOS = {'cc_11575.txt', 'cc_8907.txt', 'cc_8948.txt', 'cc_10885.txt'}
REF = re.compile(r'(?<![A-Za-z])(?:Esther|Hester|Est|Esth)\.?\s*,?\s*(?:cap\.\s*)?([IVXL]+)\b\.?(?:\s*,?\s*(\d+))?')
vistos = {}
for f in sorted(glob.glob(os.path.join(R, '*', 'cc_*.txt'))):
    vistos.setdefault(os.path.basename(f), f)
total, obras = 0, 0
for b, f in sorted(vistos.items(), key=lambda x: int(re.search(r'\d+', x[0]).group())):
    if b in PROPRIOS:
        continue
    txt = C.ler(f)
    cab = txt.split('\n')[:8]
    nome = ' — '.join(x.strip() for x in cab[3:5] if x.strip())
    url = (re.search(r'permalink: (\S+)', txt) or [None, ''])[1]
    corpo = C.cc_corpo(txt)
    notas = {int(m.group(1)): m.group(2) for m in re.finditer(r'^\s+(\d+): \(([^)\n]*)\)', corpo, flags=re.M)}
    n_obra = 0
    for m in re.finditer(r'\[(\d+)\]', corpo):
        nt = notas.get(int(m.group(1)))
        if not nt:
            continue
        for r in REF.finditer(nt):
            try:
                cap = C.romano(r.group(1))
            except Exception:
                continue
            if not 1 <= cap <= 16:
                continue
            ctx = re.sub(r'\[\d+\]|\s+', ' ', corpo[max(0, m.start() - 260):m.start()]).strip()
            ctx = re.sub(r'_{10,}(?: \d+: \([^)]*\))+', '', ctx)
            ctx = re.sub(r'-{5,}\[page \w+\]-{5,}', ' ', ctx)
            vg = int(r.group(2)) if r.group(2) else 1
            ref = f'Est (Vg) {cap}' + (f',{r.group(2)}' if r.group(2) else '')
            nosso = C.cap_vg(cap, vg)
            if nosso != cap:
                ref += f' = nosso cap. {nosso} (acréscimo grego)'
            C.pista(nosso, 'lat-citacoes', f'{nome}, remissão de Migne «({nt.strip()})» → {ref} (Vulgata de Jerônimo, caps. 11–16 convertidos para o nosso capítulo; conferir o versículo): «…{ctx}» — {url}')
            n_obra += 1
    if n_obra:
        obras += 1
        total += n_obra
        print(f'{nome}: {n_obra}')
print('total', total, 'em', obras, 'obras')
C.gravar_extras('lat-citacoes')
C.finalizar()
G.registrar(C, 'est-lat-citacoes.py', 'Remissões «Esther N» de Migne em textos do Corpus Corporum já no cache (Agostinho, Cipriano, Pedro Damião, Beda Homilias, Rábano, Bernardo…)', ['_pistas-lat-citacoes'],
            f'só pistas ({total} remissões em {obras} obras); só os textos já baixados para outros livros (957 no cache), não o Corpus inteiro')
