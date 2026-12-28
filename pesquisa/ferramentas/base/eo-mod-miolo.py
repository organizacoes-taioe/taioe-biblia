"""Conferência do miolo dos arquivos latinos de passagens do grupo mod: cap_vg em cada trecho rotulado.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/eo-mod-miolo.py

Rodar UMA vez, depois de eo-mod-latinos.py. Fica: capítulo do arquivo dominante (ou empate);
frase célebre do capítulo no trecho; citação «confirmada pelo texto» com 2+ pontos do capítulo. Senão: vai para o capítulo dominante
(2+ pontos) ou sai (vira pista em _pistas-mod-miolo.md).
"""
import collections, glob, importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _eclesiastico_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'eo-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
ROT = re.compile(r'^(?=\*\*\[)', re.M)


def arq(c, n):
    return os.path.join(C.JOS, f'{c:03d}', 'base', n)


def chave(x):
    corpo = x.split('\n', 1)[1] if '\n' in x else x
    return re.sub(r'\[col\. \w+\]|\s+', '', corpo)[:300]


dados = {}   # (cap, nome) -> [cabeçalho, [trechos]]
for c in C.CAPS:
    for f in glob.glob(arq(c, '*-sobre-eclesiastico.md')):
        t = C.ler(f)
        n = os.path.basename(f)
        if '- Língua: la' not in t or n.split('-passagens')[0] not in ('agostinho', 'ambrosio', 'jeronimo', 'gregorio-magno', 'cipriano', 'cassiano-isidoro', 'bento', 'bernardo', 'padres', 'medievais', 'poetas'):
            continue
        ps = ROT.split(t)
        dados[(c, n)] = [ps[0], [p.strip('\n') for p in ps[1:]]]
cont = collections.Counter()
mover, mexidos = [], set()
for (c, n), (cab, trs) in dados.items():
    fica = []
    for x in trs:
        rot, corpo = x.split('\n', 1)
        pts = C.cap_vg(corpo, palavras=None)
        cont['medidos'] += 1
        low = corpo.lower()
        if pts.get(c, 0) and pts[c] == max(pts.values()):
            fica.append(x); cont['dominante'] += 1
        elif any(cc == c and r.search(low) for cc, v, r in M.FRASES):
            fica.append(x); cont['frase'] += 1
        elif 'confirmada pelo texto' in rot and (pts.get(c, 0) >= 1 or max(pts.values(), default=0) < 3):
            fica.append(x); cont['citação com texto'] += 1
        else:
            d = max(pts, key=lambda k: (pts[k], -k)) if pts else None
            mexidos.add((c, n))
            if d and pts[d] >= 2:
                mover.append((d, n, c, x, cab))
            else:
                cont['saíram (sem texto do capítulo)'] += 1
                C.pista(c, 'mod-miolo', rot.strip('*[]')[:220])
    dados[(c, n)][1] = fica
for d, n, c, x, cab in mover:
    if (d, n) not in dados:
        cab2 = re.sub(r'(Eclesiástico|Eclo) ' + str(c) + r'(?!\d)', lambda m: f'{m.group(1)} {d}', cab)
        dados[(d, n)] = [cab2, []]
    if any(chave(x) == chave(y) for y in dados[(d, n)][1]):
        cont['saíram (já estava no capítulo certo)'] += 1
        continue
    rot, corpo = x.split('\n', 1)
    dados[(d, n)][1].append(rot.rstrip('*]') + f'; movido do cap. {c} pela conferência do miolo]**\n' + corpo)
    mexidos.add((d, n)); cont['mudaram de capítulo'] += 1
for c, n in mexidos:
    cab, trs = dados[(c, n)]
    f = arq(c, n)
    if not trs:
        if os.path.exists(f):
            os.remove(f)
        continue
    cab = re.sub(r'(- Passagem: [^\n]*?; )\d+ (trecho|parágrafo)', lambda m: f'{m.group(1)}{len(trs)} {m.group(2)}', cab)
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, 'w', encoding='utf-8', newline='\n').write(cab + '\n\n'.join(trs) + '\n')
C.gravar_extras('mod-miolo')
M.registrar('eo-mod-miolo', 'Conferência do miolo (cap_vg) dos trechos latinos', sorted({c for c, n in mexidos}), str(dict(cont)))
print(dict(cont))
