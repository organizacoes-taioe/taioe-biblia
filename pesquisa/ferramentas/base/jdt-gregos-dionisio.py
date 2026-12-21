"""Pseudo-Dionísio Areopagita (PG 3-4) por nome, frase típica e citação da LXX de Judite (REGRAS_JDT em _judite_gregos.py). Nenhum Padre grego comentou Judite seguidamente: são passagens.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 jdt-gregos-dionisio.py

Grava judite/<ccc>/base/dionisio-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _judite_gregos as G, _judite_comum as C

AUT = {'Dionísio': 'Pseudo-Dionísio Areopagita (c. 500)'}
VOL = {'Dionísio': '3–4'}
falhas, fontes = [], []
fontes += G.colher('Dionysius Aeropagita_PG 03-04', 'Dionísio', [(x + '.pdf', x) for x in ['De caelesti hierarchia', 'De ecclesiastica hierarchia', 'De divinis nominibus', 'Epistulae', 'De mystica theologia']], falhas, 'dion')
print(len(fontes), 'obras;', falhas)
PISTAS = [(9, 'Pseudo-Dionísio: sem Judite esperado; a varredura serve só para conferir (indicação de memória).')]
G.lote('jdt-gregos-dionisio', 'gregos-dionisio', 'dionisio', AUT, VOL, fontes, falhas, PISTAS, descr='Pseudo-Dionísio por nome, frase e LXX', obras_txt='Hierarquia celeste, eclesiástica, Nomes divinos, Cartas')
