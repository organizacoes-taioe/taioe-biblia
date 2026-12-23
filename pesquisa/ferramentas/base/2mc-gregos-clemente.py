"""Clemente de Alexandria (PG 8-9; Strom. II e IV) por nome, frase típica e citação da LXX de II Macabeus (REGRAS_2MC em _2macabeus_gregos.py). Nenhum Padre grego comentou II Macabeus seguidamente: são passagens (as homilias inteiras sobre 2 Mc 6-7 estão em Nazianzeno e Crisóstomo).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 2mc-gregos-clemente.py

Grava 2macabeus/<ccc>/base/clemente-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _2macabeus_gregos as G, _2macabeus_comum as C

AUT = {'Clemente': 'Clemente de Alexandria (c. 150–c. 215)'}
VOL = {'Clemente': '8–9'}
OBRAS = [('Stromata.pdf', 'Stromata'), ('Paedagogus.pdf', 'Paedagogus'), ('Protrepticus.pdf', 'Protrepticus'), ('Quis dives salvetur.pdf', 'Quis dives salvetur'), ('Eclogae propheticae.pdf', 'Eclogae propheticae'),
         ('Fragmenta.pdf', 'Fragmenta'), ('Excerpta ex Theodoto.pdf', 'Excerpta ex Theodoto')]
falhas = []
fontes = G.baixar_lista('Clement of Alexandria_PG 08-09', OBRAS, 'Clemente', 'clem-alex', falhas)
print(len(fontes), 'obras;', falhas)
PISTAS = [(1, 'Clemente de Alexandria, Stromata I 21 (cronologia até os Macabeus, 1 Mc), Strom. II 20 e IV 7-8 (mártires e o martírio; Eleazar?), V 14 (criação): só se achados acima (indicação de memória, a conferir).')]
G.lote('2mc-gregos-clemente', 'gregos-clemente', 'clemente', AUT, VOL, fontes, falhas, PISTAS, descr='Clemente de Alexandria por nome, frase e LXX (Strom., Paed., Protr., Quis dives, Ecl., Fragm.)', obras_txt='Stromata, Paedagogus, Protrepticus, Quis dives, Eclogae, Fragmenta, Excerpta')
