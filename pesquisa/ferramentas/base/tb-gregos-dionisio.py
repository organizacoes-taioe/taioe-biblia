"""Pseudo-Dionísio Areopagita (PG 3–4): De caelesti hierarchia (os nove coros angélicos e os nomes dos arcanjos: Rafael), De ecclesiastica hierarchia, De divinis nominibus, Epistulae, por nome, frase típica e citação da LXX de Tobias.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 tb-gregos-dionisio.py

Grava tobias/<ccc>/base/dionisio-<autor>-passagens.md (um arquivo por autor e capítulo; nenhum Padre grego comentou Tobias seguidamente: são passagens por nome, frase típica ou citação da LXX).
Obras da PG (khazarzar fora do ar: cópias do Wayback; as já extraídas em pesquisa/cache/ de outros livros são reaproveitadas). Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_gregos as G, _tobias_comum as C

AUT = {'Dionísio': 'Pseudo-Dionísio Areopagita (c. 500)'}
VOL = {'Dionísio': '3–4'}
falhas, fontes = [], []
fontes += G.colher('Dionysius Aeropagita_PG 03-04', 'Dionísio', [(x + '.pdf', x) for x in ['De caelesti hierarchia', 'De ecclesiastica hierarchia', 'De divinis nominibus', 'Epistulae', 'De mystica theologia']], falhas, 'dion')
print(len(fontes), 'obras;', falhas)
PISTAS = [(12, 'Pseudo-Dionísio, De caelesti hierarchia (PG 3,119-369): os coros angélicos, sem citar Rafael pelo nome na parte lida; Máximo Confessor, Scholia in Dionysium (PG 4): ver os trechos acima (indicação de memória, a conferir).')]
G.lote('tb-gregos-dionisio', 'gregos-dionisio', 'dionisio', AUT, VOL, fontes, falhas, PISTAS, descr='Pseudo-Dionísio por nome, frase e LXX', obras_txt='Hierarquia celeste, eclesiástica, Nomes divinos, Cartas')
