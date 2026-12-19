"""Teodoreto de Ciro (PG 80–84): Interpretatio in Psalmos, Daniel, Ezequiel, Jeremias, XII profetas, Isaías, Quaestiones in Octateuchum e em Reinos e Paralipômenos, Graecarum affectionum curatio, Historia religiosa e ecclesiastica, por nome, frase típica e citação da LXX de Tobias (Jonas e Nínive, Nahum; esmola; anjos). Teodoreto não tem comentário a Tobias.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 tb-gregos-teodoreto.py

Grava tobias/<ccc>/base/teodoreto-<autor>-passagens.md (um arquivo por autor e capítulo; nenhum Padre grego comentou Tobias seguidamente: são passagens por nome, frase típica ou citação da LXX).
Obras da PG (khazarzar fora do ar: cópias do Wayback; as já extraídas em pesquisa/cache/ de outros livros são reaproveitadas). Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_gregos as G, _tobias_comum as C

AUT = {'Teodoreto': 'Teodoreto de Ciro (c. 393–c. 460)'}
VOL = {'Teodoreto': '80–84'}
falhas, fontes = [], []
fontes += G.colher('Theodoretus of Cyrrhus_PG 80-84', 'Teodoreto', [(x + '.pdf', x) for x in ['Quaestiones in libros Regnorum et Paralipomenon', 'Quaestiones in Octateuchum', 'Interpretatio in Psalmos', 'Interpretatio in Danielem', 'Interpretatio in Ezechielem', 'Interpretatio in Jeremiam', 'Interpretatio in xii prophetas minores', 'Commentaria in Isaiam', 'Graecarum affectionum curatio', 'Historia religiosa', 'Historia ecclesiastica', 'Eranistes', 'De providentia orationes decem', 'Quaestiones et responsiones ad orthodoxos', 'Explanatio in Canticum canticorum', 'Epistulae Collectio Sirmondiana', 'Haereticarum fabularum compendium']], falhas, 'teodoreto')
print(len(fontes), 'obras;', falhas)
PISTAS = [(14, 'Teodoreto, Interpretatio in Ionam e in Nahum (PG 81): a ruína de Nínive (Tb 14,4.8, onde Tobit cita Jonas e Naum): ver os trechos acima, se houver (indicação de memória, a conferir).')]
G.lote('tb-gregos-teodoreto', 'gregos-teodoreto', 'teodoreto', AUT, VOL, fontes, falhas, PISTAS, descr='Teodoreto de Ciro por nome, frase e LXX', obras_txt='obras de Teodoreto da PG 80–84 (lista no script)')
