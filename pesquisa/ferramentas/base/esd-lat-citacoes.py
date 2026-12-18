"""Citações de Esdras («I Esdrae») em obras latinas que NÃO comentam o livro: só pistas, mais os ausentes (Rábano, Hugo, Angelomo, Alcuíno, Ruperto, Beda das Quaestiones, Pseudo-Beda, Aurora).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/esd-lat-citacoes.py

Procura, nas notas de Migne dos textos do Corpus Corporum, as remissões «(I Esdr. N)» / «(I Esdrae N)» (a Vulgata chama Esdras «I Esdrae»; «II Esdrae» = Neemias; «III Esdrae» = o apócrifo) e grava cada uma como
pista no capítulo citado (`_pistas-lat-citacoes.md`), com o contexto (cerca de 260 caracteres antes da nota). Obras sem nenhuma remissão ficam em `_ausentes-lat-obras.md` (uma linha só).
Não cobre menções sem número («como se lê em Esdras»). Comestor e Isidoro já têm arquivo próprio (esd-lat-comestor.py, esd-lat-isidoro.py) e não entram aqui.
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'esd-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)

OBRAS = [
    (10873, 'Ruperto de Deutz, De Trinitate et operibus eius (PL 167–169)'),
    (8467, 'Beda, Quaestiones in libros Regum (PL 93)'),
    (8485, 'Pseudo-Beda, Quaestiones super libros Regum (PL 93)'),
    (11055, 'Hugo de S. Vítor, Adnotationes in libros Regum (PL 175)'),
    (21433, 'Isidoro de Sevilha, Quaestiones in Vetus Testamentum (PL 83, fora da seção «In Esdram»)'),
    (11794, 'Pedro de Riga, Aurora (fragmentos, Corpus 11794)'),
    (9034, 'Angelomo de Luxeuil, Enarrationes in libros Regum (PL 115)'),
    (8903, 'Rábano Mauro, Commentaria in Paralipomena (PL 109)'),
    (8905, 'Rábano Mauro, Commentaria in libros Regum (PL 109)'),
]
REF = re.compile(r'(?<![IVX])\b(?:I|1)\s*(?:Esdr|Esd)\w*\.?\s*,?\s*(?:cap\.\s*)?([IVXL]+)\b\.?(?:\s*,?\s*(\d+))?')
sem, total = [], 0
for idno, nome in OBRAS:
    url = C.cc_url(idno)
    txt = C.cc_texto(idno)
    corpo = C.cc_corpo(txt)
    notas = {int(m.group(1)): m.group(2) for m in re.finditer(r'^\s+(\d+): \(([^)\n]*)\)', corpo, flags=re.M)}
    ini_esdras = 0
    if idno == 21433:   # a seção «In Esdram» já tem arquivo próprio
        k = corpo.find('IN ESDRAM')
        corpo = corpo[:k] if k > 0 else corpo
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
            if not 1 <= cap <= 10:
                continue
            ctx = re.sub(r'\[\d+\]|\s+', ' ', corpo[max(0, m.start() - 260):m.start()]).strip()
            ctx = re.sub(r'_{10,}(?: \d+: \([^)]*\))+', '', ctx)
            ctx = re.sub(r'-{5,}\[page \w+\]-{5,}', ' ', ctx)
            ref = f'Esd {cap}' + (f',{r.group(2)}' if r.group(2) else '')
            C.pista(cap, 'lat-citacoes', f'{nome}, remissão de Migne «({nt.strip()})» → {ref} (versículos pela Vulgata): «…{ctx}» — {url}')
            n_obra += 1
    print(f'{nome}: {n_obra} remissões')
    total += n_obra
    if not n_obra:
        sem.append(nome)
print('total', total)
for cap in C.CAPS:
    C.ausente(cap, 'lat-obras', 'Sem comentário a Esdras nem remissão numerada «I Esdr. N» no texto do Corpus Corporum de: ' + ('; '.join(sem) if sem else '(nenhuma)') +
              '. Rábano Mauro não escreveu comentário a Esdras (PL 109 tem Paralipômenos, Judite, Ester, Macabeus); Hugo de S. Vítor, Angelomo e o Pseudo-Beda só comentam Regum; '
              'Alcuíno não tem comentário a Esdras; Ruperto de Deutz não tem comentário a Esdras (só remissões soltas em De Trinitate); Beda: os comentários a Esdras e Neemias estão em esd-lat-beda.py '
              '(as Quaestiones in Regum só citam o livro). (Menções soltas sem número não foram procuradas.)')
C.gravar_extras('lat-citacoes')
C.gravar_extras('lat-obras')
C.finalizar()
G.registrar(C, 'esd-lat-citacoes.py', 'Remissões «I Esdr. N» de Migne (Ruperto, Beda Quaest., Pseudo-Beda, Hugo, Isidoro, Aurora, Angelomo, Rábano) + ausentes', ['_pistas-lat-citacoes', '_ausentes-lat-obras'],
            f'só pistas ({total} remissões); sem comentário próprio a Esdras: Rábano, Hugo, Angelomo, Alcuíno, Ruperto, Pseudo-Beda')
