#!/usr/bin/env python3
"""Passagens latinas célebres que a varredura deixou só em pista (Cipriano, Tertuliano: o Tau de Ez 9,4; Noé, Daniel e Jó, Ez 14).

    python3 -I -X utf8 pesquisa/ferramentas/base/ez-mod-avulsos.py
"""
import glob, importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _ezequiel_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'ez-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)

# (autor, arquivo, cap, idno, obra, padrão que ancora o trecho)
ALVOS = [('São Cipriano de Cartago (m. 258)', 'cipriano', 9, 117, 'Ad Demetrianum', r'Ezech\w*\.? IX, 4'),
         ('São Cipriano de Cartago (m. 258)', 'cipriano', 9, 21445, 'Testimonia adversus Judaeos II, 22', r'Ezech\w*\.? IX, 4|Transi per mediam'),
         ('São Cipriano de Cartago (m. 258)', 'cipriano', 14, 121, 'De lapsis', r'No[eë],? Daniel'),
         ('Tertuliano (c. 160–c. 225)', 'tertuliano-tau', 9, None, 'Adversus Marcionem III, 22 / Adversus Judaeos 11', r'signum Tau|signa Tau|littera Graecorum Tau|nota Tau|ipsa est enim littera')]


def achar_arq(idno):
    return next(iter(sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '*', '**', f'cc_{idno}.txt'), recursive=True))), None)


def candidatos(idno, obra):
    if idno:
        return [(idno, achar_arq(idno))]
    out, vistos = [], set()
    for f in sorted(glob.glob(os.path.join(C.RAIZ, 'cache', '*', '**', 'cc_*.txt'), recursive=True)):
        n = os.path.basename(f)
        if n in vistos:
            continue
        vistos.add(n)
        cab = C.ler(f)[:900].split('\n')
        if len(cab) > 4 and cab[3].startswith('Tertullianus') and re.search(r'(?i)adversus marcionem|adversus judaeos', cab[4]):
            out.append((int(re.search(r'\d+', n).group(0)), f))
    return out


grupos = {}
for autor, arq, cap, idno, obra, rx in ALVOS:
    for i, f in candidatos(idno, obra):
        if not f:
            continue
        L = C.cc_limpo(C.ler(f)).split('\n')
        z = next((k for k, l in enumerate(L) if re.search(rx, l)), None)
        if z is None:
            print('não achado', arq, cap, i)
            continue
        m = re.match(r'\s*(\d+): \(', L[z])   # âncora numa nota de Migne: vai à chamada no corpo
        if m:
            z = next((k for k in range(z) if f'[{m.group(1)}]' in L[k]), z)
        a, b = max(0, z - 18), min(len(L) - 1, z + 18)
        while a > 0 and a > z - 26 and L[a - 1].strip():
            a -= 1
        while b < len(L) - 1 and b < z + 26 and L[b + 1].strip():
            b += 1
        nome = L and C.ler(f)[:900].split('\n')[4].strip()
        grupos.setdefault((autor, arq, cap), []).append((i, nome, C.ultima_col(L, a), C.cortar(L, a, b + 1)))
caps = set()
for (autor, arq, cap), it in grupos.items():
    C.gravar(cap, f'{arq}-passagens-sobre-ezequiel', f'{autor}: passagens sobre Ezequiel {cap}',
             {'Autor': autor, 'Obra': '; '.join(sorted({x[1] for x in it})), 'Passagem': f'Ez {cap}; {len(it)} trecho(s)', 'Edição': 'Patrologia Latina (Corpus Corporum)',
              'Fonte': ' ; '.join(f'https://mlat.uzh.ch/browser?text={x[0]}' for x in it), 'Cobre': 'o parágrafo (corte APROXIMADO)', 'Oriental': 'não', 'Língua': 'la'},
             '\n\n'.join(f'**[{autor.split(" (")[0]}, {n}, col. {c} (cc {i}); Ez {cap}]**\n\n{t}' for i, n, c, t in it))
    caps.add(cap)
    print(arq, cap, len(it), [len(x[3]) for x in it])
M.registrar('ez-mod-avulsos', 'Cipriano e Tertuliano (Tau; Noé, Daniel e Jó)', caps, 'trechos ancorados à mão', arquivos=len(grupos))
