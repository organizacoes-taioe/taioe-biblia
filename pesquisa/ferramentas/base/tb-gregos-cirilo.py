"""São Cirilo de Alexandria (PG 68–77): Glaphyra, De adoratione, Contra Julianum, Comentários a Isaías, aos Profetas Menores, a Lucas, Mateus, Salmos, Cartas pascais e Collectio, por nome, frase típica e citação da LXX de Tobias (anjos e esmola).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 tb-gregos-cirilo.py

Grava tobias/<ccc>/base/cirilo-<autor>-passagens.md (um arquivo por autor e capítulo; nenhum Padre grego comentou Tobias seguidamente: são passagens por nome, frase típica ou citação da LXX).
Obras da PG (khazarzar fora do ar: cópias do Wayback; as já extraídas em pesquisa/cache/ de outros livros são reaproveitadas). Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_gregos as G, _tobias_comum as C

AUT = {'Cirilo': 'São Cirilo de Alexandria (c. 376–444)'}
VOL = {'Cirilo': '68–77'}
falhas, fontes = [], []
fontes += G.colher('Cyril of Alexandria_PG 68-77', 'Cirilo', [(x + '.pdf', x) for x in ['Collectio dictorum veteris testamenti', 'Commentarius in Isaiam prophetam', 'Commentarius in xii prophetas minores', 'Contra Julianum', 'De adoratione et cultu in spiritu et veritate', 'Expositio in Psalmos', 'Fragmenta in Danielem', 'Fragmenta in Ezechielem', 'Fragmenta in Jeremiam', 'Fragmenta in libros Regum', 'Glaphyra in Pentateuchum', 'Commentarii in Lucam_', 'Commentarii in Matthaeum', 'Epistulae paschales sive Homiliae paschales', 'De sancta trinitate dialogi', 'Adversus eos qui negant offerendum esse pro defunctis', 'De exitu animi', 'Fragmenta in Acta apostolorum et in epistulas catholicas', 'Fragmenta in sancti Pauli epistulam ad Romanos', 'Fragmenta in sancti Pauli epistulam i ad Corinthios', 'Fragmenta in sancti Pauli epistulam ad Hebraeos', 'Quod unus sit Christus ok', 'Responsiones ad Tiberium diaconum sociosque suos', 'Fragmenta in Canticum canticorum', 'Homiliarum incertarum fragmenta']], falhas, 'cir')
print(len(fontes), 'obras;', falhas)
PISTAS = [(12, 'Cirilo, Glaphyra (Gn) e Collectio dictorum: Tobit e Rafael como exemplos; ver os trechos acima (indicação de memória, a conferir).')]
G.lote('tb-gregos-cirilo', 'gregos-cirilo', 'cirilo', AUT, VOL, fontes, falhas, PISTAS, descr='Cirilo de Alexandria por nome, frase e LXX', obras_txt='obras de Cirilo da PG 68–77 (lista no script)')
