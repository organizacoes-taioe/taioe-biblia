"""Pseudo-Dionísio Areopagita (PG 3-4) por nome, frase típica e citação da LXX de I Macabeus (REGRAS_1MC em _1macabeus_gregos.py). Nenhum Padre grego comentou I Macabeus seguidamente: são passagens.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 1mc-gregos-dionisio.py

Grava 1macabeus/<ccc>/base/dionisio-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _1macabeus_gregos as G, _1macabeus_comum as C

AUT = {'Dionísio': 'Pseudo-Dionísio Areopagita (c. 500)'}
VOL = {'Dionísio': '3–4'}
falhas, fontes = [], []
fontes += G.colher('Dionysius Aeropagita_PG 03-04', 'Dionísio', [(x + '.pdf', x) for x in ['De caelesti hierarchia', 'De ecclesiastica hierarchia', 'De divinis nominibus', 'Epistulae', 'De mystica theologia']], falhas, 'dion')
print(len(fontes), 'obras;', falhas)
PISTAS = [(1, 'Pseudo-Dionísio: sem I Macabeus esperado; a varredura serve só para conferir (indicação de memória).')]
G.lote('1mc-gregos-dionisio', 'gregos-dionisio', 'dionisio', AUT, VOL, fontes, falhas, PISTAS, descr='Pseudo-Dionísio por nome, frase e LXX', obras_txt='Hierarquia celeste, eclesiástica, Nomes divinos, Cartas')
