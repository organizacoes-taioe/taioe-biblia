"""Padres apostólicos e escritos próximos, em grego, por nome, frase típica e citação da LXX de Tobias: Policarpo (Ad Philippenses 10,2: Tb 4,10; 12,9; a parte grega está perdida, o latim «eleemosyna de morte liberat»),
2 Clemente 16,4 (Tb 12,8-9), 1 Clemente, Pastor de Hermas, Carta de Barnabé e Constituições Apostólicas (que citam Tobias e a regra de ouro negativa, Tb 4,15). A Didaqué (1,2: regra de ouro) não está na PG do khazarzar: pista.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 tb-gregos-apostolicos.py

Grava tobias/<ccc>/base/apostolicos-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_gregos as G, _tobias_comum as C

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
PISTAS = [(4, 'Didaqué 1,2 (regra de ouro negativa «πάντα δὲ ὅσα ἐὰν θελήσῃς μὴ γίνεσθαί σοι, καὶ σὺ ἄλλῳ μὴ ποίει», Tb 4,15) e 4,5-8 (esmola): a Didaqué não está na PG do khazarzar (edição moderna; Funk, Bryennios, domínio público no archive.org): não baixada (indicação de memória, a conferir).'),
          (4, 'Policarpo, Ad Philippenses 10,2 (Tb 4,10; 12,9: «eleemosyna de morte liberat»): só a versão latina sobrevive nesse trecho (o grego se perdeu); ver o trecho achado, se o PDF o trouxer em latim; Pastor de Hermas, Mand. 2 e Sim. 5 (esmola e jejum); 2 Clemente 16,4 (Tb 12,8-9) e 1 Clemente: ver os arquivos acima (indicação de memória, a conferir).'),
          (12, 'Constituições Apostólicas VII (a esmola que livra da morte, o anjo que leva as orações) e Hermas, Visão III e Mand. 5 (o anjo da penitência): ver os trechos acima (indicação de memória, a conferir).')]
G.lote('tb-gregos-apostolicos', 'gregos-apostolicos', 'apostolicos', AUT, VOL, fontes, falhas, PISTAS, descr='Padres apostólicos por nome, frase e LXX (Policarpo, 1–2 Clemente, Hermas, Barnabé, Constituições Apostólicas)',
       obras_txt='Policarpo, 1 e 2 Clemente, Pastor, Barnabé, Constituições Apostólicas')
