"""Clemente de Alexandria (PG 8–9): Stromata, Paedagogus, Protrepticus, Quis dives salvetur, Eclogae propheticae, Fragmenta, Excerpta ex Theodoto por nome, frase típica e citação da LXX de Tobias (Strom. II e IV: regra de ouro negativa Tb 4,15, esmola Tb 4,10; 12,8-9; «o segredo do rei» Tb 12,7).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 tb-gregos-clemente.py

Grava tobias/<ccc>/base/clemente-<autor>-passagens.md. Aproximado: ler o contexto no PDF antes de citar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tobias_gregos as G, _tobias_comum as C

AUT = {'Clemente': 'Clemente de Alexandria (c. 150–c. 215)'}
VOL = {'Clemente': '8–9'}
OBRAS = [('Stromata.pdf', 'Stromata'), ('Paedagogus.pdf', 'Paedagogus'), ('Protrepticus.pdf', 'Protrepticus'), ('Quis dives salvetur.pdf', 'Quis dives salvetur'), ('Eclogae propheticae.pdf', 'Eclogae propheticae'),
         ('Fragmenta.pdf', 'Fragmenta'), ('Excerpta ex Theodoto.pdf', 'Excerpta ex Theodoto')]
falhas = []
fontes = G.baixar_lista('Clement of Alexandria_PG 08-09', OBRAS, 'Clemente', 'clem-alex', falhas)
print(len(fontes), 'obras;', falhas)
PISTAS = [(4, 'Clemente de Alexandria, Stromata II 23 (Tb 4,15 «o que odeias, não o faças a ninguém»?) e IV 6 (esmola) e VI: o nome de Tobit pode aparecer grafado de outro modo (Τωβίτ/Τωβείτ/Τωβιθ); indicação de memória, a conferir nos trechos acima.'),
          (12, 'Clemente de Alexandria, Stromata I e V (O «segredo do rei» Tb 12,7 como lema da doutrina oculta): ver os trechos acima, se houver (indicação de memória, a conferir).')]
G.lote('tb-gregos-clemente', 'gregos-clemente', 'clemente', AUT, VOL, fontes, falhas, PISTAS, descr='Clemente de Alexandria por nome, frase e LXX (Strom., Paed., Protr., Quis dives, Ecl., Fragm.)', obras_txt='Stromata, Paedagogus, Protrepticus, Quis dives, Eclogae, Fragmenta, Excerpta')
