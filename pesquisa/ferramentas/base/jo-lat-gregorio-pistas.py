"""Gregório Magno fora das Moralia: citações de Jó nas notas de Migne (Homiliae in Evangelia, in Ezechielem, Regula pastoralis, Dialogi) e Paterio: só pistas.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/jo-lat-gregorio-pistas.py

Textos do Corpus Corporum já no cache (8053 Hom. in Evang. PL 76; 21412 Hom. in Ezech. PL 76; 21435 Reg. past. PL 77; 8063 Dialogi PL 77). Procura as remissões
«(Job. N, V)» das notas de Migne (numeração da Vulgata) e grava uma pista por remissão, com ~230 caracteres de contexto, no capítulo de Jó citado.
Paterio (Corpus 8106, PL 79): o *Liber testimoniorum* não tem seção sobre Jó (começa em Gênesis; o prólogo diz que Jó ficou de fora, por
causa das Moralia): só ausente no cap. 1. Odo de Cluny (*Epitome*, PL 133), Latcheno (*Egloga*, CCSL 145) e a Epitome de Paterio-ou-outro: não obtidos (ver relatório).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _jo_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jo-lat-gregorio-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
GRUPO = 'lat-gregorio-outras'
OBRAS = [(8053, 'Homiliae in Evangelia (PL 76)'), (21412, 'Homiliae in Ezechielem (PL 76)'), (21435, 'Regula pastoralis (PL 77)'), (8063, 'Dialogi (PL 77)')]
NOTA = re.compile(r'^\s+(\d+): \(([^)\n]*)\)')
REF = re.compile(r'(?<![A-Za-z])Job\.?\s*,?\s*([IVXL]+)\b\.?(?:\s*,?\s*([\d, \-–]+))?')
total = 0
for idno, nome in OBRAS:
    L = C.cc_linhas(idno)
    url = C.cc_url(idno)
    n = 0
    for i, l in enumerate(L):
        m = NOTA.match(l)
        if not m:
            continue
        for r in REF.finditer(m.group(2)):
            try:
                cap = C.romano(r.group(1))
            except Exception:
                continue
            if not 1 <= cap <= 42:
                continue
            ctx = ''
            for j in range(i, max(0, i - 80), -1):
                k = re.search(r'\[%s\]' % m.group(1), L[j])
                if k:
                    ctx = re.sub(r'\s+', ' ', ' '.join(L[max(0, j - 3):j]) + ' ' + L[j][:k.start()])[-230:]
                    break
            ref = f'Jó {cap}' + (f',{r.group(2).strip(" ,")}' if r.group(2) else '')
            C.pista(cap, GRUPO, f'Gregório Magno, {nome}, remissão de Migne «({m.group(2).strip()})» → {ref} (Vulgata; conferir): «…{ctx}» — {url}')
            n += 1
    print(nome, n)
    total += n
C.ausente(1, GRUPO, 'Paterio, Liber testimoniorum (Expositio Veteris ac Novi Testamenti, PL 79; Corpus 8106): não tem seção sobre Jó (o prólogo diz que Jó ficou de fora por causa das Moralia); os trechos das Moralia que cita estão sob outros livros bíblicos.')
C.ausente(1, GRUPO, 'Odo de Cluny, Epitome Moralium (PL 133, 105–512) e Latcheno (Laidcenn), Egloga de Moralibus in Iob (CCSL 145): resumos das Moralia; não baixados (sem texto no Corpus Corporum nem no cache); só pista: dependem do corte de Gregório, capítulo a capítulo.')
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'jo-lat-gregorio-pistas.py', 'Gregório Magno fora das Moralia (Hom. in Evang., Hom. in Ezech., Reg. past., Dialogi): remissões «(Job. N)» de Migne; Paterio ausente', ['_pistas-lat-gregorio-outras', '_ausentes-lat-gregorio-outras'],
            f'só pistas ({total} remissões); Paterio, Odo e Latcheno: ausentes/não obtidos')
