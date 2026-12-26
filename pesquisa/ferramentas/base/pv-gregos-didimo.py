"""Provérbios, grupo gregos: Dídimo, o Cego, Fragmenta in Proverbia (PG 39, 1621–1646; catena), sem marcas de capítulo: corte pela LXX (4-gramas, DP monótona; aproximado).

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pv-gregos-didimo.py

Grava proverbios/<ccc>/base/didimo-fragm-prov.md."""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pv-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
problemas = []
t, u = G.texto('Didymus the Blind_PG 39', 'Fragmenta in Proverbia.pdf', 'didimo-Fragmenta-in-Proverbia.pdf')
caps = []
if t:
    blocos = G.partir(t, 1200)
    cap_b, S = G.dp_lxx(blocos)
    por = G.agrupar(blocos, cap_b)
    G.conferir_caps(por, 'didimo')
    caps = G.gravar_por_cap('didimo-fragm-prov', 'Dídimo, o Cego, Fragmenta in Proverbia', por,
        lambda c: G.campos('Dídimo, o Cego (c. 313–398)', 'Fragmenta in Proverbia (Ἐκ τῶν Διδύμου εἰς Παροιμίας Σολομῶντος ἐξηγήσεων)', f'Pr {c} (pela LXX)', 'PG 39, 1621–1646', u, 'fragmentos de catena que tocam o capítulo'),
        nota='Fragmentos de catena sob o nome de Dídimo (PG 39). Sem marcas de capítulo: corte aproximado pelos 4-gramas da LXX, em blocos de ~1200 caracteres; conferir.')
    print(caps)
else:
    problemas.append('não obtido')
C.gravar_extras('gregos-didimo'); C.finalizar()
G.registrar('pv-gregos-didimo', 'Dídimo, Fragmenta in Proverbia (PG 39)', caps, len(caps), '; '.join(problemas))
