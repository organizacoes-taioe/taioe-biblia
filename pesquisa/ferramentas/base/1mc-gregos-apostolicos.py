"""Padres apostólicos em grego (Policarpo, 1-2 Clemente, Hermas, Barnabé, Constituições Apostólicas) por nome, frase típica e citação da LXX de I Macabeus (REGRAS_1MC em _1macabeus_gregos.py). Nenhum Padre grego comentou I Macabeus seguidamente: são passagens.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 1mc-gregos-apostolicos.py

Grava 1macabeus/<ccc>/base/apostolicos-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1macabeus_gregos as G, _1macabeus_comum as C

AUT = {'Policarpo': 'São Policarpo de Esmirna (c. 69–155)', 'Clemente': 'São Clemente de Roma (1 Clemente) e 2 Clemente (homilia anônima do séc. II, atribuída a ele)', 'Hermas': 'Hermas (Pastor, séc. II)',
       'Barnabé': 'Pseudo-Barnabé (Carta de Barnabé, séc. I–II)', 'Constituições': 'Constituições Apostólicas (séc. IV, compilação de autoria desconhecida)'}
VOL = {'Policarpo': '5', 'Clemente': '1–2', 'Hermas': '2', 'Barnabé': '2', 'Constituições': '1'}
falhas, fontes = [], []
for pasta, obras, aut, pref in [('Polycarpus Smyrnaeus_PG 05', [('Epistula ad Philippenses.pdf', 'Epistula ad Philippenses')], 'Policarpo', 'polic'),
                                ('Clement of Rome_PG 01-02', [('Epistula i ad Corinthios.pdf', '1 Clemente (Epistula i ad Corinthios)'), ('Epistula ii ad Corinthios.pdf', '2 Clemente (Epistula ii ad Corinthios)')], 'Clemente', 'clem'),
                                ('Shepherd of Hermas_PG 02', [('Pastor.pdf', 'Pastor')], 'Hermas', 'hermas'),
                                ('Barnabas_PG 02', [('Barnabae epistula.pdf', 'Barnabae epistula')], 'Barnabé', 'barn'),
                                ('Constitutiones Apostolorum_PG 01', [('Constitutiones Apostolorum.pdf', 'Constitutiones Apostolorum')], 'Constituições', 'const')]:
    fontes += G.baixar_lista(pasta, obras, aut, pref, falhas)
print(len(fontes), 'obras;', falhas)
PISTAS = [(1, 'Constituições Apostólicas (PG 1): menções aos Macabeus no cânon (VI 10; VIII 47: «Macabeus» entre os livros) e ao «sacerdote Matatias»: só se achadas acima (indicação de memória, a conferir).')]
G.lote('1mc-gregos-apostolicos', 'gregos-apostolicos', 'apostolicos', AUT, VOL, fontes, falhas, PISTAS, descr='Padres apostólicos por nome, frase e LXX (Policarpo, 1–2 Clemente, Hermas, Barnabé, Constituições Apostólicas)',
       obras_txt='Policarpo, 1 e 2 Clemente, Pastor, Barnabé, Constituições Apostólicas')
