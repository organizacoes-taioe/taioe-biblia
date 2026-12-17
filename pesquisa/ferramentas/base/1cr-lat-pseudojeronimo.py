"""Pseudo-Jerônimo, Quaestiones Hebraicae in libros Regum et Paralipomenon, «In librum I Paralipomenon» (PL 23, 1365 ss.; Corpus Corporum 7140), por capítulo.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/1cr-lat-pseudojeronimo.py

O texto do Corpus traz cada nota marcada «[N]» no corpo e, ao pé, a remissão «(Cap. X.--Vers. n.)» ou só «(Vers. n.)» (o capítulo vale até a próxima «Cap.»). Cada nota vai ao capítulo da
Nova Vulgata: Vulgata 6,1-15 = hebr. 5,27-41 e Vulgata 6,16-81 = hebr. 6,1-66. Nota sem referência de versículo (rara) herda a anterior.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1cronicas_comum as C

URL = 'https://mlat.uzh.ch/browser/cps_2.AuInHiS.QuHeInL'
GRUPO = 'lat-pseudojeronimo'
L = C.cc_linhas(7140)
a0 = next(i for i, l in enumerate(L) if re.match(r'^\s*IN LIBRUM I PARALIPOMENON', l))
a1 = next(i for i, l in enumerate(L) if re.match(r'^\s*IN LIBRUM II PARALIPOMENON', l))
seg = L[a0 + 1:a1]
# separa corpo e notas de rodapé (bloco entre a linha ____ e a próxima marca de coluna)
corpo, notas, em_nota = [], {}, False
for l in seg:
    s = l.strip()
    if re.match(r'^_{20,}$', s):
        em_nota = True
        continue
    if C.COL_RE.match(s):
        em_nota = False
    if em_nota:
        m = re.match(r'^(\d+): \((.*)$', s)
        if m:
            notas[int(m.group(1))] = m.group(2).rstrip(')').strip()
        continue
    corpo.append(l)
txt = '\n'.join(corpo)
# começos de entrada: [N] no começo de linha cuja nota é de capítulo/versículo
marcas = [m for m in re.finditer(r'^\[(\d+)\]', txt, flags=re.M) if re.match(r'(Cap\.|Vers\.)', notas.get(int(m.group(1)), ''))]
cap_vg = None
entradas = []
for k, m in enumerate(marcas):
    n = int(m.group(1))
    ref = notas[n]
    mc = re.match(r'Cap\.\s*([IVXL]+)\b', ref)
    if mc:
        cap_vg = C.romano(mc.group(1))
    mv = re.search(r'Vers\.\s*(\d+)', ref)
    v = int(mv.group(1)) if mv else None
    b = marcas[k + 1].start() if k + 1 < len(marcas) else len(txt)
    t = txt[m.end():b].strip()
    col = None
    for mm in re.finditer(r'^\[col\. (\w+)\]$', txt[:m.start()], flags=re.M):
        col = mm.group(1)
    capnv, vnv = cap_vg, v
    if cap_vg == 6 and v:
        capnv, vnv = (5, v + 26) if v <= 15 else (6, v - 15)
    if not capnv:
        continue
    entradas.append((capnv, vnv, ref, t, col))
por_cap = {}
for e in entradas:
    por_cap.setdefault(e[0], []).append(e)
print('entradas:', len(entradas), {c: len(v) for c, v in sorted(por_cap.items())})
for cap in C.CAPS:
    es = por_cap.get(cap)
    if not es:
        C.ausente(cap, GRUPO, 'pseudo-Jerônimo, Quaestiones Hebraicae, In librum I Paralipomenon (PL 23, 1365 ss.): nenhuma nota a este capítulo.')
        continue
    partes = []
    for capnv, vnv, ref, t, col in es:
        cab = f'### 1 Cr {capnv}' + (f',{vnv}' if vnv else '') + (f'  (PL 23, col. {col}; «{ref}»)' if col else f'  («{ref}»)')
        partes.append(cab + '\n\n' + re.sub(r'\n?\[col\. \w+\]\n?', '\n', t).strip())
    corpo_cap = '\n\n'.join(partes)
    cols = [e[4] for e in es if e[4]]
    ed = 'PL 23, ' + (cols[0] + (f'–{cols[-1]}' if cols[-1] != cols[0] else '') if cols else '1365 ss.')
    campos = {
        'Autor': 'Pseudo-Jerônimo (Corpus Corporum: «Hieronymus Stridonensis?»; coletânea de Quaestiones hebraicae, atribuída a Jerônimo, de autor incerto)',
        'Obra': 'Quaestiones Hebraicae in libros Regum et Paralipomenon: In librum I Paralipomenon',
        'Passagem': f'1 Cr {cap} (versículos: ' + ', '.join(str(e[1]) for e in es if e[1]) + ')',
        'Edição': ed,
        'Fonte': URL,
        'Cobre': f'{len(es)} nota(s) ao capítulo, cada uma encabeçada por capítulo e versículo (numeração da NV; Vulgata 6 convertida)',
        'Oriental': 'não',
        'Língua': 'la',
    }
    nota = ('Notas filológicas e etimológicas curtas (nomes hebraicos, divergências entre os Paralipômenos, Gênesis e Reis); material de «hebraica veritas» de Jerônimo e de Rábano. '
            'Valioso para as genealogias de 1 Cr 1–9. Texto da PL no Corpus Corporum; colchetes «[Ms. …]», «[Al. …]» são variantes de Migne.')
    C.gravar(cap, 'pseudo-jeronimo-quaestiones-hebraicae-1par', 'Pseudo-Jerônimo, Quaestiones Hebraicae, In librum I Paralipomenon', campos, corpo_cap, nota)
    print(f'1 Cr {cap}: {len(es)} notas')
C.gravar_extras(GRUPO)
C.finalizar()
