"""Teodoreto de Ciro (PG 80-84) por nome, frase típica e citação da LXX de I Macabeus (REGRAS_1MC em _1macabeus_gregos.py). Nenhum Padre grego comentou I Macabeus seguidamente: são passagens.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 1mc-gregos-teodoreto.py

Grava 1macabeus/<ccc>/base/teodoreto-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1macabeus_gregos as G, _1macabeus_comum as C

AUT = {'Teodoreto': 'Teodoreto de Ciro (c. 393–c. 460)'}
VOL = {'Teodoreto': '80–84'}
falhas, fontes = [], []
fontes += G.colher('Theodoretus of Cyrrhus_PG 80-84', 'Teodoreto', [(x + '.pdf', x) for x in ['Quaestiones in libros Regnorum et Paralipomenon', 'Quaestiones in Octateuchum', 'Interpretatio in Psalmos', 'Interpretatio in Danielem', 'Interpretatio in Ezechielem', 'Interpretatio in Jeremiam', 'Interpretatio in xii prophetas minores', 'Commentaria in Isaiam', 'Graecarum affectionum curatio', 'Historia religiosa', 'Historia ecclesiastica', 'Eranistes', 'De providentia orationes decem', 'Quaestiones et responsiones ad orthodoxos', 'Explanatio in Canticum canticorum', 'Epistulae Collectio Sirmondiana', 'Haereticarum fabularum compendium']], falhas, 'teodoreto')
print(len(fontes), 'obras;', falhas)
PISTAS = [(1, 'Teodoreto, Interpretatio in Danielem 8 e 11 (PG 81): Antíoco Epifânio e a profanação do templo (1 Mc 1): ver os trechos acima, se achados; Hipólito, In Danielem (PG 10), sem captura: pista (indicação de memória, a conferir).')]
G.lote('1mc-gregos-teodoreto', 'gregos-teodoreto', 'teodoreto', AUT, VOL, fontes, falhas, PISTAS, descr='Teodoreto de Ciro por nome, frase e LXX', obras_txt='obras de Teodoreto da PG 80–84 (lista no script)')
