"""Provérbios, grupo gregos: Crisóstomo (atribuído), Fragmenta in Proverbia (PG 64, 659–740; catena), cortado pelas marcas «ΚΕΦΑΛ. Xʹ».
Atribuição duvidosa (catena de Nicetas/Procópio com trechos de vários autores): a conferir.

    systemd-run --user --scope --slice=pesado.slice -q -- python3 -I -X utf8 pv-gregos-crisostomo.py

Grava proverbios/<ccc>/base/crisostomo-fragm-prov.md."""
import os, sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _proverbios_comum as C
_s = importlib.util.spec_from_file_location('G', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pv-gregos-comum.py'))
G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
problemas = []
t, u = G.texto('John Chrysostom_PG 47-64', 'Fragmenta in Proverbia.pdf', 'crisx-Fragmenta-in-Proverbia.pdf')
caps = []
if t:
    marc = G.por_marcas_cef(t, r'(?:ΚΕΦΑΛ|Κεφάλ)\.?\s*([^\s,.]*)')
    print('marcas', [(c, i) for _, c, i in marc])
    por = G.cortar_marcas(t, marc)
    G.conferir_caps(por, 'crisx')
    caps = G.gravar_por_cap('crisostomo-fragm-prov', 'Crisóstomo (atribuído), Fragmenta in Proverbia', por,
        lambda c: G.campos('São João Crisóstomo (c. 349–407; atribuição duvidosa)', 'Fragmenta in Proverbia (catena)', f'Pr {c}, pelas marcas «ΚΕΦΑΛ.»', 'PG 64, 659–740', u, 'fragmentos de catena sobre o capítulo'),
        nota='Fragmentos de catena sob o nome de Crisóstomo (PG 64); a autoria é duvidosa e os trechos podem ser de outros autores: conferir. Cortado pelas marcas «ΚΕΦΑΛ.»; marca ilegível recomposta pela LXX.')
    print(caps)
else:
    problemas.append('não obtido')
C.gravar_extras('gregos-crisostomo'); C.finalizar()
G.registrar('pv-gregos-crisostomo', 'Crisóstomo (atribuído), Fragmenta in Proverbia (PG 64)', caps, len(caps), '; '.join(problemas))
