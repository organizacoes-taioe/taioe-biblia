"""Padres apostólicos em grego (Policarpo, 1-2 Clemente, Hermas, Barnabé, Constituições Apostólicas) por nome, frase típica e citação da LXX de II Macabeus (REGRAS_2MC em _2macabeus_gregos.py). Nenhum Padre grego comentou II Macabeus seguidamente: são passagens (as homilias inteiras sobre 2 Mc 6-7 estão em Nazianzeno e Crisóstomo).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 2mc-gregos-apostolicos.py

Grava 2macabeus/<ccc>/base/apostolicos-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_gregos as G, _2macabeus_comum as C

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
PISTAS = [(1, 'Constituições Apostólicas (PG 1): V 1-3 (mártires, o exemplo de Eleazar e dos sete irmãos, se citados), VI 10 e VIII 47 (cânon com «três livros dos Macabeus»), e as orações pelos mortos (VIII 41-42): só se achadas acima (indicação de memória, a conferir). 1 Clemente 45 (os justos que sofreram, Daniel e os três jovens) e Hb 11,35 como paralelo: sem 2 Mc explícito.')]
G.lote('2mc-gregos-apostolicos', 'gregos-apostolicos', 'apostolicos', AUT, VOL, fontes, falhas, PISTAS, descr='Padres apostólicos por nome, frase e LXX (Policarpo, 1–2 Clemente, Hermas, Barnabé, Constituições Apostólicas)',
       obras_txt='Policarpo, 1 e 2 Clemente, Pastor, Barnabé, Constituições Apostólicas')
