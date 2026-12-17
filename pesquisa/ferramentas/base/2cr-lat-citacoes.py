"""Citações de II Paralipomenon em obras latinas que NÃO comentam o livro (Comestor, Ruperto de Deutz, Beda, Hugo de S. Vítor, Isidoro, Pedro de Riga): só pistas.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/2cr-lat-citacoes.py

Procura, nas notas de Migne dos textos do Corpus Corporum, as remissões «(II Par. N)» / «(II Paralip. N, v)» e grava cada uma como pista no capítulo citado (`_pistas-lat-citacoes.md`),
com o contexto (cerca de 260 caracteres antes da nota). Obras sem nenhuma remissão viram `_ausentes-lat-obras.md` em todos os capítulos (uma linha só).
Não cobre menções sem número («como se lê nos Paralipômenos»).
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2cronicas_comum as C

OBRAS = [
    (10873, 'Ruperto de Deutz, De Trinitate et operibus eius (PL 167–169)', 'https://mlat.uzh.ch/browser/cps_2.RupTui.DeTrOp'),
    (11575, 'Pedro Comestor, Historia scholastica (PL 198)', 'https://mlat.uzh.ch/browser/cps_2.PetCom.HisSch'),
    (8467, 'Beda, Quaestiones in libros Regum (PL 93)', 'https://mlat.uzh.ch/browser/cps_2.Beda.QuInLiR'),
    (8485, 'Pseudo-Beda, Quaestiones super libros Regum (PL 93)', 'https://mlat.uzh.ch/browser/cps_2.AuInBed.QuSuLiR'),
    (11055, 'Hugo de S. Vítor, Adnotationes in libros Regum (PL 175)', 'https://mlat.uzh.ch/browser/cps_2.HuDeSVi.AdInLiR'),
    (21433, 'Isidoro de Sevilha, Quaestiones in Vetus Testamentum (PL 83)', 'https://mlat.uzh.ch/browser/cps_2.IsiHis.QuInVeT'),
    (11794, 'Pedro de Riga, Aurora (fragmentos, Corpus 11794)', 'https://mlat.uzh.ch/browser/cps_2.PeDeRiA.FrExAu'),
]
REF = re.compile(r'(?<![IVX])\b(?:II|2)\s*(?:Par|Paral|Paralip)\w*\.?\s*,?\s*(?:cap\.\s*)?([IVXL]+)\b\.?(?:\s*,?\s*(\d+))?')
sem = []
total = 0
for idno, nome, url in OBRAS:
    txt = C.cc_texto(idno)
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
            if not 1 <= cap <= 36:
                continue
            ctx = re.sub(r'\[\d+\]|\s+', ' ', corpo[max(0, m.start() - 260):m.start()]).strip()
            ctx = re.sub(r'_{10,}(?: \d+: \([^)]*\))+', '', ctx)
            ctx = re.sub(r'-{5,}\[page \w+\]-{5,}', ' ', ctx)
            ref = f'2 Cr {cap}' + (f',{r.group(2)}' if r.group(2) else '')
            C.pista(cap, 'lat-citacoes', f'{nome}, remissão de Migne «({nt.strip()})» → {ref} (versículos pela Vulgata): «…{ctx}» — {url}')
            n_obra += 1
    print(f'{nome}: {n_obra} remissões')
    total += n_obra
    if not n_obra:
        sem.append(nome)
print('total', total)
for cap in C.CAPS:
    if sem:
        C.ausente(cap, 'lat-obras', 'Sem remissão numerada a II Paralipomenon, nem comentário a ele, no texto do Corpus Corporum de: ' + '; '.join(sem) + '. (Só menções soltas «nos Paralipômenos», não procuradas.)')
C.gravar_extras('lat-citacoes')
C.gravar_extras('lat-obras')
C.finalizar()
