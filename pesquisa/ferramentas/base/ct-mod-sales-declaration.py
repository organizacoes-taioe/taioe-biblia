"""São Francisco de Sales, «Explication mystique du Cantique des cantiques» (a Déclaration mystique): os seis discursos e a dissertação final.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/ct-mod-sales-declaration.py

Precisa de cache/cantico/modernos/santos/sales-opuscules.txt = https://archive.org/download/bub_gb_WPT9QrYYGAMC/bub_gb_WPT9QrYYGAMC_djvu.txt
(Œuvres complètes, volume «Opuscules», OCR; não é a edição de Annecy).
"""
import importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _cantico_comum as C
_sp = importlib.util.spec_from_file_location('M', os.path.join(AQUI, 'ct-mod-comum.py'))
M = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(M)
L = C.ler(os.path.join(C.CACHE, 'modernos', 'santos', 'sales-opuscules.txt')).split('\n')


def achar(rx, depois=0):
    return next(i for i in range(depois, len(L)) if re.match(rx, L[i]))


ini = achar(r'EXPLICATION\s+MYSTIQUE')
d = [achar(r'DISCO[ÜU]RS\s+I\.', ini), achar(r'DISCOURS\s+il\.', ini), achar(r'DISCOUIIS\s+III', ini), achar(r'DISCOURS\s+IV', ini), achar(r'DISCOURS\s+V\.,', ini), achar(r'DISCOURS\s+VI\.', ini)]
diss = achar(r'DISSERTATION', ini) - 15
fim = next((i for i in range(diss + 20, len(L)) if 'FIN DES OPUSCULES' in ' '.join(L[i].split())), diss + 660)


def seg(a, b):
    out = [x.strip() for x in L[a:b] if x.strip() and not re.search(r'Digitized by|OPUSCULES|DE\s+S\.\s+FRAN', x)]
    return re.sub(r'-\n\s*', '', '\n'.join(out))


PARTES = [('Prefácio, argumento e Discurso I (Ct 1,1–2,7)', seg(ini, d[1]), (1, 2)), ('Discurso II (a partir de Ct 2,8)', seg(d[1], d[2]), (2, 3)), ('Discurso III (a partir de Ct 3,6)', seg(d[2], d[3]), (3, 4)),
          ('Discurso IV (a partir de Ct 5,2)', seg(d[3], d[4]), (5, 6)), ('Discurso V (a partir de Ct 7,1, «Revertere»)', seg(d[4], d[5]), (7,)), ('Discurso VI (a partir de Ct 8,5)', seg(d[5], diss), (8,)),
          ('Dissertação sobre «Osculetur me» e «Meliora sunt ubera tua» (Ct 1,2)', seg(diss, fim), (1,))]
for c in C.CAPS:
    it = [(t, x) for t, x, caps in PARTES if c in caps]
    C.gravar(c, 'sales-declaration-mystique', f'São Francisco de Sales: Explication (Déclaration) mystique du Cantique des cantiques, Ct {c}',
             {'Autor': 'São Francisco de Sales (1567–1622)', 'Obra': 'Explication mystique du Cantique des cantiques', 'Passagem': f'Ct {c}', 'Edição': 'Œuvres complètes, vol. «Opuscules» (edição antiga, OCR; não é a de Annecy)',
              'Fonte': 'https://archive.org/details/bub_gb_WPT9QrYYGAMC', 'Cobre': '; '.join(t for t, _ in it), 'Oriental': 'não', 'Língua': 'fr'},
             '\n\n'.join(f'**[{t}]**\n\n{x}' for t, x in it), nota='A obra segue o Cântico por discursos, não por capítulo: o discurso que atravessa dois capítulos vai nos dois (limites APROXIMADOS). OCR não corrigido.')
M.registrar('ct-mod-sales-declaration', 'Francisco de Sales, Explication mystique du Cantique', C.CAPS, 'inteira; limites dos discursos aproximados; OCR')
print([(t[:14], len(x)) for t, x, _ in PARTES], fim - diss)
