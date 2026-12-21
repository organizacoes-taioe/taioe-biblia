"""Teodoreto de Ciro (PG 80-84) por nome, frase típica e citação da LXX de Ester (REGRAS_EST em _ester_gregos.py). Nenhum Padre grego comentou Ester seguidamente: são passagens.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 est-gregos-teodoreto.py

Grava ester/<ccc>/base/teodoreto-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _ester_gregos as G, _ester_comum as C

AUT = {'Teodoreto': 'Teodoreto de Ciro (c. 393–c. 460)'}
VOL = {'Teodoreto': '80–84'}
falhas, fontes = [], []
fontes += G.colher('Theodoretus of Cyrrhus_PG 80-84', 'Teodoreto', [(x + '.pdf', x) for x in ['Quaestiones in libros Regnorum et Paralipomenon', 'Quaestiones in Octateuchum', 'Interpretatio in Psalmos', 'Interpretatio in Danielem', 'Interpretatio in Ezechielem', 'Interpretatio in Jeremiam', 'Interpretatio in xii prophetas minores', 'Commentaria in Isaiam', 'Graecarum affectionum curatio', 'Historia religiosa', 'Historia ecclesiastica', 'Eranistes', 'De providentia orationes decem', 'Quaestiones et responsiones ad orthodoxos', 'Explanatio in Canticum canticorum', 'Epistulae Collectio Sirmondiana', 'Haereticarum fabularum compendium']], falhas, 'teodoreto')
print(len(fontes), 'obras;', falhas)
PISTAS = [(1, 'Teodoreto, Interpretatio in Danielem e Quaestiones in Octateuchum: Assuero/Artaxerxes e o decreto de Amã: só se achados acima (indicação de memória, a conferir).')]
G.lote('est-gregos-teodoreto', 'gregos-teodoreto', 'teodoreto', AUT, VOL, fontes, falhas, PISTAS, descr='Teodoreto de Ciro por nome, frase e LXX', obras_txt='obras de Teodoreto da PG 80–84 (lista no script)')
