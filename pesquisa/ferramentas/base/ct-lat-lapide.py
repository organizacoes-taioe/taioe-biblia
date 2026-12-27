"""Cornélio a Lápide, Commentaria in Canticum Canticorum (Vivès, t. VII, 1868: caps. 1–3; t. VIII: caps. 3–8; OCR do archive.org).
Uso: python3 -I -X utf8 pesquisa/ferramentas/base/ct-lat-lapide.py"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
T = importlib.import_module('ct-lat-comum')
C = T.C
IDS = {7: 'commentariainscr07lapi', 8: 'commentariainscr08lapi'}
L = {v: C.ler(C.baixar(f'https://archive.org/download/{i}/{i}_djvu.txt', f'lapide_vives_t{v}_djvu.txt', minimo=1000000)).split('\n')
     for v, i in IDS.items()}


def acha(v, rx, de=0):
    return next(i for i in range(de, len(L[v])) if re.search(rx, L[v][i]))


a7 = 66490
c1, c2, c3 = (acha(7, r'^CAPUT %s\.' % n, a7 + 3000) for n in ('PRIMUM', 'SECUNDUM', 'TERTIUM'))
f7 = acha(7, 'FINIS SECUNDAE PARTIS', c3)
ini8 = acha(8, '^COMMENTARIA', 100)
q4 = acha(8, r'CAPUT QUARTUM', ini8)
q5 = acha(8, r'CAPUT QUINTUM', q4)   # o cap. V de Lápide abre com o texto todo (Vg 5); «Veniat dilectus» (nosso 4,16b) vai com ele
q6 = acha(8, r'^QUO ABIIT DILECTUS', q5)                                # Vg 5,17 = nosso 6,1
q7 = acha(8, r'REVERTERE, REVERTERE , SULAMITIS', q6 + 500)             # Vg 6,12 = nosso 7,1
q8 = acha(8, r'^CAPUT OCTAVUM', q7)
f8 = acha(8, r'COMPENDIUM', q8)
partes = [(1, 7, a7, c2), (2, 7, c2, c3), (3, 7, c3, f7), (3, 8, ini8, q4), (4, 8, q4, q5), (5, 8, q5, q6),
          (6, 8, q6, q7), (7, 8, q7, q8), (8, 8, q8, f8)]
arqs, caps = [], []
for cap, v, a, b in partes:
    slug = 'lapide-commentaria-in-canticum' + (f'-t{v}' if cap == 3 else '')
    corpo = re.sub(r'\n{3,}', '\n\n', '\n'.join(L[v][a:b]))
    C.gravar(cap, slug, 'Cornélio a Lápide, Commentaria in Canticum Canticorum', {
        'Autor': 'Cornélio a Lápide (1567–1637)', 'Obra': 'Commentaria in Canticum Canticorum',
        'Passagem': f'Ct {cap} (nossa numeração)', 'Edição': f'Paris, Vivès, 1868, t. {v}', 'Fonte': f'https://archive.org/details/{IDS[v]}',
        'Cobre': f'o capítulo (linhas {a + 1}–{b} do OCR)' + (' — começo no t. VII, resto no t. VIII' if cap == 3 else ''),
        'Oriental': 'não', 'Língua': 'la'}, corpo, nota=C.NUMERACAO + '\nOCR sem correção.')
    arqs.append(f'{cap:03d}/base/{slug}.md ({len(corpo)})')
    caps.append(cap)
C.finalizar()
T.registrar('Commentaria in Canticum Canticorum', 'Cornélio a Lápide', caps, arqs, ['o «Compendium» do sentido literal no fim do t. VIII não foi cortado'])
