"""São Cirilo de Alexandria (PG 68-77) por nome, frase típica e citação da LXX de II Macabeus (REGRAS_2MC em _2macabeus_gregos.py). Nenhum Padre grego comentou II Macabeus seguidamente: são passagens (as homilias inteiras sobre 2 Mc 6-7 estão em Nazianzeno e Crisóstomo).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 2mc-gregos-cirilo.py

Grava 2macabeus/<ccc>/base/cirilo-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_gregos as G, _2macabeus_comum as C

AUT = {'Cirilo': 'São Cirilo de Alexandria (c. 376–444)'}
VOL = {'Cirilo': '68–77'}
falhas, fontes = [], []
fontes += G.colher('Cyril of Alexandria_PG 68-77', 'Cirilo', [(x + '.pdf', x) for x in ['Collectio dictorum veteris testamenti', 'Commentarius in Isaiam prophetam', 'Commentarius in xii prophetas minores', 'Contra Julianum', 'De adoratione et cultu in spiritu et veritate', 'Expositio in Psalmos', 'Fragmenta in Danielem', 'Fragmenta in Ezechielem', 'Fragmenta in Jeremiam', 'Fragmenta in libros Regum', 'Glaphyra in Pentateuchum', 'Commentarii in Lucam_', 'Commentarii in Matthaeum', 'Epistulae paschales sive Homiliae paschales', 'De sancta trinitate dialogi', 'Adversus eos qui negant offerendum esse pro defunctis', 'De exitu animi', 'Fragmenta in Acta apostolorum et in epistulas catholicas', 'Fragmenta in sancti Pauli epistulam ad Romanos', 'Fragmenta in sancti Pauli epistulam i ad Corinthios', 'Fragmenta in sancti Pauli epistulam ad Hebraeos', 'Quod unus sit Christus ok', 'Responsiones ad Tiberium diaconum sociosque suos', 'Fragmenta in Canticum canticorum', 'Homiliarum incertarum fragmenta']], falhas, 'cir')
print(len(fontes), 'obras;', falhas)
PISTAS = [(1, 'Cirilo de Alexandria, Adversus eos qui negant offerendum esse pro defunctis (PG 77, fragmento) e Contra Iulianum (sobre os Macabeus e a ressurreição): só se achados acima; In Danielem (Antíoco Epifânio: 1 Mc ou 2 Mc 9, pista) (indicação de memória, a conferir).')]
G.lote('2mc-gregos-cirilo', 'gregos-cirilo', 'cirilo', AUT, VOL, fontes, falhas, PISTAS, descr='Cirilo de Alexandria por nome, frase e LXX', obras_txt='obras de Cirilo da PG 68–77 (lista no script)')
