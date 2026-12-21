"""Clemente de Alexandria (PG 8-9; Strom. II e IV) por nome, frase típica e citação da LXX de Ester (REGRAS_EST em _ester_gregos.py). Nenhum Padre grego comentou Ester seguidamente: são passagens.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 est-gregos-clemente.py

Grava ester/<ccc>/base/clemente-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_gregos as G, _ester_comum as C

AUT = {'Clemente': 'Clemente de Alexandria (c. 150–c. 215)'}
VOL = {'Clemente': '8–9'}
OBRAS = [('Stromata.pdf', 'Stromata'), ('Paedagogus.pdf', 'Paedagogus'), ('Protrepticus.pdf', 'Protrepticus'), ('Quis dives salvetur.pdf', 'Quis dives salvetur'), ('Eclogae propheticae.pdf', 'Eclogae propheticae'),
         ('Fragmenta.pdf', 'Fragmenta'), ('Excerpta ex Theodoto.pdf', 'Excerpta ex Theodoto')]
falhas = []
fontes = G.baixar_lista('Clement of Alexandria_PG 08-09', OBRAS, 'Clemente', 'clem-alex', falhas)
print(len(fontes), 'obras;', falhas)
PISTAS = [(4, 'Clemente de Alexandria, Stromata IV 19 (PG 8,1330: as mulheres corajosas; Ester e Judite) e II 7: ver os trechos acima (indicação de memória, a conferir).')]
G.lote('est-gregos-clemente', 'gregos-clemente', 'clemente', AUT, VOL, fontes, falhas, PISTAS, descr='Clemente de Alexandria por nome, frase e LXX (Strom., Paed., Protr., Quis dives, Ecl., Fragm.)', obras_txt='Stromata, Paedagogus, Protrepticus, Quis dives, Eclogae, Fragmenta, Excerpta')
