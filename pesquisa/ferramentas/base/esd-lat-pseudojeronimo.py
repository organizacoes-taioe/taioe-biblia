"""Pseudo-Jerônimo, Quaestiones Hebraicae in libros Regum et Paralipomenon (PL 23, 1329–1402; Corpus 7140): a única entrada que toca Esdras.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pesquisa/ferramentas/base/esd-lat-pseudojeronimo.py

O texto acaba em «In librum II Paralipomenon», com a nota a 2 Cr 36,22 («Anno primo Cyri…», remissão de Migne «(I Esdrae I)»), que é o começo de Esd 1,1-3. Não há seção sobre Esdras nem
Neemias nessa obra; só essa entrada final vai para Esd 1, por ser o mesmo texto (2 Cr 36,22-23 = Esd 1,1-3). O resto fica ausente (`_ausentes-lat-pseudojeronimo.md`, Esd 2–10).
"""
import os, re, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _esdras_comum as C
_sp = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'esd-lat-comum.py'))
G = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(G)
URL = 'https://mlat.uzh.ch/browser/cps_2.AuInHiS.QuHeInL'
GRUPO = 'lat-pseudojeronimo'
L = C.cc_linhas(7140)
a = next(i for i in range(len(L) - 80, len(L)) if re.match(r'^\[\d+\]Anno primo Cyri', L[i]))
corpo = C.cortar(L, a, len(L))
campos = {
    'Autor': 'Pseudo-Jerônimo (Quaestiones Hebraicae in libros Regum et Paralipomenon; autor incerto, séc. VII–VIII?)',
    'Obra': 'Quaestiones Hebraicae in libros Regum et Paralipomenon, «In librum II Paralipomenon», nota a 2 Cr 36,22',
    'Passagem': 'Esd 1,1-3 (= 2 Cr 36,22-23; a nota de Migne remete a «I Esdrae I»)',
    'Edição': C.edicao_pl(23, corpo),
    'Fonte': URL,
    'Cobre': 'só a última nota da obra (Ciro, o decreto, Isaías 45,1; «Josias e Cyrus» nomeados antes de nascer); não há comentário a Esdras nesta obra',
    'Oriental': 'não',
    'Língua': 'la',
}
C.gravar(1, 'pseudojeronimo-quaestiones-hebraicae-cyrus', 'Pseudo-Jerônimo, Quaestiones Hebraicae: nota a 2 Cr 36,22 (= Esd 1,1)', campos, corpo,
         'Entrada única, em 2 Cr 36,22; já está também no arquivo de 2 Cr 36 do outro livro (lá aparece como a última nota). Texto da PL revisto no Corpus Corporum.')
for cap in range(2, 11):
    C.ausente(cap, GRUPO, 'Pseudo-Jerônimo, Quaestiones Hebraicae in libros Regum et Paralipomenon: a obra não tem seção sobre Esdras (a última entrada é 2 Cr 36,22 = Esd 1,1-3).')
print('Esd 1: linhas', a, len(L))
C.gravar_extras(GRUPO)
C.finalizar()
G.registrar(C, 'esd-lat-pseudojeronimo.py', 'Pseudo-Jerônimo, Quaestiones Hebraicae (PL 23, Corpus 7140)', ['pseudojeronimo-quaestiones-hebraicae-cyrus'],
            'só a nota final a 2 Cr 36,22 (= Esd 1,1); sem Esdras próprio; ausente em 2–10')
