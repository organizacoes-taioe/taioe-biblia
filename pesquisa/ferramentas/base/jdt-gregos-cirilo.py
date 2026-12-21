"""São Cirilo de Alexandria (PG 68-77) por nome, frase típica e citação da LXX de Judite (REGRAS_JDT em _judite_gregos.py). Nenhum Padre grego comentou Judite seguidamente: são passagens.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 jdt-gregos-cirilo.py

Grava judite/<ccc>/base/cirilo-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _judite_gregos as G, _judite_comum as C

AUT = {'Cirilo': 'São Cirilo de Alexandria (c. 376–444)'}
VOL = {'Cirilo': '68–77'}
falhas, fontes = [], []
fontes += G.colher('Cyril of Alexandria_PG 68-77', 'Cirilo', [(x + '.pdf', x) for x in ['Collectio dictorum veteris testamenti', 'Commentarius in Isaiam prophetam', 'Commentarius in xii prophetas minores', 'Contra Julianum', 'De adoratione et cultu in spiritu et veritate', 'Expositio in Psalmos', 'Fragmenta in Danielem', 'Fragmenta in Ezechielem', 'Fragmenta in Jeremiam', 'Fragmenta in libros Regum', 'Glaphyra in Pentateuchum', 'Commentarii in Lucam_', 'Commentarii in Matthaeum', 'Epistulae paschales sive Homiliae paschales', 'De sancta trinitate dialogi', 'Adversus eos qui negant offerendum esse pro defunctis', 'De exitu animi', 'Fragmenta in Acta apostolorum et in epistulas catholicas', 'Fragmenta in sancti Pauli epistulam ad Romanos', 'Fragmenta in sancti Pauli epistulam i ad Corinthios', 'Fragmenta in sancti Pauli epistulam ad Hebraeos', 'Quod unus sit Christus ok', 'Responsiones ad Tiberium diaconum sociosque suos', 'Fragmenta in Canticum canticorum', 'Homiliarum incertarum fragmenta']], falhas, 'cir')
print(len(fontes), 'obras;', falhas)
PISTAS = [(13, 'Cirilo de Alexandria, Glaphyra e In Isaiam: «a mulher que cortou a cabeça» (Jz 4-5 e Jdt 13): só se achado acima (indicação de memória, a conferir).')]
G.lote('jdt-gregos-cirilo', 'gregos-cirilo', 'cirilo', AUT, VOL, fontes, falhas, PISTAS, descr='Cirilo de Alexandria por nome, frase e LXX', obras_txt='obras de Cirilo da PG 68–77 (lista no script)')
